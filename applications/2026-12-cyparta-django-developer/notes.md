# Notes: Cyparta Software House CV (2026-12-06)

Walk-in meeting the same day, 2–3 pm, 6th of October City. No job post; requirements inferred from the company profile (see job.md).

## What changed vs base/cv.tex
- Headline: "Full-Stack Developer | Python, Django REST Framework, PostgreSQL, Docker, Next.js, LLM Integration | Cairo, Egypt". Dropped "Open to Remote" (on-site company).
- Summary leads with Django REST APIs, PostgreSQL, Celery and Docker; "remote English teams" became "English-speaking teams" (still 2 lines).
- Projects moved above Experience: both Django projects (AI Task Platform, PAB) are the strongest evidence for a Django shop. Revert if he prefers Experience first.
- eksaudi: Oct 2026 -- Dec 2026 (work ended 2026-12-06). Two bullets from the KB's eksaudi draft bullets: the Next.js 16 / TypeScript / Tailwind v4 / shadcn/ui rebuild, and the Ordira bullet (ran a partner's multi-tenant CRM locally, mapped its architecture and database access, built a merged demo tenant), chosen because Cyparta builds CRMs. Tailwind and shadcn/ui left Additional Skills (now in a bullet). Auto-deploy not claimed: the first Workers build is still pending.
- AI Task Platform load-test bullet uses the corrected wording (10K-job database, 517.4 jobs/min, 52.94 req/s), as on the django-angular-cv branch.
- PAB: dropped the "parallel build on one API contract" bullet to make room.
- Everything else as in base.

## Keyword coverage (inferred must-haves + nice-to-haves)
- Before (base): Python, Django, DRF, PostgreSQL, REST API, Docker, React, LLM present; Docker and DRF only in the stack line. 8 / 11.
- After: same 8 / 11, with Django REST Framework, PostgreSQL and Docker now in the headline and summary.
- Missing (gaps, not on the CV): Flutter, ERP/HR business systems built for a client, cloud deployment on a Linux server.

## Gaps to be honest about
- All Django work is on personal and volunteer projects; no paid Django job yet. He started formal Django study in Nov 2026, so expect fundamentals questions.
- Never built an ERP/CRM/HR system; closest is daily work inside an enterprise CRM at Concentrix.
- Docker: Docker Compose on the quiz bot and the AI Platform stack; no production deployment to a Linux server over SSH.
- Claude authored 28 of 47 AI-Platform commits and 12 of 30 PAB commits under his specs and review; be ready to explain the split.

## Likely interview questions
- Walk through the AI Task Platform: models, how a job moves from API to Celery to the worker, how stuck jobs are requeued.
- How do idempotent jobs and hashed API keys work in your DRF API?
- What did the Locust load test show, and why did 4 server processes help?
- Django ORM: select_related vs prefetch_related, migrations, N+1 queries.
- Write a Dockerfile and docker-compose for a Django + PostgreSQL + Redis app.
- How would you model an HR or CRM module (employees, roles, permissions)?
- How have you added LLM features to a Django app, and how do you keep data private?
