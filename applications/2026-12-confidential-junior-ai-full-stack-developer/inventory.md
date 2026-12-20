# Content inventory: Junior AI & Full Stack Developer, Amman

Sources: base CV, all-projects CV, Velents and junior web AI CVs (for wording only), KB tabs (Tailoring checklist, CV lessons, Quiz bot, NVIDIA), memory of facts you stated. Nothing new invented. Mark each line keep / cut / change, then I build the LaTeX.

## How the post maps to you

| Post asks for | Your evidence | Status |
|---|---|---|
| Python, JavaScript, HTML, CSS | Django projects; React, Next.js, TypeScript sites | Have |
| Frontend and backend | Django/DRF + Next.js on every project | Have |
| AI agents | PAB (Claude as tool-using agent over MCP), LangGraph ReAct agents (NVIDIA), Claude Code, Cursor, Antigravity | Have |
| LLMs, OpenAI APIs | Local LLMs, Claude, Gemini, GPT; OpenAI API in NVIDIA track | Have (see question 3) |
| n8n, Make | n8n quiz workflow with Telegram bot; Make and Zapier (your 2026-12-17 statement) | Have (see questions 1-2) |
| Databases, Git, APIs | PostgreSQL, Redis, versioned REST API, GitHub Actions | Have |
| Servers, deployment | Docker, Northflank, Neon, Cloudflare, Vercel, Linux | Have |
| Internal tools, dashboards, chatbots | School Management System, PAB dashboard, Telegram chatbot | Have |
| Automate business processes | Quiz automation (1,100+ quizzes), Tbarak CMS, eksaudi AI chat review | Have |
| Research emerging AI | Local models in Claude Code and Cursor, AI research agents | Have |
| CS degree, 0-2 years | B.Sc. CS & IS (AI Dept), Graduated 2026 | Have |

No real gaps. The only "In progress" item is the LangGraph multi-agent pipeline, which is already under way.

Note: CV lessons says never list n8n, Make or Zapier without proof. Your 2026-12-17 statement that you built with all three is newer, so they go in.

## Frame

- **Headline:** Junior AI & Full Stack Developer | Python, JavaScript, LLMs, AI Agents, n8n | Cairo, Egypt | Open to Relocate to Amman
- **Summary (2 lines):** Technical problem solver since childhood who builds AI agents, chatbots, dashboards and automated workflows with Python/Django, JavaScript/React and Large Language Model (LLM) APIs, using AI agents in all my work since 2022. Fluent English; ready to relocate to Amman.
- **Order:** Experience, AI and Full Stack Projects, Education and Training, Skills. One page.
- **Titles:** eksaudi and Tbarak take "Junior AI & Full Stack Developer" (your exact-title rule); Concentrix stays Customer Service Agent.

## Experience

### eksaudi | Junior AI & Full Stack Developer | Oct 2026 - Dec 2026
1. **KEEP (first):** Designed an AI quality review for the shop's Egyptian Arabic sales chats: rule checks for reply time, an LLM flagging tone, wrong info and missed sales with quoted evidence, and human review of each flag. *AI integrated with a business system.*
2. **KEEP:** Rebuilt eksaudi.com for a 27-year-old Cairo shop as a Next.js 16 and TypeScript site with Tailwind CSS, at zero hosting cost on Cloudflare. *Websites.*
3. **KEEP:** Deployed a partner's multi-tenant CRM (React, NestJS, PostgreSQL) live in one day with Docker on Northflank and Neon, after 2 merged PRs fixed its build blockers. *Servers and deployment.*
4. **MAYBE:** Took the shop online with its owner; led a team of 7 to 100+ orders in 15 days. *Real impact, but reads as marketing.*
5. **DROP:** Mobile inbox design for the CRM. *Folded into bullet 1.*

### Tbarak Textiles | Junior AI & Full Stack Developer | Jan 2026 - Oct 2026
1. **KEEP (first):** Interviewed the non-technical owner, wrote the requirements and shipped tbarak.org with AI coding agents, a designer and a DevOps engineer: Next.js with a CMS his team edits without a developer, at $0 hosting. *AI agents, internal tool, website.*
2. **KEEP:** Built a bot-resistant contact form API: a Next.js route handler chaining a honeypot, Zod and phone validation, Upstash rate limiting and Cloudflare Turnstile before Resend emails. *APIs, backend.*
3. **KEEP:** Raised mobile PageSpeed from 61 to 94-97 and cut page weight 65%, tracing a 1-2 s first-paint stall to font loading with Chrome traces; re-architected as a static export when the owner ruled out server fees. *Problem solving; merges the decision bullet you liked.*
4. **MAYBE:** Trained his team in person; with no ads or social media, the site brought about 30 inbound B2B inquiries.

### Concentrix | Customer Service Agent | Jul 2026 - Present
1. **KEEP:** Resolve English voice and email cases in a top global tech company's enterprise CRM, balancing client policy, team lead, quality and HR demands under pressure, as one of the floor's top performers.
2. **KEEP:** Explored the CRM's architecture from the agent's seat: the support workflows that AI agents and chatbots automate. *Ties the job to chatbots.*

### Revolution Media | Freelance Frontend Developer | May 2025
1. **MAYBE:** Built the frontend of an e-commerce store (React, Vite, Tailwind CSS): product and category pages, cart, login and an EmailJS contact form. *Shows HTML/CSS/JavaScript, but costs a full entry on one page.*

## AI and Full Stack Projects

### AI Task Platform | Python, Django, DRF, Channels, PostgreSQL, Celery, Redis, Docker, Next.js, llama.cpp | May 2026 - Present
1. **KEEP (first):** Built an AI platform for MUST University's Faculty of Pharmacy (volunteer): a Django orchestrator sends AI jobs over WebSocket to LLMs on users' own PCs, so no AI provider ever sees the data.
2. **KEEP:** Automated quiz creation for pharmacy students with a Telegram chatbot and an n8n workflow: 1,100+ quizzes generated, zero cloud spend. *Chatbot + n8n + business automation. Wording depends on question 2.*
3. **KEEP:** Integrated systems through a versioned REST API (hashed keys, rate limits, OpenAPI docs), Telegram webhooks and Celery/Redis queues with retries and backoff.
4. **KEEP:** Tuned Arabic/English few-shot prompts for a 3B model, added RAG with bge-m3 semantic search, and caught a hallucinated summary and added guardrails.
5. **KEEP:** Load-tested with Locust and 40 simulated workers: 517 jobs/min, zero duplicate claims; 4 server processes lifted reads from 52.9 to 120 req/s.
6. **MAYBE:** 247 tests, CI on every PR.
7. **KEEP:** In progress: a LangGraph multi-agent pipeline where planner, writer and reviewer agents work together and the reviewer checks each answer against the source. *AI agents.*

### School Management System | DRF, PostgreSQL, Next.js 16, React 19, GitHub Actions | Dec 2025 - Present
1. **KEEP (first):** Shipped a live school dashboard with role-based views for admins, teachers, students and parents in Next.js 16 and React 19, over a Django REST API with server-side permissions. *Dashboards, internal tools.*
2. **KEEP:** Led the AI-agent-built system as product owner, architect and reviewer: production v1.0 in 3 days, 14 entities, 4 server-enforced roles, 28 merged PRs.
3. **KEEP:** Designed v2 with an AI assistant that answers only from data the caller is allowed to see. *Chatbot on business data.*
4. **MAYBE:** Hybrid auth (sessions, rotating JWT); CI/CD with 450 tests and a preview database per PR.
5. **MAYBE:** Ran market research with AI research agents and turned it into 13 data-model changes. *Fits "research emerging AI", weaker than the rest.*
6. **DROP:** Multi-school tenancy, Kubernetes, Saudi PDPL. *Too deep or region-specific.*

### PAB, Personal Account GenAI Bridge | MCP, Django, Node.js, Chrome Extension | Nov - Dec 2026
1. **KEEP (first):** Built an AI agent bridge for sites with no API: Claude as a tool-using agent drives the user's signed-in Gemini, ChatGPT and Grok through an MCP server and a Manifest V3 extension; 240 tests.
2. **MAYBE:** Django and PostgreSQL dashboard with job history, gallery and prompt library, with device status pushed live over WebSockets.

### Dropped projects
- Notely, the ESP32 robot, and the university ML projects (image classification, energy forecasting, NER). *No room on one page; nothing in them the post asks for that the entries above don't already cover.*

## Education and Training
1. **KEEP:** B.Sc. Computer Science & Information Systems (AI Department), 6th of October University, Graduated 2026.
2. **KEEP:** Coursework: Machine Learning, MLOps, Databases (SQL), Operating Systems (Linux), Computer Networks (TCP/IP), Cloud Computing, Computer Security.
3. **KEEP:** NVIDIA AI for All: Generative AI (Sep 2025): LangGraph ReAct agents, LangChain, tool calling, OpenAI API.
4. **KEEP:** Digital Egypt Pioneers Initiative (DEPI), React track, Oct 2024 - May 2025; TaskLeed built with AI agents.

## Skills
- **AI and Automation:** LLMs, AI agents (LangGraph, MCP, tool calling), OpenAI API, Claude, Gemini, prompt engineering, RAG, embeddings, n8n, Make, Zapier, webhooks
- **Full Stack:** Python, Django, DRF, JavaScript, TypeScript, React, Next.js, HTML, CSS, Tailwind CSS, REST APIs, WebSockets
- **Databases and Deployment:** PostgreSQL, SQL, Redis, Celery, Docker, Linux, Git, GitHub Actions, Cloudflare, Vercel
- **AI Developer Tools:** Claude Code with custom Agent Skills, Cursor, Google Antigravity, local LLMs (llama.cpp)
- **In progress:** LangGraph multi-agent pipelines
