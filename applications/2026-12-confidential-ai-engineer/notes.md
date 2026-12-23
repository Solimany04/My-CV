# Notes: confidential employer (Cairo), AI Engineer

Built 2026-12-15 from `base/cv.tex` on branch `ai-engineer-cv`. Persona: Applied AI Engineer, CV 3 in the Persona strategy tab (unlocked now that the RAG task is in the AI Platform repo).

## What was emphasized

- Headline: AI Engineer | Python, LLM Integration, Tool Calling, RAG, Django REST APIs | Cairo, Egypt. Job title in the post's wording; no "Open to Remote" (Cairo role).
- Summary (2 lines): Large Language Model (LLM) workflows in Python and Django, tool calling and local RAG, secure APIs; reviews every AI-agent change; English teams.
- Projects above Experience (the proof lives there). His feedback (2026-12-15): focus on this AI post, not on backend. AI Task Platform is told as an AI engineering story, 6 bullets:
  - orchestration: Django orchestrates LLM jobs onto a user's PC running a local model (job dispatch, not agent orchestration);
  - structured output: prompts, English and Arabic few-shot examples and a strict JSON schema so a 3B model returns valid quizzes; a bad question is skipped, not fatal;
  - RAG, evaluation and guardrails: bge-m3 search on the PC, an invented voice-note quote caught by checking output against the chat, prompt guardrails added (PR 33);
  - state, error handling, failure recovery: Celery retries, stuck-job reapers, worker heartbeats with reconnect backoff, row locks (zero duplicate claims in 2,000 jobs);
  - access control and privacy: hashed API keys, Fernet-encrypted secrets, per-key rate limits, owner-scoped jobs, "no AI provider ever sees the data";
  - human approval: he directed AI coding agents through 32 merged PRs and held each for his code review, tests and approval.
- Backend detail cut from the AI Platform: versioned API and OpenAPI docs, the 4-process read speedup, 52.9 to 120 req/s.
- PAB: 1 bullet, the MCP tool bridge (tool calling).
- School Management System cut entirely: it is a Django CRUD system with no AI work, so it only proved access control, which the AI Platform bullet now carries. CSRF and JWT rotation stay in Skills (proven there).
- University AI Projects added as one line (Persona strategy rule: one line on the AI CV): DistilBERT NER with a Gradio demo, MobileNetV2 at 74% test accuracy, Prophet forecasting on 1.09M records.
- Experience: eksaudi has two bullets: the Ordira CRM deploy (cloud platforms, Docker) and, added after his question on 2026-12-15, the AI quality review of customer chats, worded "Specified ... (spec, not built)" because it exists only as a PRD (Quality Review PRD, R-82 to R-96): daily AI review for tone, wrong info and missed sales with quotes, owner confirms or dismisses disputes, decided disputes feed later reviews. It covers "evaluate agent performance" and "monitor" honestly as design work. Tbarak as the technical voice between owner, designer and DevOps (collaboration with technical and business teams); Concentrix unchanged.
- Cut for the one page to fit the eksaudi bullet: "247 tests and CI on every PR" (AI Platform), the Gradio demo and Prophet detail (University line), and the DEPI skills list (DEPI is now one line).
- Education: Coursework line with MLOps, SQL, TCP/IP, Linux (his rule, 2026-12-15).
- Training section (his request, 2026-12-15): NVIDIA AI for All: LangChain (LCEL, chains), LangGraph ReAct agents, Pydantic output schemas, LLM APIs through the OpenAI library, prompt engineering. Listed once, here only; the Skills section does not repeat them.
- Skills grouped like the post, AI first: AI and MLOps, Backend and Data, Security, Cloud Platforms and Tools.
- Layout: one A4 page. Text height raised by 0.2 in over the base so Skills fits; margins otherwise as in the base.

## Keyword coverage

Keywords (26): AI Engineer, Python, Large Language Models, LLM APIs, AI agents, agent orchestration, tool calling, workflow, API integrations, enterprise, state management, error handling, retries, failure recovery, access control, data privacy, secure, human approval, evaluate performance, reliability, cloud platforms, MLOps, RAG, banking / financial services, monitor, troubleshoot.

- Before (base CV): 9/26
- After: 23/26 on the first count; with the eksaudi review bullet, "evaluate", "review" and "flags" language is added, but "monitor" and "troubleshoot" are still not literal words on the CV (missing: banking / financial services, monitor, troubleshoot)
- Some matches are partial: "AI agents" is matched by AI coding agents he directed and the course's ReAct agents; "orchestration" by job dispatch; "state management" by job state; "evaluate performance" by manual checks and a load test.

## Keyword round 2 (2026-12-15, his gap table)

Added with real evidence: "AI agents" built with LangGraph (ReAct) and LangChain (Training, course work); "workflow" and "job execution" (AI Platform job workflow); "task completion" (a bad question is skipped so the job still completes); "performance" (2,000-job Locust load test); "secure system design" (AI Platform bullet and Skills); "analyzed and evaluated output" and "problem-solving" (RAG bullet, Concentrix); "integrated ... as an MCP tool" (PAB).
Not claimed, no evidence: enterprise integrations (a CRM deploy and webhooks are not enterprise integrations), banking and financial services, and agent orchestration frameworks in his own code. "Agent execution management" is covered only as job execution management.

## Keyword round 3 (2026-12-15, his extra info)

New from him: evaluation in the AI Platform used logs, test sets and manual review (now in the RAG bullet); he connected a local Gemma model to Claude Code and Cursor for coding and code completion (now in the last AI Platform bullet). He skipped the enterprise-integration question, so none is claimed. "AI agent I built": he named the Telegram bot and the Gemma-with-Claude-Code/Cursor setup; neither is an agent with tools he built, so the CV says "connected", not "built an agent". "Finance": he said the School Management System, but the KB says it has no fees module yet (planned for v1.4), so no finance claim is made.

## Problem solving (his request, 2026-12-15)

He says problem solving is critical and he has been a technical problem solver since childhood. The CV now says it in three places: the Summary opens with "Technical problem solver and AI engineer", a new Skills row "Strengths: technical problem solving, debugging, analytical thinking, communication, collaboration", and the Concentrix bullet ("solving customer problems"). The childhood detail is not on the CV (no dated evidence); it is a good answer for the interview.

## Gaps (not on the CV)

- No independent AI agent project. The LangGraph ReAct agents are NVIDIA course exercises, so they are on the CV as training, not as a project. He said he built course projects (a semantic analysis one) but gave no name, so none is listed.
- No agent orchestration framework in his own code, and no formal agent evaluation (task-completion rate, eval sets, monitoring or tracing). His evaluation was manual checking plus the Locust load test. The eksaudi AI quality review is a specification only (no model chosen yet, per the PRD's open questions); say so in the interview.
- No runtime human-approval step in any code he wrote. The CV claims a human review gate on AI-written pull requests, which is what he does.
- No hosted LLM API in his own projects. Gemma e4b for quiz generation runs locally; OpenAI API use is course-level only.
- No banking or financial-services experience; no enterprise system integrations (the closest is the partner CRM deploy and the Telegram Bot API).
- MLOps is from coursework (his statement), not from serving or monitoring a model.
- The university projects are course work with no agent or LLM-API component; the AI Platform and PAB carry the LLM evidence.
- Level: about 10 months of paid software work; graduation pending. Local models only, so cloud GPU or managed LLM platforms are not covered.

## Corrections found while building

- The base CV says the load test used "10K jobs". docs/performance.md in the AI-Platform repo shows the end-to-end run was 2,000 jobs (517.4 jobs/min, 0 duplicate claims), so this CV says 2,000. The base CV and the other tailored CVs still say 10K; worth fixing at the source.
- The RAG module (worker/aiplatform_worker/search.py: bge-m3, chunking, cosine search, vectors held in memory only) is in the repo's main branch, so the "no RAG until proven" rule is met.

## Likely interview questions

- Tell me about the AI quality review you specified for the CRM. How would you evaluate its own judgments? (Rules for timing faults, AI for tone, wrong info and missed sales; owner disputes become examples for later reviews; model and score weights still open. It is a spec, not shipped.)
- Walk me through an AI agent from request to result: what are the tools, the state, the loop, the stop condition? (Answer from the LangGraph course exercises and the PAB MCP bridge, and say plainly which is which.)
- How does tool calling work in PAB's MCP server? What does the model send, and what runs?
- How would you add a human approval step before an agent sends an email or moves money? (He has the review-gate habit, not the code; talk through a pause-and-confirm state in the job table.)
- How do you measure whether an agent finished its task correctly? What would you log and monitor?
- What happens when a tool call fails halfway? Where do retries stop, and how do you avoid a duplicate action? (row locks, idempotency keys, reaper that requeues once)
- How does your RAG search work? Why bge-m3, how big are the chunks, what happens if the top chunks are wrong? (0.78 for the same meaning in English and Arabic vs 0.56 for different meanings)
- How do you keep private data away from the model provider? What still reaches your server? (job inputs sit in Neon PostgreSQL; the local summary page keeps nothing)
- How are API keys stored and checked? How are jobs scoped to their owner?
- How did you get a 3B local model to return valid JSON in English and Arabic? What did the schema and the few-shot examples fix?
- How much of the code did the AI coding agents write, and how did you review it? (He wrote the specs, reviewed and tested each PR; Claude wrote most of the code. Be open about it.)
- Why do you want a banking or enterprise environment, and how would you learn its controls?
