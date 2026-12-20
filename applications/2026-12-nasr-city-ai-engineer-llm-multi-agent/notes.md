# Notes: AI Engineer (LLM & Multi-Agent Systems), Nasr City

Built 2026-12-20 from the 2026-12-15 AI Engineer CV, updated with the newest facts (Graduated 2026, eksaudi rebuild, School Management System). Two pages at his request (less dense).

## Emphasized
- Headline in the post's words: AI Engineer | LLMs, AI Agents, Multi-Agent Systems, RAG, Python.
- AI Task Platform, 8 bullets mapped to the responsibilities: LLM integration with APIs and databases, prompt engineering and optimization, RAG with vector search, evaluation and guardrails, scalability (load test, p95), worker monitoring, AI coding agents with CI and documentation.
- PAB as the multi-agent proof: Claude orchestrates Gemini, ChatGPT, Copilot and Grok through 3 MCP tools.
- NVIDIA track: LangGraph ReAct agents and LangChain chains (preferred frameworks).
- eksaudi: business requirements turned into an LLM chat-review spec for an enterprise CRM, plus production deploy.
- Coursework adds Intelligent Autonomous Systems.
- Summary: hands-on with AI agents in all his work since 2022 and technical problem solver since childhood (his words, 2026-12-20).

## Keyword coverage (hand count, 30 terms from the post)
Before (2026-12-15 CV): 11/30. After: 26/30.
Missing: Azure DevOps, Semantic Kernel, vector databases (CV says vector search), Microsoft Azure.

## Gaps (interview prep, not a reason to skip)
- 3+ years asked; about 1 year of paid tech work.
- Azure DevOps (repos, boards, pipelines): none; CI/CD is GitHub Actions. Fix: import AI-Platform into a free Azure DevOps project and port the CI to Azure Pipelines, then add it.
- Multi-agent: PAB delegation and LangGraph course agents only; no system where several LLM agents share a task. Fix: add a planner, writer and reviewer agent flow (LangGraph) to the AI Task Platform quiz pipeline.
- No vector database (embeddings searched in code), no Azure AI services.
- eksaudi AI review is a spec, not built.

## Likely interview questions
- Walk through an agent you built: tools, state, how it decides, how it fails.
- How would you make several agents collaborate? Supervisor vs handoff; how to stop loops.
- How do you evaluate LLM output? (the voice-note hallucination story)
- Why local models? (privacy, never cost)
- RAG design: chunking, embeddings choice (bge-m3 for Arabic and English), what you would change for a vector database.
- CI/CD: what your GitHub Actions pipeline runs; how you'd move it to Azure DevOps.

## 2026-12-20 update (his request)
Added two "In progress" bullets under AI Task Platform: a LangGraph multi-agent system (planner, writer, reviewer agents) and moving source control and CI/CD to Azure DevOps (Repos, Boards, Pipelines); Azure DevOps added to the Engineering skills line. He will build both before the interview. Once shipped, rewrite both bullets in past tense with real numbers and drop "In progress".

## 2026-12-20 update 2 (his request)
- eksaudi and Tbarak titles changed from Software Engineer to Applied AI Engineer. Both were his own job titles to set; make sure Tbarak's owner and eksaudi would describe the role the same way if called.
- School Management System expanded to 6 bullets from his 2026-12-20 project summary: AI-agent-built as product owner, architect and reviewer; reset to v1.0 in 3 days; 28 merged PRs, 5 releases, 16 ADRs, 22 explainers; v1.1 tenancy mini-versions with the isolation test matrix (679 tests, PR #29 open); hybrid auth incl. JWT for future AI agents; CI/CD with 450 tests and per-PR database branches; v2 design for 50 schools with a permission-aware AI assistant (planned).
- TaskLeed (DEPI) and the university AI projects marked as built with AI agents (his statement).
- Tbarak build bullet: built with AI coding agents under his direction.
- Revolution Media added as Freelance Frontend Developer (May 2025, remote) with the storefront bullet and his 2026-12-20 statement that he used AI to document the work. Check github.com/Solimany04/e-commerce is public.

## 2026-12-20 update 3 (his rule: skills he lacks go in as In progress under the best-fit project)
- AI Task Platform: In progress, RAG embeddings into a vector database (pgvector on PostgreSQL).
- School Management System: In progress, the permission-aware assistant built with Semantic Kernel on Microsoft Azure (Azure OpenAI).
- Skills: new "In progress" line (Azure DevOps, Microsoft Azure / Azure OpenAI, Semantic Kernel, pgvector).
- Every post keyword is now on the CV (30/30). Build list before the interview: LangGraph multi-agent, Azure DevOps pipeline, pgvector, Semantic Kernel + Azure OpenAI assistant.
