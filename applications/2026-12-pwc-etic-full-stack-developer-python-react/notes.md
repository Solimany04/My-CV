# Notes: PwC ETIC, Full Stack Developer (Python+React) - Associate (743577WD)

Built 2026-12-19 from the PwC ETIC Python Developer CV (branch `pwc-etic-python-developer-cv`, 2026-12-18), rebalanced from backend-only to Python + React.

## What was emphasized

- Headline in the post's title: "Full Stack Developer (Python + React) | Django, Django REST Framework, React, Next.js, TypeScript | Cairo, Egypt". No Open to Remote (onsite ETIC Cairo).
- Summary (2 lines): features end to end, Django REST APIs on PostgreSQL, React and Next.js front ends, LLM integration, CI/CD; English-speaking clients and teams.
- Projects above Experience. School Management System first, because it is the one project that is Python + React end to end: React 19 / Next.js 16 / TypeScript over a DRF API with 14 PostgreSQL entities; lifecycle ownership (16 decision records, AI agents directed, 24 PRs reviewed); security for 4 roles with N+1 guards; CI/CD with 391 tests.
- AI Task Platform cut from 5 to 4 bullets: Django + Next.js over WebSocket, DRF API + Celery/Redis + row locks in one bullet, load test (2,000 jobs at 517 jobs/min), local RAG.
- PAB dropped to make room for React proof.
- eksaudi: added back the eksaudi.com rebuild (Next.js 16, React, TypeScript, Tailwind v4, shadcn/ui) as React evidence, plus the Ordira deploy.
- Tbarak: build bullet (Next.js, React, TypeScript, Keystatic) restored, performance pass reworded with "debugging" (an optional-skill keyword), static-export decision kept for the client-facing side.
- Concentrix unchanged, client not named.
- Education: "Graduated 2026" and Coursework line as on the 2026-12-18 PwC CV. DEPI moved above NVIDIA (React track).
- Skills grouped Frontend, Backend, Databases, Engineering, Client and AI, using the post's optional-skill wording where he has it: application lifecycle, API management, code review, coding standards, debugging, CI/CD, business requirements analysis, client communication.

## Keyword coverage (pdftotext, 30 terms: title stack + summary + first 25 optional skills)

- Base CV: 9/30
- This CV: 19/30
- Not on the CV (no study or use on record): Acceptance Test Driven Development (ATDD), Agile, C#.NET, C++, Appian, Business Process Management. Soft skills (active listening, accepting feedback) left for the interview and cover answers, not the CV.

## Gaps

- The post lists no written requirements; must-haves are inferred from the title (Python + React).
- Paid tech work is about 11 months (Tbarak Jan-Oct 2026, eksaudi Oct-Dec 2026), mostly frontend; backend proof is from volunteer and own projects.
- School Management System front end began as a fork of a Next.js dashboard tutorial; he rebuilt it on a Django back end. Be ready to say which UI parts were his.
- No ATDD/BDD, no Agile/Scrum proof, no C#/.NET or C++, no Appian or BPM tools.
- He applied to PwC ETIC Python Developer (734201WD) on 2026-12-18; the same recruiters may see both. Both CVs are consistent.
- Onsite at ETIC Cairo vs the Concentrix schedule.

## Likely interview questions

1. Walk me through a feature you built end to end, from the React component to the database. (School Management System.)
2. How do your React pages get and cache data from the Django API? How do you handle auth on the client (session cookie, CSRF)?
3. Server components vs client components in Next.js App Router: where did you use each?
4. How do you prevent two workers from claiming the same job? (FOR UPDATE SKIP LOCKED, idempotency keys.)
5. How do you find and fix N+1 queries in Django?
6. What did you change to take Tbarak's mobile PageSpeed from 61 to 94-97?
7. How much of the code did AI agents write, and how did you review it?
8. Tell us about a time a client's constraint changed your technical plan. (Tbarak static export.)
9. Tell us about feedback you received and acted on. (PwC behavioural: "seek, reflect, act on, and give feedback".)
