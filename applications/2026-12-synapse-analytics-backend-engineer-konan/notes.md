# Notes: Synapse Analytics (Egypt), Backend Engineer II (Konan)

Built 2026-12-15 from `base/cv.tex` (main) on branch `synapse-analytics-cv`. Persona: Backend (Django), CV 2 in the Persona strategy tab.

## What was emphasized

- Headline: Backend Engineer | Python, Django Rest Framework, RESTful APIs, PostgreSQL, Docker, CI | Cairo, Egypt. Job title from the role name; "II" left off (a level, not a skill). No "Open to Remote".
- Summary (2 lines): AI products with Python, Django Rest Framework, PostgreSQL and Docker, from load-tested RESTful APIs to self-hosted LLMs for private data (fits Synapse's on-premise deployments for banks); root-cause problem solver, fluent with English-speaking teams.
- Projects above Experience (backend proof lives there), as on the Cyparta CV.
- AI Task Platform first (closest to Konan: it schedules model jobs onto worker machines and tracks their state): DRF API with hashed keys and encrypted secrets, row locks (FOR UPDATE SKIP LOCKED), Celery/Redis, Locust load test with read scaling, 247 tests and CI. Chat-summary bullet cut for space.
- School Management System second, 4 bullets mapped to the post: business needs to a live system as product owner; security (session + CSRF, rotating JWTs, server-side role scoping); database integrity and N+1 guards (SQL and optimization); GitHub Actions CI/CD with 391 pytest tests, Django deploy checks and per-PR preview databases. The ADR/release line was cut for space (still good interview material for "choosing the right technology").
- PAB cut to 1 one-line bullet (DRF backend, WebSockets across reconnects, 240 tests).
- eksaudi: only the Ordira bullet (Docker deploy, 2 merged PRs to a partner's repo = collaborative Git). Site rebuild and inbox/AI-review bullets cut.
- Tbarak: performance pass only (optimization). Contact form, CMS and static-export bullets cut for space.
- Concentrix: unchanged base bullet.
- Skills renamed "Skills" and grouped like the post: Backend, Databases, DevOps, Systems and Networking (UNIX/Linux, TCP/IP, network programming, operating systems), Application Security, Machine Learning (MLOps first).
- Education: a Coursework line (Databases (SQL), Networks (TCP/IP), Operating Systems (Linux), Machine Learning, MLOps). Added 2026-12-15 at his request: he studied all of these at university and says he understands them fully. His rule: topics he learned at university go on the CV with the post's keywords, to pass CV screening.

## Keyword coverage

Keywords (20): Python, Django, Django Rest Framework, RESTful APIs, scalable, Linux, TCP/IP, network programming, operating systems, continuous integration, automated testing, unit/functional testing, SQL, database optimization, application security, TLS/SSL/HTTPS, Git, Docker, Machine Learning, agile.

- Before (base CV): 5/20 (Python, Django, Linux, Git, Docker)
- After: 17/20 (adds Django Rest Framework, RESTful APIs, continuous integration, automated testing, SQL, query optimization, application security, HTTPS, Machine Learning, TCP/IP, network programming, operating systems; missing: scalable, unit/functional testing wording, agile)

## Gaps (not on the CV)

- Linux, TCP/IP, networking, operating systems, SQL and MLOps: on the CV from university coursework (his statement, 2026-12-15). Hands-on project proof is thinner (no Linux server deploy over SSH, no socket-level code, ORM-first SQL, no model serving), so revise the theory before interviews.
- TLS/SSL: HTTPS comes from Cloudflare (Pages, Tunnel) and Vercel, not certificates he configured himself. Confirm he is comfortable explaining HTTPS/TLS basics before the interview.
- Unit vs functional test split not recorded; the CV says "tests" and "automated testing", not "functional".
- Agile: no proof on record; not claimed.
- Level: "Engineer II" usually means 2 to 4 years; he has about 10 months of paid software work and no paid Django job. Graduation pending.
- No direct work with data scientists or business analysts on record; closest is Tbarak (owner, designer, DevOps engineer) and product-owner work on the school system.

## Likely interview questions

- Why Synapse? (AI decisioning for lenders; Konan MLOps; on-premise for banks that keep data in-house, which matches his privacy-first local-LLM work.)
- How would you serve an ML model behind a DRF API, and version or monitor it?

- Walk me through the AI Task Platform architecture. Why WebSockets to the worker? Why Celery and Redis?
- How does FOR UPDATE SKIP LOCKED stop two workers claiming one job? What happens without it?
- How did you run the load test, and why did 4 processes cut p95 from 770 to 240 ms?
- How do you design an idempotent API? How are API keys hashed and checked?
- Session + CSRF vs JWT: why both in the school system? How do refresh rotation and blacklisting work?
- What is an N+1 query and how did you detect and guard against it?
- Write a SQL query (joins, GROUP BY, window function) against a schema like students/classes/results.
- What happens in a TLS handshake? How does HTTPS reach a Django app behind Cloudflare?
- TCP vs UDP; what does a WebSocket sit on; processes vs threads.
- Linux: how would you deploy this Django app on a fresh Ubuntu server (gunicorn/uvicorn, nginx, systemd)?
- How much of the code did Claude write, and how do you review it? (He owned specs, decisions, reviews, releases and production ops; Claude wrote most of the code. Be open about it.)
- What ML concepts have you used? (DistilBERT fine-tuning, MobileNetV2 transfer learning, embeddings for semantic search, local LLMs.)
