# Notes - Chatbase, Full-Stack Engineer (Cairo)

2026-12-03. Built from `base/cv.tex`. One page, A4, text layer checked with `pdftotext`, no orphan words.

## Verdict

Apply. Stack overlap is strong (TypeScript, Next.js, PostgreSQL, LLM work, performance and reliability evidence),
and Chatbase sells AI agents for customer support, which is exactly the side of the conversation he works on daily at
Concentrix. The main risk is experience: about 1 year of shipped work vs 2+ asked. A human reviews every
application, so a clear, specific CV counts for more than keyword density here.

## Requirement map

| Requirement | Evidence | Status |
| --- | --- | --- |
| TypeScript, Next.js | Tbarak (Next.js 16 + TypeScript), AI Platform and PAB frontends | Met |
| Postgres | AI Platform (row locks, 10K-job load test), PAB | Met |
| Supabase | None | Gap |
| LLMs from every major provider | Local LLMs via llama.cpp (AI Platform), chat summaries + semantic search with embeddings, Claude-to-Gemini MCP bridge (PAB) | Partly: no hosted provider API (OpenAI, Anthropic, Gemini API) on record |
| Features end to end, design to production | AI Platform end to end; Tbarak with owner and designer | Met |
| Performance, reliability, quality at scale | 517.4 jobs/min, zero duplicate claims, p95 770 to 240 ms; retries, row locks, reapers; 247 + 240 tests, CI; Tbarak PageSpeed 61 to 94-97 (preview build) | Met at small scale; nothing near millions of conversations |
| 2+ years shipping production software | Tbarak Jan-Oct 2026, AI Platform May 2026-present | Gap: about 1 year |
| Strong problem solving | Font-loading trace (57 runs), reconnect-state bug, duplicate-claim prevention | Met |
| Customer-obsessed | Concentrix English support cases daily | Met (non-tech) |

## What was emphasized

- Headline: "Full-Stack Engineer | TypeScript, Next.js, PostgreSQL, Python, LLM Integration | Cairo, Egypt".
  The paste did not show the job title; if the posting says "Software Engineer", change the headline to match.
  "Open to Remote" dropped: the role is in Cairo.
- Summary (2 lines): shipping AI features end to end with the post's stack, backed by load tests and CI; English
  customer support conversations every day (ties Concentrix to Chatbase's product).
- AI Platform: Tech Stack line reordered TypeScript-first; "end to end" and "LLM jobs" in the first bullet;
  reliability bullet opens "Made delivery reliable" and includes the row-lock detail; last bullet "Shipped".
- Tbarak moved above eksaudi (stronger Next.js/TypeScript evidence); PageSpeed bullet says "on the preview build".
- PAB kept at 3 bullets (dashboard backend, reconnect correctness, Claude/Gemini bridge) for LLM and reliability.
- Skills renamed "Skills" and grouped Frontend, Backend and Data, AI, Quality and Tools; Locust added (proven by
  the load test).

## Keyword coverage (14 keywords from the post)

Before (base CV): 9/14. After: 10/14.
Matched: TypeScript, Next.js, PostgreSQL, LLMs, end to end, performance, reliability, quality, problem solving, customer.
Missing, kept off the CV: Supabase, "production software" with 2+ years, "design to production", "coding fundamentals"
(shown, not stated).

## Gaps

- Experience: about 1 year vs 2+. Don't stretch dates; let the load test and shipped features carry it.
- Supabase: none. It is hosted Postgres plus auth, storage and realtime; a small Supabase-backed feature (auth + a
  table with row-level security) would close this fast. Add it to the CV only after it exists.
- Hosted LLM provider APIs: none on record. Adding an OpenAI/Anthropic/Gemini API provider option to the AI Platform
  worker (with streaming and fallback between providers) would map directly to their stack.
- Scale: no production traffic close to millions of conversations.
- Logistics: on-site Cairo vs his full-time Concentrix job and his Europe/remote goal; decide before the CEO call.

## Likely interview questions

- Practical exercise: probably a Next.js + TypeScript feature touching Postgres and an LLM call. Practice building a
  small chat feature with streaming responses, error handling and a provider fallback in a few hours.
- How did you stop two workers from claiming the same job? Why row locks rather than a Redis lock?
- Walk through the load test: what was the bottleneck and why did 4 processes fix it? What would break first at 100x?
- How would you call several LLM providers behind one interface (timeouts, retries, rate limits, cost, fallback)?
- Supabase vs your Django + Postgres setup: what is row-level security and when would you use it?
- How much of the code did Claude Code write, and how did you review it?
- A customer says the agent gave a wrong answer: how do you debug it end to end?
- Tell us about critical feedback you took (CV corrections, Tbarak owner ruling out server fees).
