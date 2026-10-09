# Chatbot Quiz Generator — Faculty of Pharmacy, MUST University

- Dates: May 2026 – Present
- Type: volunteer work for the faculty
- Repo: https://github.com/Solimany04/quiz-generator
- Stack: Python, Django, Django REST, Celery, Redis, PostgreSQL, Docker Compose, Telegram Bot API (webhooks + polling), LM Studio, Gemma-4-e2b (4-bit quantized)

## What it does
- Telegram bot ingests raw quiz/poll text submitted by users, parses it with a local LLM, and posts formatted Telegram quiz polls.

## Architecture
- BYOC ("bring your own compute"): compute nodes (consumer machines running LM Studio) register and check in with the Django backend and pull tasks; Celery queues the work.
- Apps: users (TelegramUser), quizzes (webhook, tasks), compute (UserComputeNode registration/check-in), llm (registered model configs in admin).
- Evolved from a single Python polling script to a full Django project (iterative delivery).
- Focus: minimizing compute cost through model selection and quantization — no cloud GPU spend.

## Metrics
- Current CV: 1.1K+ quizzes and 140K+ tokens processed on consumer hardware.
- Earlier notes: 684+ question polls, 100K+ tokens. Assume the CV figures are the newer ones (unconfirmed).

## Missing info
- Number of students/users served, time saved for staff, whether other people's machines act as compute nodes.
