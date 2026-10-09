# Tbarak Textiles — Digital Transformation Specialist & Software Engineer

- Dates: Feb 2026 – Present (still there? unconfirmed)
- Location: Cairo, Egypt
- Company: one of the largest textile manufacturers in Cairo (his description)
- Live site: https://tbarak-nine.vercel.app/
- Stack: TypeScript, Next.js 16 (App Router, Server Actions), React 19, Keystatic CMS, shadcn/ui, Tailwind, next-intl (English/Arabic, RTL), Zod, Redis, Resend, Cloudflare (bot management, Turnstile, Workers + Pages deployment), @tsparticles / WebGL

## Business context
- Company worked almost exclusively through WhatsApp; needed a web presence without exposing the WhatsApp number to scrapers.
- Goal: high quality at minimal cost — no custom backend/database.

## What he did
- Coordinated stakeholders: designer, social media specialist, social media moderator, SEO specialist; established and led a marketing team; acted as the technical voice for non-technical stakeholders.
- Chose Keystatic (git-based headless CMS) so staff can edit content without a paid backend.
- Protected the WhatsApp number: hidden server-side behind a Next.js redirect + Cloudflare bot management against crawlers.
- Replaced a heavy video hero background with a tsparticles canvas/WebGL particle system: payload ~3–15 MB video -> ~35–45 KB, ~95% reduction, stable 60+ FPS.
- Zero-database serverless contact form with 5-layer fail-fast defense: request guards, honeypot, Zod validation, Redis rate limiting, Cloudflare Turnstile — malicious traffic dropped before paid API calls (Resend).
- Bilingual i18n with logical CSS properties (ms-/ps-) for RTL.
- Fixed shadcn carousel slide-recalculation bug; debugged low-level SVG errors; used IntersectionObserver for scroll effects.
- Cleaned designer assets (multi-layer edits in static images) for performance.
- Clean architecture and documentation for future developers; delegated tasks to a colleague (Khalid).

## Missing info
- Team size he led, employment type (full-time/contract/freelance), measurable business results (traffic, leads, inquiries, cost saved), Lighthouse scores before/after.
