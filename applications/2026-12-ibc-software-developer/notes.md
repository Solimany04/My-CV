# Notes: IBC Software Developer (2026-12-11)

Built from `base/cv.tex` (main, 2026-12-06). His request: match the post and say he is a fast learner, open to learning the tracks he lacks.

## What changed from the base CV
- Headline: "Software Developer | Angular, TypeScript, JavaScript, SQL, Python/Django". No "Open to Remote" (on-site role).
- Summary: builds, tests and deploys web apps with Angular, TypeScript, SQL and Django; English-speaking clients; "Fast learner, open to learning Java SE/EE, Spring and Hibernate" (his request). The Java stack is stated as intent only, never as a skill.
- "Fast learner" is backed by a bullet: learned Angular and rebuilt the AI Platform dashboard in Angular 22 (facts from the django-angular-cv notes; code on branch angular-dashboard).
- eksaudi: Ordira bullet reframed as application and database environment setup. Inbox/AI review planning line cut.
- Tbarak: performance bullet reworded to lead with debugging; contact-form bullet cut.
- AI Platform: Angular stack, Angular bullet, REST API + OpenAPI docs + tests, load test. Celery bullet and chat summaries cut.
- School Management System added (from cyparta-cv branch, 2026-12-08): 14 PostgreSQL models, database constraints.
- PAB cut (least relevant to banking implementation).
- Skills section renamed "Skills" and written in the post's wording (Languages, Frameworks, Databases and Environment, Testing and Debugging).

## Keyword coverage (25 terms from the post)
Before 6/25, after 13/25.
Matched: Software Developer, Angular, JavaScript, SQL, Windows, Computer Science, test, deploy, environment setup, database, debug, documentation, English communication.
Not matched (gaps, not claimed): Java, Java SE, Java EE, Spring, Hibernate (named only as "open to learning"), Oracle, SQL Server, UNIX (only basic Linux CLI), data migration, core banking, parametrization/configuration, troubleshoot (as a word), training business users.

## Gaps (likely asked)
- No Java, Spring or Hibernate experience at all. Did university courses include Java/OOP? Not recorded; ask him before claiming.
- PostgreSQL only; no Oracle or SQL Server.
- No data migration or core banking work; no record of training business users.
- Angular is days old and lives on the angular-dashboard branch, not main.
- "Interested graduates": CV says graduation pending.
- On-site Sun-Thu 8-5 vs current full-time Concentrix job.

## Likely interview questions
- How fast could you become productive in Java/Spring? What is your plan for the first month?
- Java OOP basics, JPA/Hibernate vs Django ORM (map what he knows: Django ORM, migrations, transactions).
- SQL: joins, indexes, transactions, constraints (point to the School system constraints and row locks).
- Angular: signals vs RxJS, the CSRF interceptor, lazy loading.
- How would you run a data migration from one system to another safely?
- Tell us about a client you had to explain technical trade-offs to (Tbarak static-export decision).
