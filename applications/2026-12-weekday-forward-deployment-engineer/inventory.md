# Content inventory: Weekday Forward Deployment Engineer (2026-12-21)

Pick KEEP / MAYBE / DROP on anything you disagree with. No LaTeX is built until you approve. Sources: base CV, Velents FDE CV, Nasr City AI Engineer CV, Amman CV, KB tabs. Every bullet below is already on file; nothing new was invented.

## Headline and summary (proposed)

- Headline: **Forward Deployment Engineer | Python, TypeScript, LLM Applications, AI Agents | Cairo, Egypt | Open to Relocation (Bengaluru)**
- Summary (2 lines): Technical problem solver since childhood who works directly with business owners to turn loosely defined problems into production LLM applications and AI agents in Python and TypeScript, from discovery to deployment and adoption. Fluent English with remote teams.

## Section order (proposed)
Experience, then Projects, then Education and Training, then Skills. One page, Jake's default spacing.
Titles: eksaudi and Tbarak = **Forward Deployment Engineer** (your rule). Concentrix = Customer Service Agent.

## Experience

### eksaudi, Forward Deployment Engineer, Oct 2026 - Dec 2026
| # | Bullet | Mark | Why |
|---|---|---|---|
| E1 | Deployed a partner's multi-tenant CRM (React, NestJS, PostgreSQL 18) to production in one day at zero cost with Docker on Northflank and Neon, after 2 merged PRs fixed its build blockers. | KEEP (first) | Prototype-to-production, containers, production troubleshooting, enterprise integration |
| E2 | Turned the owners' needs into an AI solution spec for their CRM: an LLM reviews customer chats and flags tone, wrong info and missed sales with quotes; owners confirm or dismiss each flag. | KEEP | Discovery with stakeholders, GenAI applied to a business problem |
| E3 | Took a 27-year-old Cairo shop online with its owner; led a team of 7 to 100+ orders in 15 days. | KEEP | "Business outcomes and measurable impact" |
| E4 | Rebuilt eksaudi.com in Next.js 16, TypeScript, Tailwind v4 and shadcn/ui at $0 on Cloudflare. | MAYBE | TypeScript proof, but weaker than E1-E3 |
| E5 | Designed a mobile inbox system for the CRM. | DROP | Space |

### Tbarak Textiles, Forward Deployment Engineer, Jan 2026 - Oct 2026
| # | Bullet | Mark | Why |
|---|---|---|---|
| T1 | Interviewed the non-technical owner, wrote the requirements and shipped tbarak.org with AI coding agents, a designer and a DevOps engineer: Next.js, TypeScript and a CMS his team edits, at $0 hosting. | KEEP (first) | Discovery to production, works with DevOps, stakeholder-facing |
| T2 | Led a performance pass: mobile PageSpeed 61 to 94-97, page weight -65%, tracing a 1-2 s first-paint stall to font loading with Chrome traces and 57 test runs. | KEEP | Debugging, data-driven iteration, measurable impact |
| T3 | When the owner ruled out server fees, re-architected the site as a static export, acting as the technical voice between him, the designer and a DevOps engineer. | KEEP | Pragmatic speed vs cost trade-off, the post's "pragmatic engineering mindset" |
| T4 | Trained his team in person; with no ads, the site brought about 30 inbound B2B inquiries. | KEEP | Adoption and business outcome |
| T5 | Bot-resistant contact form (Zod, Upstash rate limiting, Turnstile, Resend). | MAYBE | Integration proof, but space |

### Concentrix, Customer Service Agent, Jul 2026 - Present
| # | Bullet | Mark | Why |
|---|---|---|---|
| C1 | Resolve English cases in a top global tech company's enterprise CRM, balancing client policy, team lead, quality and HR demands under pressure, as one of the floor's top performers; explored the CRM's software architecture from the agent's seat. | KEEP (one 2-line bullet) | Enterprise systems, stakeholder pressure, English |

### Revolution Media, Freelance Frontend Developer, May 2025, Remote
| # | Bullet | Mark | Why |
|---|---|---|---|
| R1 | Built an e-commerce storefront in React 19, Vite, React Router v7 and Tailwind CSS 4: product pages, cart, login and an EmailJS contact form. | KEEP (one line) | Your rule: every tech entry stays; adds months toward "2+ years" |

## Projects

### AI Task Platform (Python, Django, DRF, PostgreSQL, Celery, Redis, Docker, llama.cpp, bge-m3), May 2026 - Present
| # | Bullet | Mark | Why |
|---|---|---|---|
| A1 | Built an LLM platform for MUST University's Faculty of Pharmacy (volunteer): a Django orchestrator sends AI jobs over WebSocket to models on users' own PCs, so no AI provider ever sees the data. | KEEP (first) | LLM application in production, distributed system, real users |
| A2 | Integrated LLMs with a versioned REST API (DRF), PostgreSQL and the Telegram Bot API through webhooks; hashed keys, per-key rate limits, OpenAPI docs. | KEEP | REST APIs, system integration |
| A3 | Scaled across distributed LLM workers with Celery retries, reapers and heartbeats: 2,000 jobs at 517 jobs/min, zero duplicate claims; 4 server processes cut p95 from 770 to 240 ms. | KEEP | Distributed systems, scalable architecture, numbers |
| A4 | Monitored workers in live runs: 30 s heartbeats mark a PC offline after 90 s, reconnects back off, a reaper re-queues stuck jobs. | KEEP | Observability, monitoring, production troubleshooting |
| A5 | RAG with multilingual bge-m3 embeddings and vector similarity search; verified cross-language retrieval (0.78 vs 0.56). | KEEP | GenAI depth |
| A6 | Evaluated LLM output against source chats, caught a hallucinated quote and added guardrails; a bad answer is skipped, not fatal. | KEEP | Experimentation and validation |
| A7 | Few-shot Arabic/English prompts and a strict JSON schema so a 3B local model returns valid structured output. | MAYBE | Good, but A5/A6 cover GenAI |
| A8 | Directed AI coding agents through 32 merged PRs, 247 tests and GitHub Actions CI; documented decisions and performance results. | KEEP | Git, CI/CD, automated testing, documentation |
| A9 | Grew out of an n8n workflow that automated quiz creation for pharmacy students: 1,100+ quizzes, zero cloud spend. | MAYBE | Business impact number |

### School Management System (DRF, PostgreSQL, Next.js, GitHub Actions), Dec 2025 - Present
| # | Bullet | Mark | Why |
|---|---|---|---|
| S1 | Led the AI-agent-built live system as product owner, architect and reviewer: production v1.0 in 3 days, 14 entities, 4 server-enforced roles, 28 merged PRs, 16 decision records. | KEEP (first) | Rapid prototype to production, ownership, documentation |
| S2 | CI/CD in GitHub Actions: lint, type checks and 450 tests on every PR, migrate-then-deploy, a preview environment with its own database per PR. | KEEP | CI/CD, automated testing |
| S3 | Multi-school tenancy in reviewed mini-versions: school-scoped queries, a role per school, 679 isolation tests. | KEEP | Security and scalable architecture |
| S4 | Hybrid auth (session and CSRF, rotating JWT) and PostgreSQL integrity: constraints, transactions, row locks, N+1 guards. | MAYBE | Databases depth |
| S5 | Market research with AI research agents turned into 13 data-model changes. | MAYBE | Discovery, but long |
| S6 | Designed v2 for 50 schools with an AI assistant that answers only from data the caller may see. | MAYBE | Enterprise/regulated angle |

### PAB, Personal Account GenAI Bridge (MCP, Node.js, Chrome Extension), Nov - Dec 2026
| # | Bullet | Mark | Why |
|---|---|---|---|
| P1 | Built an AI agent bridge: Claude, as the orchestrating agent, hands tasks to Gemini, ChatGPT and Grok through MCP tools, integrating systems that have no APIs; 240 tests. | KEEP (one line) | AI agents, integration |
| P2 | Django/DRF dashboard backend with live WebSocket status. | DROP | Space |

## Education and Training
- B.Sc. Computer Science & Information Systems (AI Department), 6th of October University, Graduated 2026. Coursework: Machine Learning, MLOps, Data Structures, Databases (SQL), Operating Systems (Linux), Networks (TCP/IP), Cloud Computing, Computer Security. KEEP
- NVIDIA AI for All: Generative AI (Sep 2025): LangGraph ReAct agents, LangChain, tool calling, OpenAI API. KEEP (one line)
- DEPI, Software Engineer Trainee, React track (Oct 2024 - May 2025), TaskLeed built with AI agents. KEEP (your rule: never drop DEPI)

## Skills (post's wording)
- Languages: Python, TypeScript, JavaScript, SQL, C++ (coursework)
- AI: LLM applications, Generative AI, AI agents (LangGraph, MCP), RAG, embeddings, prompt engineering, LLM evaluation
- Backend and integration: REST APIs, Django REST Framework, distributed systems, Celery, Redis, PostgreSQL, webhooks, WebSockets
- DevOps: Git, CI/CD (GitHub Actions), automated testing (pytest), Docker, Linux, monitoring and logging
- Cloud: depends on your answers below
- In progress: whatever you confirm below

## Keyword coverage (estimate)
Base CV covers about 12 of 34 post keywords. This inventory covers about 26 of 34. The rest depend on your answers below.
