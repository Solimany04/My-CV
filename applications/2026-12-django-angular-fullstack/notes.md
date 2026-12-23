# Notes: Django + Angular CV (2026-12-05)

Built from `base/cv.tex` (main, 2026-12-05) without a job post. Only this CV says Angular; the base CV keeps React/Next.js.

## What changed from the base CV

- Headline: "Python/Django, Angular, TypeScript, LLM Integration". Summary names Angular instead of Next.js.
- AI Platform: heading links to the Angular code; new "Angular code" line with the visible link
  https://github.com/Solimany04/AI-Platform/tree/angular-dashboard/frontend ; Tech Stack swaps Next.js for Angular, TypeScript, RxJS (Redis moved to its bullet only); new Angular bullet.
- Load-test and Tbarak PageSpeed bullets use the corrected wording ("on a 10K-job database", "on the preview build").
- Cut for space and relevance: PAB's MCP/extension bullet, Telegram Bot API, Zod, Fernet, Claude Code, Linux CLI, shadcn/ui; Vitest and Playwright moved into the Angular bullet.

## Angular facts (checked in the repo, branch angular-dashboard, 2026-12-05)

- PRs #34, #35, #36, #38, #39 merged into `angular-dashboard` on 2026-12-05. Not merged into main yet, so the live Vercel site and the repo's main page still show Next.js.
- Angular 22.3, standalone, signals in 11 files, typed reactive forms (NonNullableFormBuilder) in 5 forms, RxJS.
- 9 lazy-loaded pages (plus a lazy shell). CSRF interceptor + `withNoXsrfProtection()`.
- `npm run test:ci`: 99 Vitest tests in 23 files, all passing (run here). Playwright: 22 tests on a fake API + 3 smoke tests on real Django = 25. Lint clean. Initial bundle 293.39 kB raw, 78.23 kB estimated transfer.
- Authorship: all 5 Angular commits (A1 to A5) are by Claude; he merged the 5 PRs. He must be ready to explain the code and the split.

## Keyword coverage

No post, so coverage is against a typical Django + Angular post: Django, DRF, Python, PostgreSQL, REST API, Angular, TypeScript, RxJS, HTML, CSS, Git, Docker, CI, unit tests: 14 / 14 present.

## Gaps (likely asked)

- Angular experience is days old. NgRx, Angular Material and SSR are not used.
- No production deploy of the Angular app yet (main not merged).

## Likely interview questions

- Why replace Next.js with Angular, and what changed in auth (session cookie + CSRF, same-domain /api)?
- Signals vs RxJS: where each is used in the dashboard.
- How the CSRF interceptor works and why the built-in XSRF interceptor is off.
- How polling is cleaned up when a page is left.
- What the Playwright smoke test against real Django proves.
