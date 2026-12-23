# Notes: Weekday client, Forward Deployment Engineer (Bengaluru), 2026-12-21

Built from the inventory in `inventory.md` (he said "go" to the proposal as written, without answering the 7 open questions). One full A4 page, Jake's default spacing, compiles with no overfull boxes, pdftotext reads in order.

## What was emphasized
- Headline in the post's title: Forward Deployment Engineer | Python, TypeScript, LLMs, AI Agents | Cairo, Egypt | Open to Relocation (Bengaluru).
- Summary: problem solver since childhood; works with business stakeholders; loosely defined problems to LLM applications and AI agents, discovery and prototyping to production.
- eksaudi and Tbarak titled Forward Deployment Engineer (standing rule). eksaudi leads with the CRM deployed to production in a day with Docker; then the GenAI spec and 100+ orders. Tbarak leads with owner discovery and requirements, then the static-export trade-off with PageSpeed, then training and about 30 B2B inquiries.
- Concentrix one 2-line bullet. Revolution Media kept as one line (every tech entry stays).
- AI Task Platform: real users, REST API and integration, distributed workers with load-test numbers, worker monitoring, RAG and evaluation; In progress line for AWS, Kubernetes and observability.
- School Management System 2 bullets (v1.0 in 3 days, CI/CD with 450 tests). PAB 1 line as AI agent proof.
- Cut for space: Tbarak contact form and the 65% page-weight detail, eksaudi site rebuild, the AI-coding-agents/32 PRs bullet, School tenancy and v2, NVIDIA details, Computer Security in coursework, Redis/Celery/pytest in Skills (Celery still in the project stack line).

## Keyword coverage
About 12/34 in the base CV, 27/34 here. Missing: Java, Go, C#, data engineering, microservices, data structures, GCP/Azure, debugging as a word. The post only needs one language, so Python covers it.

## In progress items (make past tense or remove before the interview)
- AWS cloud-native deployment of the AI Task Platform with Kubernetes; observability with logging and metrics. Not started as of 2026-12-21.

## Open questions he has not answered yet
1. Any hands-on GCP, AWS or Azure?
2. Any Java, Go or C#?
3. Any Sentry, Grafana, Prometheus or logging tool?
4. A live production fix beyond the CRM build blockers?
5. Kubernetes "In progress" OK?
6. Data Structures course? (left off the CV)
7. "Open to Relocation (Bengaluru)" OK?

## Gaps (interview prep only)
- About 1 year of paid tech work vs 2+ years.
- No microservices, no GCP/AWS/Azure, no Kubernetes, no observability stack.
- No financial services or regulated industry work.
- Bengaluru relocation from Cairo vs the Concentrix job.

## Likely interview questions
- Walk us through taking something from prototype to production. (CRM in one day: 2 PRs on build blockers, Docker, Northflank, Neon)
- Tell us about an ambiguous business problem you turned into a solution. (Tbarak: owner interview, requirements, static export when he ruled out server fees)
- How do you know your system works under load and in production? (Locust 2,000 jobs, 517 jobs/min, heartbeats, reapers)
- Where do LLMs fail and how do you guard against it? (hallucinated quote, guardrails, skip not fatal)
- How would you deploy this on AWS? Be ready to explain the In progress plan.
