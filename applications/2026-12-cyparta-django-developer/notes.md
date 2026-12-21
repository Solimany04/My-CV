# Notes: Cyparta Software House CV (2026-12-06)

Walk-in meeting the same day, 2–3 pm, 6th of October City. No job post; requirements inferred from the company profile (see job.md).

## What changed vs base/cv.tex
- Headline: "Full-Stack Developer | Python, Django REST Framework, PostgreSQL, Docker, Next.js, LLM Integration | Cairo, Egypt". Dropped "Open to Remote" (on-site company).
- Summary leads with Django REST APIs, PostgreSQL, Celery and Docker; "remote English teams" became "English-speaking teams" (still 2 lines).
- Projects moved above Experience: both Django projects (AI Task Platform, PAB) are the strongest evidence for a Django shop. Revert if he prefers Experience first.
- eksaudi: title Software Engineer (his request 2026-12-06, was Web Developer); Oct 2026 -- Dec 2026 (work ended 2026-12-06). Three bullets: the Next.js 16 / TypeScript / Tailwind v4 / shadcn/ui rebuild; Ordira deployment as side work planned for eksaudi (his framing, 2026-12-06), from the Ordira HANDOFF.md section 11 (live on Northflank + Neon Postgres 18 on 2026-11-22, zero cost, one day; PR #1 build fixes and PR #2 single-container Docker setup, both merged, Claude wrote and tested the files, he reviewed and deployed); and one line on the mobile inbox system design and AI chat-quality review planning (PRDs/specs, not built). Tailwind and shadcn/ui left Additional Skills. Auto-deploy of eksaudi.com not claimed: its first Workers build is pending.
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
- Ordira deployment: why one container (same-origin cookie, live updates), why Neon pooling off (LISTEN/NOTIFY), why Postgres 18 (uuidv7), why a fork. Be clear that Claude wrote the PR files and he ran the deployment.
- Walk through the AI Task Platform: models, how a job moves from API to Celery to the worker, how stuck jobs are requeued.
- How do idempotent jobs and hashed API keys work in your DRF API?
- What did the Locust load test show, and why did 4 server processes help?
- Django ORM: select_related vs prefetch_related, migrations, N+1 queries.
- Write a Dockerfile and docker-compose for a Django + PostgreSQL + Redis app.
- How would you model an HR or CRM module (employees, roles, permissions)?
- How have you added LLM features to a Django app, and how do you keep data private?

## 2026-12-08 update: School Management System added
- New first project: School Management System (github.com/Solimany04/School-Management-System), written as if v1.0/v1.1 is done, at his request. He is still building it; the CV describes the planned scope (DRF API, 14 models incl. attendance and fees, hybrid session + JWT auth, role-scoped permissions with per-role tests, DB constraints, Docker Compose, CI, OpenAPI, seeded demo logins). Dated "Dec 2026". AI features (v2.0) not claimed.
- Before sending: the repo is linked, so it should show these features, a README and Lama Dev tutorial credit. No live URL on the CV until it is deployed.
- To fit one page: dropped the AI Platform chat-summaries bullet (247 tests folded into the API bullet), PAB "job state across reconnects" bullet, Tbarak static-export re-architecture bullet, eksaudi mobile inbox bullet, and the Frontend line in Additional Skills.

## Likely questions on the school system
- Why session cookies for the browser and JWT for services? How does CSRF work with the Next.js proxy?
- How do role-scoped querysets work (get_queryset per role) vs object-level permissions?
- Which DB constraints did you add (CheckConstraint for exam-or-assignment, UniqueConstraint on attendance) and why in the DB, not only in serializers?
- How do you create a User and its profile safely (transaction.atomic)?
