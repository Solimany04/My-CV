# Base CV: any technical role (2026-12-01)

The starting point for every application. Copy `base/cv.tex` into `applications/<YYYY-MM>-<company>-<role>/cv.tex` and tailor there. The master CV (`Abdelrhman Sherif CV.tex`) is unchanged.

## Choices
- Title: Full-Stack Developer with LLM integration as the differentiator, so web, backend, frontend and AI posts all fit.
- Main stack: Python/Django + React/Next.js. TypeScript and Node second.
- A4 paper (European market). One page.
- Lead entry: the quiz bot and its rebuild as the BYOC AI platform (repo Solimany04/AI-Platform).
- Concentrix: one line, kept for current employment and English with native speakers.
- Dropped: Notely (old and weak), freelance e-commerce (low value next to Tbarak), LangChain/RAG/agentic AI, MongoDB, Express, CI/CD and Agile claims with no proof.
- University ML work compressed to one entry.
- Summary says he builds with AI coding agents under review. Git history backs this: Claude authored 28 of 47 commits on AI-Platform and 12 of 30 on PAB. He wrote the specs, reviewed and merged the PRs, and debugged on real hardware.

## Check before sending
- Tbarak performance numbers (61 to 94-97, page weight -65%) were measured on the `perf` preview; the PR was not merged as of 2026-10-24. If it is still unmerged, add "on the preview build" or merge it first.
- Role title "Full-Stack AI Developer (Volunteer)" at MUST Pharmacy: his to confirm (the Oct CV said "Backend Developer").
- Add the portfolio link to the header once the site is live.
- Add a RAG bullet to the AI platform entry once that feature ships.

## Gaps
- No measured users or business results for the AI platform, PAB or Tbarak traffic.
- No professional full-time developer role yet; all tech work is freelance, volunteer or own projects.
- No cloud provider (AWS/GCP/Azure) experience.

## Likely interview questions
- How does the PC worker pair with the server, and what happens when it disconnects?
- Why `select_for_update(skip_locked=True)`, and how do you stop a poll being sent twice?
- How do you get valid JSON from a 3B model? What did you do when the library ignored integer limits?
- The Windows 0xc000001d crash: how did you find the cause?
- What does an MCP server do, and why does PAB need a browser extension?
- How do you work with AI coding agents, and how do you review their code?
- Walk through the tbarak.org font-loading stall.
