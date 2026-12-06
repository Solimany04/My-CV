# Base CV: why it looks like this (read before building any new CV)

Last updated 2026-12-06 (eksaudi: title Software Engineer, Oct to Dec 2026, website rebuild and Ordira bullets). This file goes with `base/cv.tex` / `cv.pdf`. It explains every choice and every correction AbdurRahman made, so a new chat can build or tailor a CV without repeating the same mistakes. His corrections override anything in older CVs, older notes or the knowledge base.

## 1. Who he is and what he is after

- Abdelrhman Sherif Mahmoud ("AbdurRahman"), Cairo, Egypt. Junior. B.Sc. Computer Science & Information Systems (AI Department), 6th of October University, CV says "Coursework completed, graduation pending" (his choice, 2026-12-05; replaces "Graduated 2026").
- Goal: **any technical job**: full-stack, backend, frontend or AI. Junior/entry level, remote, mainly Europe. Applying from January 2027.
- **In his market "full-stack" means mostly backend.** Backend depth is what reviewers judge. Feedback already received: "the backend on the CV looks thin." A backend sprint on the AI Platform is planned (see `AI-Platform-backend-sprint-notes.md` in the CV knowledge base, "Backend sprint notes" tab of the BYOC KB).
- Main stack: Python/Django + PostgreSQL + React/Next.js. TypeScript and Node second.
- Fluent English; works with native English speakers daily (Concentrix). This is part of his pitch for remote work.

## 2. Final decisions and the reason for each

| Part | Decision | Why |
| --- | --- | --- |
| Title | "Full-Stack Developer \| Python/Django, React/Next.js, LLM Integration" | He wants any technical job. "Full-Stack AI Engineer" filters out plain web and backend roles and invites ML-depth questions a junior can't defend. AI is the differentiator, not the title. |
| Summary | Exactly 2 lines. Current text: "Full-stack developer building AI products and automation with Django, PostgreSQL and Next.js, including self-hosted LLMs for private data. Root-cause problem solver who works fluently with remote English teams." | He wants it short, catchy, professional. It must mention working with English-speaking remote teams. It must show mindset in a few words. |
| Local LLMs | Pitch them on **privacy**, never on cost | His view, and correct: cloud GPUs are better except for people who won't send their data to a data center. "Instead of paid cloud GPUs" was rejected. |
| Privacy wording | "so no AI provider ever sees the data" | Accurate. Do **not** write "data never leaves the PC": job inputs pass through his Django server and are stored in Neon PostgreSQL (a cloud database). |
| AI Task Platform | First entry under **Projects** (his request 2026-12-05), volunteer for MUST University's Faculty of Pharmacy named in the first bullet | His strongest full-stack evidence: Django + Channels + PostgreSQL + Next.js + local LLM worker, 154 tests, CI, 19 PRs merged in 6 days. |
| "Telegram bot" | Never as a headline or first bullet | His words: a Telegram bot is not an achievement in this field and is bad for marketing. Lead with the platform. The old bot is one short last line: "Grew out of a workflow that automated quiz creation for pharmacy students: 1.1K+ quizzes, zero cloud spend." |
| Experience order | eksaudi (Oct to Dec 2026, ended 2026-12-06), Tbarak (Jan to Oct 2026), Concentrix (one bullet) | AI Platform moved to Projects on 2026-12-05. |
| Tbarak | "Software Engineer" (2026-12-03: "Digital Transformation Specialist &" dropped, reads as non-tech to full-stack reviewers and ATS; eksaudi entry is "Software Engineer, eksaudi" (his request 2026-12-06, was Web Developer) with no RAVEN Agency mention), **Tbarak Textiles, Jan 2026 to Oct 2026** | It was a **job, not freelance**, and it **ended in October 2026**. Older notes saying "freelance, fixed fee, on call" are wrong. |
| Concentrix | One two-line bullet (2026-12-04, his corrections): "Explored the software architecture of a top global tech company's enterprise CRM while resolving English cases in it under pressure and conflicting demands, as one of the floor's top performers in my first corporate job." | Written for a technical recruiter: keep "enterprise CRM" (a tech word in a non-tech job), "under pressure", "conflicting demands" and exploring the CRM's software architecture (his addition). "First corporate job", not "first professional job": Tbarak (Jan 2026) was an earlier job. Do NOT add KPIs, quality audits or other call-center terms. Still last in Experience. Don't name the client company. "Top performers" is his own assessment; no formal ranking. |
| Skills section | At the **bottom** of the page | HR does not read skills first. It stays for ATS keyword matching. Each tech entry also opens with its own "Tech Stack" line. |
| Automation keywords | Allowed only with proof | Webhooks (Telegram webhooks), background job queues with Celery and Redis (first quiz bot), browser automation with Playwright (PAB), GitHub Actions. **Never** add n8n, Zapier, Make, Airflow, RPA or UiPath unless he has used them. |
| Mindset | Shown through bullets, not adjectives | The Tbarak bullet he liked: "When the owner ruled out server fees, re-architected the site as a static export with WhatsApp contact, acting as the technical voice between him, the designer and a DevOps engineer." A decision under a real constraint. |
| Paper | A4, one page | European market. |

## 3. Mistakes already made and corrected (do not repeat)

1. **Assuming the target title.** Started from "Full-Stack AI Engineer"; he wanted any technical job. Ask what roles he is applying for before writing a title.
2. **Long summary.** A 3 to 4 line summary was rejected twice. Keep it at 2 lines, no filler.
3. **Unprofessional ("cringe") wording.** "For data too private to send to an AI provider" was rejected as unprofessional. Use plain, standard CV phrasing ("self-hosted LLMs for private data").
4. **Selling cost instead of value.** "LLMs on everyday hardware instead of paid cloud GPUs" was rejected. Sell privacy.
5. **"Telegram bot" first.** The entry used to open with "Built a Telegram bot...". Rejected.
6. **Skills section at the top.** Moved to the bottom.
7. **Bullets unrelated to full-stack.** Rejected as "unrelated to fullstack":
   - a low-level debugging story (Windows crash 0xc000001d traced to a CPU without AVX-512);
   - marketing/business wording on eksaudi ("reframed its ads from likes to orders, winning a paid trial").
   Keep every bullet about building, shipping or running software. Keep interview stories like the AVX-512 one for interviews, not the CV.
8. **Wrong facts from old notes.** Tbarak was written as freelance and ongoing. Always confirm employment type and end dates with him.
9. **Claiming a result that is not live.** The Tbarak PageSpeed numbers (61 to 94-97, page weight -65%) were measured on the `perf` preview. The PR was never opened, so production does not show them yet. Either he merges it, or the bullet says "on the preview build". Check before sending any CV.
10. **Unproven skills on older CVs.** LangChain, RAG, agentic AI, MongoDB, Express, Agile/Scrum, CI/CD for Notely and Cypress were on older CVs without proof. He says he doesn't know MongoDB and only followed Express tutorials. None of these go on a CV until a project proves them. RAG gets added only after the backend sprint ships it.

## 4. Content rules

- Facts only from him or his own source docs (the CV knowledge base and the area knowledge bases). Never invent employers, dates, metrics or tech. Never round numbers up.
- AI coding agents: Claude authored 28 of 47 commits on AI-Platform and 12 of 30 on PAB. He wrote the specs, reviewed and merged the PRs, and debugged on real hardware. Wording like "built", "led" or "directed" is fine. He must be ready to explain the split in interviews; don't hide it.
- v2 (2026-12-02) made the AI Platform entry backend-heavy: REST API, Celery + Redis, load test numbers from `docs/performance.md`, local chat summaries; 247 tests (194 backend, 53 worker), 32 merged PRs. To make room, the University AI Projects entry, the eksaudi CRM/spec bullet and the Tbarak Tech Stack line were dropped. Load-test numbers are quoted exactly as measured (52.9 req/s, not 53).
- Projects dropped and why: **Notely** (old and weak, not worth rebuilding), **freelance e-commerce** (low value next to Tbarak). University ML work is compressed to one entry.
- MUST role title "Full-Stack AI Developer (Volunteer)" is not yet confirmed by him (the October CV said "Backend Developer").
- PAB (2026-12-03, his request: full-stack, backend first, more words): 4 bullets led by the Django/DRF/PostgreSQL dashboard backend, then job-state correctness across reconnects (1.8 s push in a simulated test), the parallel build against one API contract, and last the MCP/extension bridge with hub/peer election (Gemini live, 3 sites beta, 240 tests). Do not claim full-resolution capture: the 2.3.1 fix is not re-tested live.
- Skills section (2026-12-03, his request): renamed "Additional Skills" and lists only proven skills that appear nowhere else on the page (pytest, Vitest, ASGI, webhooks, Telegram Bot API, Zod, Fernet, Tailwind, shadcn/ui, next-intl, Keystatic, Lighthouse, Bootstrap 5, llama.cpp, bge-m3, JSON-schema output, PyTorch, TensorFlow, Hugging Face, Pandas, Git, GitHub Actions, Playwright, Cloudflare Tunnel, Vercel, Linux CLI, Claude Code). No Languages row: he did not ask for it and removed it (2026-12-03); English is already in the summary. When a bullet starts naming one of these, drop it from the section. Linux CLI is basic level by his own account.

## 5. Format rules (LaTeX)

- Jake's Resume template, A4, 11pt, one page. Compile with `latexmk -pdf`.
- **Do not add `\usepackage[T1]{fontenc}`**: it breaks the fi/ff ligatures in the text layer, so ATS reads "ne-tuned" and "oer". Check with `pdftotext cv.pdf -` that the text extracts cleanly.
- Bullet length on A4: a line holds about 108 to 110 characters. Aim for one full line (90 to 105) or two near-full lines (190 to 210). **No orphan words** on a last line; render the page and look.
- 2 to 4 bullets per tech entry: action verb, what, how, measurable result.
- Links: name headings link to the repo or live site (AI-Platform repo, tbarak.org, PAB repo, eksaudi.com).

## 5a. eksaudi entry (2026-12-06, his requests)

- Title Software Engineer, Oct 2026 to Dec 2026 (work ended 2026-12-06). 3 bullets: the eksaudi.com rebuild (Next.js 16, TypeScript, Tailwind v4, shadcn/ui, type-checked build, $0 on Cloudflare; auto-deploy not claimed, first Workers build pending); Ordira deployment, framed by him as "side work for eksaudi"; one line on the mobile inbox system design and AI chat-quality review planning (specs and PRDs, not built).
- Ordira facts come from his Ordira HANDOFF.md section 11: deployment and DevOps lead on Hagar's multi-tenant CRM (React 19, NestJS 11, PostgreSQL 18); live on Northflank + Neon on 2026-11-22, zero cost, in one day; PR #1 (build fixes) and PR #2 (single-container Docker setup) merged, Claude wrote and tested the files, he reviewed and deployed. Interview answers: one container for the SameSite cookie and live updates, Neon pooling off for LISTEN/NOTIFY, Postgres 18 for uuidv7().
- Tailwind and shadcn/ui left Additional Skills (now named in the eksaudi bullet).

## 5b. Tbarak entry (2026-12-05, his corrections)

- Do **not** sell "bilingual / right-to-left" as an achievement (his words: "not a thing"). next-intl (i18n, RTL) stays only in Additional Skills.
- 4 bullets: site + Keystatic CMS at $0 on Cloudflare Pages; performance pass (perf branch merged into master 2026-12-02, so the numbers are live); bot-resistant contact form; static-export decision with WhatsApp contact.
- Contact form is real code on branch `draft/contact-form` of Solimany04/tbarak-landing-page: Next.js route handler with honeypot, shared Zod schema, strict phone check (libphonenumber-js), Upstash sliding-window rate limit (5 per 10 min), Cloudflare Turnstile, Resend notification + auto-reply. Not deployed (the live site is a static export); the bullet says it was kept on its own branch.

## 6. Open items

- Portfolio site is built (Next.js static export) but not online yet: he needs to create an empty GitHub repo `portfolio`; then its link goes in the CV header.
- Demo GIFs for AI-Platform (recorded on his PC via Claude in Chrome) and PAB (his screen recording, trimmed).
- Backend sprint (v2) is on the CV. Next numbers to add only once measured: chat summary speed on his PC.

## 7. How to use this file in a new chat

Give the new chat `base/cv.tex` (or `cv.pdf`) plus this file. The new chat should:
1. Ask what job or job type the CV is for (or read the job post).
2. Copy `base/cv.tex` to `applications/<YYYY-MM>-<company>-<role>/cv.tex` and tailor only there: headline, summary emphasis, bullet order, keywords.
3. Keep every decision in section 2 unless he changes it, and avoid every mistake in section 3.

## 8. His rule on relevance (2026-12-03)
- Anything that does not help the target job comes off the CV (example: "retail and e-commerce client accounts" under Concentrix was removed as irrelevant to a full-stack application).
- Never drop a tech-relevant entry (e.g. DEPI) to make room for a non-tech one (Concentrix). Shorten bullets first.
