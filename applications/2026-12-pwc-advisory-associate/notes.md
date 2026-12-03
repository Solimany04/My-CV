# Notes - PwC Associate, Advisory (Technology)

2026-12-03. Built from `base/cv.tex`. One page, A4, text layer checked with `pdftotext`.

## Verdict

Apply. Associate is PwC's entry grade, and he meets the essential requirement (CS degree) plus most of the core
stack: Python web APIs, React/Next.js, PostgreSQL and AI integration. The one core gap is FastAPI.

## Requirement map

| Requirement | Evidence | Status |
| --- | --- | --- |
| CS degree (essential) | B.Sc. CS & IS (AI dept), 6th of October University, 2026 | Met |
| Python or Node, enterprise-level web apps | AI Platform (Django/DRF, API keys, rate limits, load test, 247 tests), PAB | Partly: real Python apps, not enterprise scale |
| Python Web APIs using FastAPI | Versioned REST API in Django REST Framework, OpenAPI, ASGI/uvicorn | Gap: no FastAPI |
| React, preferably Next.js | Tbarak (Next.js 16 + TypeScript), AI Platform and PAB frontends, DEPI | Met |
| Integrate AI into existing platforms | Chat summaries + semantic search added to the live platform; local LLM workers; PAB MCP bridge | Met |
| PostgreSQL | AI Platform, PAB (row locks, Neon) | Met |
| Azure DevOps, CI/CD, Kubernetes, Docker (plus) | Docker; CI on every PR with GitHub Actions | Partly: no Azure, CD or Kubernetes |
| Problem solving, attention to detail | Tbarak font-loading trace (57 runs), zero duplicate claims under load | Met |

## What was emphasized

- Headline: "Full-Stack Developer | Python Web APIs, React/Next.js, AI Integration"; dropped "Open to Remote"
  (post gives no location; PwC Advisory Associates usually work from the office with clients).
- Summary uses the post's words: Python web APIs, React/Next.js, PostgreSQL, integrating AI into existing platforms,
  English-speaking clients (Advisory is client-facing).
- AI Platform: "Python API", row-lock bullet added, last bullet reworded to "Integrated ... into the live platform".
- Tbarak moved above eksaudi (stronger Next.js/TypeScript evidence).
- PAB cut to 2 bullets, AI-integration bullet reworded with "Integrated".
- Skills section renamed "Skills" and grouped like the post (Backend, Frontend, AI Integration, Data/DevOps/Testing).

## Keyword coverage (16 keywords from the post)

Before (base CV): 8/16. After: 10/16.
Matched: Computer Science, Python, Node (DEPI), Web APIs, React, Next.js, integrating AI, PostgreSQL, Docker, problem solver.
Missing, kept off the CV: FastAPI, Azure DevOps, CI/CD (only CI), Kubernetes, "enterprise" web applications, attention to detail (shown, not stated).

## Gaps

- FastAPI: none. Fastest fix: build a small real FastAPI service (for example a public read API for the AI Platform)
  and only then add it.
- No Azure, Kubernetes or CD pipeline.
- Experience is volunteer, personal and small-company work, not enterprise.

## Likely interview questions

- Django REST Framework vs FastAPI: what changes (async, Pydantic, dependency injection)?
- How did you stop two workers from claiming the same job? Why row locks over Redis locks?
- Walk through the load test: what bottleneck did 4 processes fix?
- How would you add an LLM feature to a client's existing system safely (privacy, cost, failure modes)?
- How much of the code did Claude Code write, and how did you review it?
- Advisory: tell us about balancing conflicting stakeholder demands (Concentrix, Tbarak owner + designer + DevOps).
