# Notes: VerteX Technologies, Senior FullStack (Python) Engineer (2026-12-06)

Built from the Cyparta CV (branch cyparta-cv, newest Python-first version), not base/cv.tex directly: it already carries his 2026-12-06 corrections (eksaudi title Software Engineer, Oct-Dec 2026, corrected load-test wording). Tbarak PageSpeed bullet uses the "on the preview build" wording from the django-angular-cv branch, because the perf PR is still not merged.

## Fit warning
The post asks for a Senior with 5+ years of commercial projects. He has about 10 months of paid software work (Tbarak) plus project and volunteer work. An ATS or recruiter will likely screen on years. Best use: apply anyway or email info@vertextech-eg.com asking about junior or mid Python roles at VerteX/NIX, using this CV.

## What changed vs the Cyparta CV
- Headline: "Full-Stack (Python) Engineer | Django, React/Next.js, TypeScript, PostgreSQL, LLM Integration, MCP | Cairo, Egypt". "Senior" left out on purpose.
- Summary (2 lines): Django + React apps with LLM features, Claude Code used daily under his specs and review; trade-offs with English-speaking clients (the post's "discuss trade-offs with clients").
- AI Task Platform, 6 bullets:
  - API bullet now names hashed API keys and encrypted secrets (post: secrets handling).
  - Consistency bullet: PostgreSQL row locks (FOR UPDATE SKIP LOCKED) + Celery/Redis retries and reapers (post: locking, data consistency, messaging).
  - New: structured output from a local 3B LLM with a strict JSON schema and few-shot prompts (post: structured output).
  - New: AI coding agents (Claude Code) daily, he wrote specs, reviewed and merged 32 PRs, debugged on real hardware, owned results (post: daily AI coding agents with ownership).
  - Dropped the chat-summary/semantic-search bullet; semantic search moved to Additional Skills.
- PAB: MCP server bullet moved first and reworded around tools Claude calls (post: tool calling, MCP); Node.js added to the stack line; reconnect bullet dropped for space.
- eksaudi: dropped the mobile inbox / AI chat-review planning bullet (planning, not built).
- Additional Skills: added "Large Language Models (LLMs)" spelled out, semantic search, Playwright; dropped Fernet, TensorFlow, Pandas, PyTorch, Bootstrap.

## Keyword coverage (38 terms from the post)
- Before (Cyparta CV): 14 / 38.
- After: 19 / 38. Added: locking, tool calling, structured output, secrets handling, data consistency (all real).
- Present: Python, Django, React, TypeScript, PostgreSQL, locking, AI coding agents, Claude Code, LLM integration, tool calling, structured output, MCP, secrets handling, data consistency, Docker, CI/CD, Node.js, English communication, client trade-offs.
- Missing (gaps, kept off the CV): FastAPI, Flask, Vue, query optimization, indexing, isolation levels, RAG, agentic workflows, agent permissions/sandboxing, prompt injection, microservices, RabbitMQ/Kafka/SQS, observability, AWS (all services), Kubernetes, IaC (CDK/Terraform/CloudFormation), agent frameworks, Bedrock, LLM evals, mentoring.

## Gaps to be honest about
- 5+ years commercial and senior duties (estimation, mentoring, code review of others' work) are not there.
- No AWS, Kubernetes or IaC at all; deployments so far are Docker on a laptop/PC, Northflank, Neon, Cloudflare, Vercel.
- No hosted LLM APIs (OpenAI, Anthropic, Gemini API); LLM work is local llama.cpp, plus MCP tools.
- No RAG yet (bge-m3 semantic search exists, but no retrieval-augmented generation shipped).
- Database work shows row locking and concurrency, not index tuning or isolation-level choices. On the load test he chose 4 processes over an index after measuring.
- Claude authored 28 of 47 AI-Platform commits and 12 of 30 PAB commits under his specs and review; be ready to explain the split.

## Likely interview questions
- How do you work with Claude Code day to day? How do you review agent PRs, keep a repo agent-ready, and stop an agent leaking secrets?
- What is prompt injection, and how would you protect an agent that has tool access?
- Explain SELECT ... FOR UPDATE SKIP LOCKED. What isolation level does PostgreSQL use by default, and when would you change it?
- When would you add an index, and how do you find a slow query (EXPLAIN ANALYZE)?
- Walk through the MCP server: how a tool call flows from Claude to the browser extension and back.
- How did you get valid JSON from a 3B model? What would change with a hosted model's structured-output API?
- Design RAG for a client's documents: chunking, embeddings, retrieval, evaluation, cost.
- Celery + Redis vs RabbitMQ or SQS: trade-offs, delivery guarantees, idempotency.
- How would you deploy the AI Task Platform on AWS (ECS or Lambda, RDS, S3, IAM)?
