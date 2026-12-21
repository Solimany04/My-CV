# Notes: Nexus Analytica, Full-Stack Developer (Cairo), 2026-12-03

Post: job.md (posted 22 Nov 2026). On-site, Science and Innovation Park, Cairo. Full-time. Mid-level (3-6 yrs) and Senior (6+).
Stack: Django + DRF, React, PostgreSQL/MySQL, Celery + Redis, Django Channels, Docker, Azure. Domain: energy (meters, PPA invoicing, real-time plant monitoring).

## What was emphasized (vs base/cv.tex)
- Headline: dropped "Open to Remote" (on-site Cairo job); added "Real-Time Systems" because live meter readings and remote commands over WebSockets are their core feature.
- Summary: "owns features end to end" (their wording), DRF, WebSockets, Celery, Docker, CI/CD; native Arabic (a listed nice-to-have) plus fluent English.
- AI Platform bullets reframed around what they build: commands to remote devices over Django Channels with heartbeats, live status and reconnect; DRF permission classes; PostgreSQL row locks; Docker Compose; Claude Code (their must-have "AI coding tools").
- Tbarak moved above eksaudi (stronger React/TypeScript and performance evidence; their dashboards must work on mobile).
- Added the Energy Demand Forecasting project (time-series, pandas, Prophet, grid management): matches their domain and two nice-to-haves.
- PAB cut to 2 one-line-ish bullets (dashboard backend over WebSockets, MCP integration); energy and Claude Code bullets shortened to 1 line each to keep DEPI on the page.
- Skills renamed "Skills" and regrouped to mirror the post (Backend, Frontend, Databases and Delivery, Testing and AI). Languages row not used; Arabic is in the summary.

## Fixes made against the base CV (check and carry back if he agrees)
- Load-test bullet: base says "40 simulated workers on 10K jobs: 517 jobs/min". docs/performance.md says the database was seeded with 10,000 finished jobs and the end-to-end run was 2,000 jobs at 517.4 jobs/min. Reworded to "on a 10K-job database: 517.4 jobs/min end to end"; reads quoted as 52.94 (exact).
- Tbarak PageSpeed: now says "on the preview build" (CV lessons item 8: the perf PR is still not merged as far as the KB knows).

## Keyword coverage (41 terms from the post)
- Before (base CV): 20 / 41. After first pass: 32 / 41. After skills update (2026-12-03): 38 / 41.
- Still missing (he lacks them, so they stay off the CV): Redux Toolkit, D3, MQTT.
- 2026-12-03: he confirmed he has used JWT, multiple user roles, React Query, Material UI, Jest / React Testing Library, Azure and a charting library; added to Skills only (no bullet proves them yet). He asked not to record this in the knowledge base.

## Gaps (be ready to address)
1. **Experience: 3+ years required; he has about 1 year of professional tech work** (Tbarak Jan-Oct 2026, AI Platform since May 2026). The lowest level they hire is Mid-level 3-6 yrs. This is the biggest risk; the CV cannot fix it. Apply anyway, but expect a junior conversation.
2. JWT, multi-role permissions, React Query, Material UI, Jest / RTL, Azure, charts: he says he has used them (2026-12-03), so they are in Skills, but no public project shows them. The AI Platform uses session cookies + API keys and one demo role. Expect "where did you use X?"; have a concrete answer ready for each.
3. Redux Toolkit: not used.
4. D3: not used.
5. MySQL: none (PostgreSQL only; fine).
6. IoT (Modbus, MQTT, SCADA), Odoo, energy-sector work: none beyond the university forecasting project.

## Likely interview questions
- Live meter readings for 50 sites: how would you design it with Django Channels, Redis channel layer and Celery? (Map it to his worker heartbeat, 90 s offline rule and reconnect with backoff.)
- How do you stop a remote command from running twice? (select_for_update with skip_locked, idempotency keys.)
- Walk through the 1 vs 4 server processes load test. Why processes and not an index?
- JWT vs session vs API key auth: when would you use each? How would you add role-based access per stakeholder (developer, utility, regulator)?
- How would you model PPA monthly invoicing (meter readings, tariff, period) in Django? Where do migrations and query performance matter?
- The forecasting project: what does MAE 2,883 mean, and in what unit? How would you detect anomalies or faults in plant data?
- How do you use Claude Code day to day, and how much of the AI Platform code did you write yourself? (Claude authored 28 of 47 commits on AI-Platform; he wrote specs, reviewed and merged, debugged on real hardware. Be open about it.)
- Why move from Concentrix back to tech, and why energy?

## Before sending
- Confirm the MUST role title "Full-Stack AI Developer (Volunteer)" (still unconfirmed in the KB).
- Confirm the energy forecasting MAE unit (likely MW) and whether the project was solo or a team.
- Which level to apply for: Mid-level (only option for him); say so in the application.
