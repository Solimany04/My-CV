# Notes: Velents.ai AI Solution Engineer (Forward Deployed), 2026-12-20

Built from the 2026-12-20 Nasr City AI Engineer CV (AI projects) and the 2026-12-19 general FDE CV (client-facing bullets). One page, A4.

## What was emphasized
- Headline in the post's title: AI Solution Engineer (Forward Deployed) | Python, LLMs, RAG, AI Agents | Cairo, Egypt | Open to Travel and KSA (post asks for travel and extended on-site work; HQ is Riyadh; he is open to relocating to Saudi Arabia).
- Summary: root-cause, technical problem solver since childhood; works directly with non-technical owners; ships LLM solutions in Python (RAG, tool-calling agents); native Arabic, fluent English.
- Experience above Projects, renamed "Customer-Facing Experience" because the post screens for customer-facing work.
- eksaudi (title AI Solution Engineer (Forward Deployed), matching the post, his request 2026-12-20): 100+ orders in 15 days with a team of 7; AI quality review of Egyptian Arabic sales chats as a PRD (maps to the Observer agent, Arabic dialects, human-in-the-loop); CRM deployed in a day with Docker plus the demo tenant (POC and demo proof).
- Tbarak (same title): discovery with the owner and requirements, built with AI coding agents with a designer and DevOps engineer; static-export decision; PageSpeed 61 to 94-97; in-person training and about 30 inbound B2B inquiries (handover and measurable outcome).
- Concentrix: two bullets, shown as "Customer Service Agent (Contact Center)" because Velents Agent is a contact center product. Voice and email cases in an enterprise CRM; explored the CRM's architecture from the agent's seat.
- AI Task Platform: open-weight models on users' own PCs (sovereign / on-prem angle, privacy wording kept), REST and event-driven APIs, Arabic and English few-shot prompts, RAG with bge-m3, LLM evaluation and guardrails, load test.
- PAB: "connected systems never built to talk to each other" (enterprise integration line from the post), tool-using agent over MCP.
- School Management System: one line as ERP-style proof.
- Cut for space: Revolution Media, University AI Projects, PAB second bullet, School system v2 design, eksaudi site rebuild, LangGraph and Azure DevOps "In progress" bullets.

## Keyword coverage
14/40 in the base CV, 33/40 in this CV. Not on the CV (he has neither studied nor used them): Kubernetes, vector stores (vector search was cut for space), vLLM, OCR, Genesys/Avaya, PDPL/NCA/data residency, "on-site" wording.

## Gaps (interview prep only)
- About 1 year of paid tech work vs 4+ years
- No Kubernetes, OpenShift, VMware, air-gapped or GPU serving (vLLM); local serving is llama.cpp on consumer PCs
- No Genesys, Avaya, SIP, IVR, ASR or TTS build work; contact center knowledge is from the agent's seat at Concentrix
- No OCR or document AI; no SAP, Oracle Fusion, Salesforce or FileNet integration
- AI quality review is a PRD, not built; no formal Arabic dialect evaluation set
- No Saudi government, Etimad or RFP writing
- No vector database; RAG used bge-m3 embeddings with similarity search
- Hybrid Cairo plus travel vs the Concentrix job

## Likely interview questions
- Walk us through a deployment from scoping to go-live. (Tbarak: interview, requirements, static export decision, training, 30 inquiries)
- How would you build the Observer agent's QA for Egyptian Arabic chats? (eksaudi PRD: rule checks for timing, LLM for content, quoted evidence, agents dispute)
- Where do LLMs fail and how did you design around it? (hallucinated quote, guardrails, skip not fatal, JSON schema on a 3B model)
- How would you deploy an LLM on-prem with no data leaving the customer? (AI Task Platform local workers; be honest about vLLM and Kubernetes)
- What did the contact center job teach you about what agents need? (Concentrix CRM, conflicting demands)
- How do you know the 100+ orders came from the ads?

## Update 2026-12-20 (his requests)
- Past titles for eksaudi and Tbarak match the post: AI Solution Engineer (Forward Deployed). Standing rule for every tailoring.
- The 7 missing keywords added as "In progress" on the best-fit projects (his request; switch to past tense once shipped, before the interview):
  - AI Task Platform: vLLM serving, a vector store for RAG, OCR for scanned lecture PDFs; a contact center channel so Genesys Cloud and Avaya chats can trigger AI jobs.
  - School Management System: Kubernetes deployment for v2, data residency aligned with Saudi PDPL and NCA.
  - Headline: "Open to Travel, On-site and KSA". Skills: vector stores and Kubernetes marked (in progress).
- School Management System expanded to 7 bullets, led by the deep market research with AI research agents (13 data-model changes), then v1.0 in 3 days, 28 PRs, 16 ADRs, 22 explainers, tenancy mini-versions (679 tests), hybrid auth and CI/CD (450 tests), v2 design, in-progress line.
- Restored: PAB retry bullet, eksaudi CRM details and agent inbox, Tbarak "technical voice" wording, University AI Projects, RAG vector search.
- Now two pages (one page could not hold the expanded School Management System).
- Keywords: 40/40.
- Hardest in-progress items to defend: Genesys Cloud/Avaya (enterprise platforms; needs a developer sandbox or a recorded integration) and PDPL/NCA (read the regulations first).
- Still to add: v2 work he built while designing (repo is empty; facts not yet on file).

## Update 2026-12-20, later (his requests)
- Bullet spacing set to Jake's Resume default (`\vspace{-2pt}` after each item, standard itemize); the base CV's `\vspace{1pt}` removed. Standing rule for every CV.
- Back to one full page: he asked whether a page and a bit would be accepted; one full page reads better than 1 and 1/8. Cut: University AI Projects, PAB retry bullet, Copilot from PAB, School system v2 design detail; merged School system PR/ADR bullets; in-progress items combined into one line per project.
- Keywords still 40/40.
