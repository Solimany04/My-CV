# Notes: PwC ETIC, Python Developer - Associate (734201WD)

Built 2026-12-18 from `base/cv.tex` (main), with the backend layout of the Synapse Analytics CV.

## What was emphasized

- Headline in the post's title: "Python Developer | Backend: Django, Django REST Framework, PostgreSQL, LLM Integration | Cairo, Egypt". No Open to Remote (Cairo onsite role).
- Summary (2 lines) mirrors the post: owns features from requirements to CI/CD deployment, secure and scalable Django REST APIs on PostgreSQL, LLMs, problem solver, English-speaking stakeholders.
- Projects above Experience, because the backend proof lives there.
- AI Task Platform, 5 bullets: LLM jobs to a local model; DRF RESTful API; Celery/Redis messaging with row locks across distributed workers (answers "messaging systems" and "distributed systems"); load test (performance and scalability); local RAG pipeline (answers "integrate LLMs" and "data pipelines for AI").
- Load test now matches docs/performance.md: 2,000 jobs end to end at 517 jobs/min, 0 duplicate claims; reads measured on a 10,000-job database. The base CV's "on 10K jobs: 517 jobs/min end to end" wording was not used.
- School Management System, 4 bullets: end-to-end delivery as product owner and tech lead, 24 PRs reviewed (answers "own end-to-end delivery" and "code reviews"); data modeling in PostgreSQL with N+1 guards; security for 4 roles; CI/CD gating deploys with per-PR preview databases.
- PAB cut to 1 line (backend only).
- eksaudi: Ordira production deploy with Docker only. Tbarak: performance pass plus the owner-constraint decision (stakeholders, client-facing). Concentrix bullet unchanged, client not named.
- Education says "Graduated 2026" (his instruction, 2026-12-18). Coursework line per his 2026-12-15 rule. NVIDIA AI for All added as one line for the OpenAI/LLM API keyword. DEPI kept as one line.
- Skills grouped in the post's terms: Backend, Databases, Messaging and Distributed, Testing and DevOps, AI. Large Language Models (LLMs) spelled out once.

## Keyword coverage (pdftotext, 31 terms from the post)

- Base CV: 12/31
- This CV: 24/31
- Still missing (no study or use on record, so not on the CV): microservices, MySQL, Kubernetes, Azure/AWS, agile, mentoring, monitoring.
- Partial matches to be ready to explain: "data pipelines" is the RAG embedding pipeline and CI/CD pipeline, not ETL; "messaging" is Celery with Redis as broker, not Kafka/RabbitMQ; "distributed workers" are the user PCs and Celery workers, not microservices; OpenAI API is from the NVIDIA course, his own code uses local models.

## Gaps

- 1+ years backend with ownership: paid tech work is about 10 months (Tbarak Jan-Oct 2026, eksaudi Oct-Dec 2026), mostly frontend; backend proof is volunteer and own projects (May 2026 on).
- No microservices, Kubernetes, Azure or AWS, Kafka or RabbitMQ, MySQL, ETL.
- No hosted LLM API (OpenAI, Azure AI) in his own code.
- No mentoring of juniors; no production monitoring or on-call; no Agile/Scrum proof.
- Posting shows "Job Posting End Date: November 29, 2026" although listed as posted 2 days ago (read 2026-12-18). Apply anyway if the Apply button works.
- Onsite at ETIC Cairo vs the Concentrix job schedule.

## Likely interview questions

1. Walk me through a feature you delivered end to end. (School Management System: requirements, ADRs, DRF API, CI/CD, deploy.)
2. How do you prevent two workers from claiming the same job? (FOR UPDATE SKIP LOCKED, idempotency keys, reapers.)
3. What did the load test show and what did you change? (1 to 4 server processes, 52.9 to 120 req/s, p95 770 to 240 ms.)
4. How do you find and fix N+1 queries in Django? (select_related/prefetch_related, query-count test guards.)
5. Session auth vs JWT: why both in the school system?
6. How would you integrate OpenAI or Azure OpenAI into a Django service? (Retries, timeouts, structured output, async via Celery, secrets.)
7. Monolith vs microservices: when would you split the AI Platform? Kafka vs Redis as a broker?
8. How much of the code did AI agents write, and how did you review it? (Be open: he specified, reviewed, merged and debugged.)
9. A stakeholder asks for something that conflicts with a technical constraint: example? (Tbarak static export.)
