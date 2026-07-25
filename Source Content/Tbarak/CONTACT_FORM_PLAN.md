# Contact Form — Implementation Plan

A secure, bot-resistant contact form for a Next.js (App Router) site on Vercel.
No standalone backend: all server logic lives in a single Route Handler.

**Status:** Plan only — nothing implemented yet.
**Last updated:** assumes Next.js 15/16 App Router, Resend, Cloudflare Turnstile, Upstash Redis.

---

## 1. Goals & non-goals

**Goals**
- Working AR/EN contact form: validate → verify human → rate-limit → email notify → auto-reply.
- Defense-in-depth against bots, spam, and abuse, with cheap checks first.
- Survive the case where the client never pays for the custom domain (graceful fallback).
- Keep it lean — no database, no queue, no separate service.

**Non-goals (explicitly out of scope)**
- Persisting submissions to a DB. (Email is the system of record. Add later only if asked.)
- A separate API/backend app. One Route Handler is the entire server surface.
- Authentication, admin dashboard, CRM, ticketing.
- Multi-region Redis, dedicated IPs, clearance-token schemes — over-engineering for a contact form.

---

## 2. Architecture at a glance

```
Browser (Client Component)
  react-hook-form + zod  ──►  Cloudflare Turnstile widget (@marsidev/react-turnstile)
        │  POST JSON { ...fields, token, honeypot }
        ▼
app/api/contact/route.ts   (Node runtime, server-only secrets)
        │
        ├─ 1. Method + Content-Type + body-size guard        (free, local)
        ├─ 2. Honeypot check                                  (free, local)
        ├─ 3. Zod validation incl. libphonenumber-js (strict) (cheap, local)
        ├─ 4. Rate limit — Upstash sliding window 5 / 10 min  (1 Redis call)
        ├─ 5. Turnstile Siteverify (single-use, idempotency)  (1 Cloudflare call)
        ├─ 6. Send NOTIFICATION email (Resend)                (1 API call)
        └─ 7. Send AUTO-REPLY email (Resend) — only if domain verified
        ▼
   200 { ok: true }   |   400 / 403 / 422 / 429 / 500 (generic messages)
```

**Principle:** checks are ordered cheapest-and-most-local → most-expensive-and-remote, so junk traffic is dropped before it costs a network round-trip or an email send (fail fast).

---

## 3. Dependencies

| Package | Purpose |
|---|---|
| `react-hook-form` | Form state, submission lifecycle |
| `zod` | Schema, shared client + server |
| `@hookform/resolvers` | Wire zod into react-hook-form |
| `libphonenumber-js` | Strict phone validation (international, no country lock) |
| `react-phone-number-input` *(recommended)* | Country-select phone input that emits E.164 and pairs with libphonenumber-js |
| `@marsidev/react-turnstile` | Turnstile widget React wrapper |
| `@upstash/ratelimit` + `@upstash/redis` | Sliding-window rate limit |
| `resend` | Email sending |
| `@react-email/components` *(optional)* | Nicer, maintainable email templates |
| `@vercel/functions` | Reliable client IP on Vercel (`ipAddress()`) |

> No `request.ip` — it was removed from `NextRequest`. IP comes from headers / `@vercel/functions` (see §7.2).

---

## 4. Environment variables

Server-only (never prefixed `NEXT_PUBLIC_`):

```
# Turnstile
TURNSTILE_SECRET_KEY=...

# Resend
RESEND_API_KEY=...

# Upstash Redis
UPSTASH_REDIS_REST_URL=...
UPSTASH_REDIS_REST_TOKEN=...

# Email routing / config
CONTACT_TO_EMAIL=contact@theclientdomain.com   # production notification recipient
RESEND_FROM_NAME=Website Contact
RESEND_FROM_EMAIL=noreply@theclientdomain.com  # used ONLY when domain is verified
OWNER_FALLBACK_EMAIL=you@youraccount.com        # YOUR Resend-account email (fallback target)

# Feature flag — the single switch that controls fallback vs production behaviour
RESEND_DOMAIN_VERIFIED=false                     # flip to true after DNS verification
```

Client-exposed (safe):

```
NEXT_PUBLIC_TURNSTILE_SITE_KEY=...
```

> `OWNER_FALLBACK_EMAIL` **must** be the exact address the Resend account was created with — that's the only address the sandbox sender is allowed to email.

---

## 5. Validation schema (shared client/server)

`lib/contact-schema.ts` — one zod schema imported by both the form resolver and the Route Handler (single source of truth).

Fields (current form has: first name, last name, email, phone, message):

| Field | Rule |
|---|---|
| `firstName` | trimmed, 1–60 chars |
| `lastName` | trimmed, 1–60 chars |
| `email` | `z.string().email()`, max 254 |
| `phone` | **required**, strict `isValidPhoneNumber(value)` from libphonenumber-js, E.164, no country restriction |
| `message` | trimmed, 10–2000 chars |
| `token` | non-empty string (Turnstile token) |
| `company` | honeypot — must be empty (hidden field, see §7.3) |

**Phone, done right (no country limit + strict):**
- Use `react-phone-number-input` so the user picks a country and the field emits E.164 (e.g. `+201234567890`).
- Validate with `isValidPhoneNumber(value)` (no `defaultCountry`) — strict mode requires a country calling code, which the E.164 value provides.
- **Performance:** strict metadata is heavy. Validate strictly on the **server** (Node — bundle size is irrelevant there). On the client, the phone input already does light validity feedback, so you can avoid shipping `libphonenumber-js/max` metadata to the browser. You accepted the bundle cost, so shipping it client-side is fine too — just know the server check is the authoritative one.

---

## 6. Email behaviour & the fallback strategy *(core section)*

Resend has a hard rule that dictates this whole design:

- Before a custom domain is verified, you can **only** send **from** `onboarding@resend.dev`, and **only to** the email address that owns the Resend account. Arbitrary recipients are rejected.

That rule maps cleanly onto your fallback policy. The `RESEND_DOMAIN_VERIFIED` flag is the single switch:

| | **Fallback** (`RESEND_DOMAIN_VERIFIED=false`) | **Production** (`RESEND_DOMAIN_VERIFIED=true`) |
|---|---|---|
| Notification `from` | `Website Contact <onboarding@resend.dev>` | `${RESEND_FROM_NAME} <${RESEND_FROM_EMAIL}>` |
| Notification `to` | `OWNER_FALLBACK_EMAIL` (your inbox) | `CONTACT_TO_EMAIL` (client inbox) |
| Notification `reply_to` | submitter's email | submitter's email |
| Auto-reply to submitter | **DISABLED** (can't email arbitrary addresses) | **ENABLED** |
| Auto-reply `from` | — | `${RESEND_FROM_NAME} <${RESEND_FROM_EMAIL}>` |
| Auto-reply `reply_to` | — | `CONTACT_TO_EMAIL` |

**Why this is correct:** in fallback mode the sandbox sender can legally reach only your own inbox, so notifications land with you and you can still reply by hand (the submitter's address is in `reply_to`). Auto-reply targets an arbitrary stranger, which Resend blocks pre-verification, so it's off until the flag flips. Flipping one env var promotes everything to production with no code change.

**Notification email content:** name, email, phone (E.164), message, plus a short metadata footer (timestamp, truncated IP/UA for abuse triage). Send both `text` and `html`.

**Auto-reply content:** short branded "we received your message" in AR/EN. Keep `reply_to` pointed at the client's real inbox.

---

## 7. Security — defense in depth

Layered so that each layer is independently sufficient and the cheap ones run first.

### 7.1 Method, content-type & size guards (free)
- Reject anything that isn't `POST` with `Content-Type: application/json`.
- Cap body size (e.g. reject > ~16 KB) before parsing to blunt payload-flood attempts.

### 7.2 Client IP extraction (Vercel-correct)
- Primary: `ipAddress(request)` from `@vercel/functions`, or the `x-vercel-forwarded-for` header (Vercel-set, trustworthy).
- Fallback: first entry of `x-forwarded-for`.
- Never trust a raw client-supplied IP for anything but rate-limit keying.

### 7.3 Honeypot (free, runs before any network call)
- Add a visually hidden, `aria-hidden`, `tabindex=-1`, `autocomplete=off` field (e.g. `company`).
- Real users never fill it; many bots do.
- If non-empty → respond `200 { ok: true }` (silent accept, send nothing) so bots don't learn they were caught.

### 7.4 Rate limiting (Upstash sliding window)
- `Ratelimit.slidingWindow(5, "10 m")`, keyed by IP, `prefix: "ratelimit:contact"`.
- Instantiate the `Ratelimit` and `Redis` clients **at module scope** (outside the handler) so warm invocations reuse them; optionally enable the in-memory `ephemeralCache` to cut Redis calls under bursts.
- On `success === false` → `429` with a generic "too many requests" message. Optionally surface `Retry-After` / `X-RateLimit-*` headers from the result.
- This is the hard block you specified: 5 per IP per 10 minutes, sliding.

### 7.5 Cloudflare Turnstile (server-side Siteverify — mandatory)
- Client widget produces a token; send it in the JSON body.
- Server POSTs to `https://challenges.cloudflare.com/turnstile/v0/siteverify` with `secret`, `response` (token), `remoteip`, and an `idempotency_key` (a UUID) so a timed-out retry isn't rejected as a duplicate.
- Tokens are **single-use** and expire after **5 minutes** — never cache/reuse them; reset the widget after each submit.
- Optionally assert `result.hostname` matches your domain and a fixed `action`.
- The client widget alone is **not** protection — the Siteverify call is what enforces it. Run it only server-side; the secret key never touches the browser.

### 7.6 Input handling / anti-injection
- Zod is the gate: reject before sending.
- Email header-injection: never interpolate user input into `from`/`to`/`subject`. User values go only into `reply_to` (validated email) and the body. The Resend SDK takes structured fields, which avoids classic SMTP header injection.
- HTML email body: escape all user input (or use React Email, which escapes by default). Strip control characters / newlines from name and email fields.

### 7.7 Secrets & transport
- All secrets server-only; only the Turnstile **site** key is public.
- Don't leak which layer failed: map internally to coarse, generic client messages (`400` invalid, `403` verification failed, `429` too many requests, `500` something went wrong). Log detail server-side only.
- Same-origin by default (no permissive CORS on this route).

---

## 8. Performance

- **Fail-fast ordering** (§2): local/free checks reject junk before any Redis/Cloudflare/Resend call.
- **Reuse clients across invocations:** declare Redis/Ratelimit/Resend instances at module scope, not per request.
- **Runtime:** default **Node.js** runtime is the simplest correct choice (Resend SDK + libphonenumber metadata + Upstash HTTP all work). Edge is possible (lower cold-start) but not worth the constraints here.
- **Keep heavy phone metadata server-side** (see §5) if you want to trim the client bundle; otherwise the accepted bundle cost is fine.
- **Client:** disable the submit button while in flight (prevents double-submit and wasted Turnstile tokens); lazy-load the phone input if it bloats first paint.
- **Don't block the response on non-critical work** — if you later add analytics/logging, fire-and-forget it; the user's success response shouldn't wait on it.
- Resend free tier rate limit is ~2 req/s; for a contact form that's irrelevant, but it's why we don't send notification + auto-reply in a tight parallel loop without need — send them sequentially or with a tiny guard.

---

## 9. UX, accessibility & i18n

- **RTL/AR:** `dir="rtl"` on the form; AR + EN labels and error messages. The current placeholders are Arabic — keep, but add real `<FieldLabel>`s (placeholders are not labels).
- **Fix current markup bugs:** every input currently has `id="name"` (duplicate IDs, broken label association) and no `name`/state wiring — replace with RHF-registered fields and unique ids.
- **States:** idle → submitting (spinner, disabled) → success (clear inline confirmation) → error (inline, `aria-live="assertive"`).
- **429 UX:** friendly "you've sent a few already, try again in a few minutes."
- **Turnstile failure UX:** reset widget, ask the user to retry; don't hard-fail the whole form silently.

---

## 10. File / folder structure

```
app/
  api/
    contact/
      route.ts            # POST handler: the entire server surface
lib/
	actions/
		contact/
		  contact-schema.ts       # shared zod schema (client + server)
		  rate-limit.ts           # Upstash Ratelimit/Redis singletons
		  turnstile.ts            # siteverify helper (with idempotency + timeout)
		  email.ts                # Resend send helpers + the verified/fallback mode switch
		  get-ip.ts               # Vercel-correct client IP helper
	emails/                   # optional React Email templates
	  Notification.tsx
	  AutoReply.tsx
components/
    ContactForm.tsx       # Client Component: RHF + zod + Turnstile
```

Keep `ContactForm.tsx` a Client Component (`"use client"`); the page that renders it stays a Server Component by default.

---

## 11. Implementation checklist (ordered)

1. **Provisioning (no code):**
   - Create Turnstile widget → get site key + secret; restrict allowed hostnames.
   - Create Upstash Redis DB (or via Vercel Marketplace integration) → copy REST URL + token.
   - Create Resend account + API key (sending-access, least privilege); confirm `OWNER_FALLBACK_EMAIL` is the account email.
   - Add all env vars to Vercel (Production/Preview/Dev).
1. `lib/actions/contact/contact-schema.ts` — zod schema (incl. strict phone + honeypot).
2. `lib/actions/contact/rate-limit.ts`, `lib/actions/contact/turnstile.ts`, `lib/actions/contact/get-ip.ts`, `lib/actions/contact/email.ts` (mode switch).
3. `app/api/contact/route.ts` — wire the §2 pipeline, generic error mapping.
4. Refactor `ContactForm.tsx` → RHF + resolver + labels + Turnstile widget + states + RTL.
5. Email templates (start plain, upgrade to React Email if desired).
6. Test (§12).
7. Ship in **fallback mode** (`RESEND_DOMAIN_VERIFIED=false`).
8. When the domain is paid + verified in Resend (DNS records added), set DNS `from`/`to` envs and flip `RESEND_DOMAIN_VERIFIED=true`. No code change.

---

## 12. Testing plan

- **Turnstile:** use Cloudflare's documented test keys (always-pass / always-block / forced-interaction) in dev; production keys reject dummy tokens. Verify a forged/blank token is rejected by Siteverify.
- **Rate limit:** fire 6+ requests from one IP inside 10 min → expect `429` on the 6th; confirm a different IP is unaffected; confirm window slides.
- **Honeypot:** submit with the hidden field filled → expect silent `200`, no email sent.
- **Phone:** valid international numbers pass; local-without-country / junk fail.
- **Fallback mode:** confirm notification lands in `OWNER_FALLBACK_EMAIL`, `reply_to` is the submitter, and **no** auto-reply is sent.
- **Production mode:** flip flag, confirm notification → client inbox and auto-reply → submitter.
- **Abuse/injection:** newline-laden names, oversized body, non-JSON, GET → all handled with generic errors.

---

## 13. Cost (all free-tier friendly)

- **Turnstile** — free.
- **Upstash Redis** — free tier ample (1 command per submission).
- **Resend** — free tier ~100 emails/day, 3,000/month; 1–2 emails per submission.
- **Vercel** — Hobby/Pro both fine; this is one serverless function.

---

## 14. Open decisions for the stakeholder

- **Sender address once verified:** `noreply@` (no inbound) vs `contact@` (replies reachable). Recommend `from: noreply@`, `reply_to: contact@`.
- **Do they want a copy of submissions stored anywhere** (sheet/DB), or is email sufficient? (Default: email only.)
- **Auto-reply copy** (AR/EN wording, branding).
- **Domain verification ownership:** who adds the Resend DNS records, and by when — this is the gate for leaving fallback mode.
