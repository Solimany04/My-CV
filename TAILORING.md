# Tailoring a CV: the whole procedure

This file replaces Mode 3 of the Operating manual, the Tailoring checklist and CV lessons tabs. Do not read those, older tailored CVs, or the knowledge base tabs. Everything needed is here and in `base/bank.toml`.

Budget: about 12 tool calls. If a step needs more, say why on the checklist.

## Steps

1. **Read** `base/bank.toml` and the post. Nothing else. Put these steps on the checklist, in these words, so he can see each one.
2. **Think first, in writing.** Start `notes.md` with a brief of at most 12 lines:
   - What this person will really do all week, in one sentence.
   - The 5 things the reader screens for, in order. For each: his strongest proof (bank key), or "gap".
   - The lead: which single entry should they remember, and why.
   - What on his CV is noise for this reader.
3. **Write `plan.toml`** from that brief (format below). Pick bullets by key, best first, and mark the weakest job bullets optional with `?`. Rewrite a bullet with `text` when the post's own words fit the same fact better. Save the post's key content as `job.md`.
4. **Build:** `python3 tools/cv.py build applications/<folder>`. It installs LaTeX, drops optional bullets until one page fits, and reports keywords, overflow and awkward lines. Fix what it reports in one pass. Do not hand-edit `cv.tex`.
5. **Look at the page once** (`pdftoppm -r 80 -png`), then judge it as the hiring manager with the checks below. Rewrite what fails and rebuild.
6. **Deliver:** `python3 tools/cv.py log applications/<folder>`, commit, push, open the PR and merge it (his standing instruction, 2026-12-21: he never merges a CV himself). Do not watch the PR. Do not write to the knowledge base doc.
7. **Reply** with the PDF and at most 8 short lines: the lead you chose and why, what you left out and why, real gaps to prepare for, and only questions whose answer would change this CV (at most 2). Never stop to ask before delivering.

## Quality checks (step 5)

- Reading only the summary and the first bullet of each entry, would this reader want to call him?
- The strongest proof for this job is in the top half. For AI, backend and forward deployed roles that is usually the AI Task Platform, so put Projects before Experience.
- Each bullet says what he did, how, and what changed. No bullet squeezed until it reads like a telegram; drop one instead.
- Every line would make sense to someone who has never seen his projects.
- The summary is 2 nearly full lines, specific to this job, and could not sit on anyone else's CV. Nothing tacked on at the end.
- Rules serve one goal: getting him hired. Read every title, label and line as the recruiter: does it make him look smaller than his work? If following a rule or the post word for word does that, change the line.
- No fact twice. No keyword that he could not talk about for two minutes.

## Structure of each entry (his rule, 2026-12-23: follow the popular standard)

- **Every bullet follows Action + Problem + Result inside the one bullet:** a strong verb, what was needed or built and how, then what changed. Lead with the result when it has a strong number (Google's X-Y-Z: accomplished X, measured by Y, by doing Z).
- Never invent a result. No number means say what now works. If he never gave a result, ask him for it in the final reply.
- **Every main project (platform, pab, school) has 3 bullets,** most relevant to the post first. Never mark one optional: if the page overflows, drop a job bullet or a whole project.
- eksaudi and Tbarak have the same number of bullets, 3 when they fit and 2 when they do not. Concentrix, Revolution Media, the robot and the university AI projects keep 1.
- An "In progress:" bullet comes after the 3 and does not count.

## His rules

- One full page, A4. Two full pages only if he asks.
- Tailor hard to the post and use its exact words. Unmet requirements never stop or weaken a CV; gaps go in `notes.md` only.
- eksaudi and Tbarak take the post's job title (`job_title` does this), without its level word: never print Junior, Entry-level, Intern, Trainee, Graduate or Senior in the headline, on those jobs or in the folder name (it becomes the PDF name) (his rule, 2026-12-23). Concentrix stays Customer Service Agent.
- Keep every tech entry, including Revolution Media and DEPI. Shrink Concentrix before dropping one. Concentrix always has at least one full two-line bullet.
- University coursework counts as skills he has (list in the bank).
- Skills the post wants and he lacks: an "In Progress" item in Skills, plus an "In progress:" bullet under the project it fits best when there is room (his rule, 2026-12-20). List the 3 that matter most, and name them in the reply so he can prepare.
- Forward deployed roles: name the customers he has served that match the job's (bank, Concentrix note), in the Concentrix bullet.
- Local LLMs are sold on privacy, never cost. Show mindset through decisions, not adjectives.
- Never invent employers, dates, numbers or tech. Automation tools: n8n, Make and Zapier are allowed (he has used them). MongoDB, Express, Cypress and Agile are not.
- Skills go last. No emojis.
- When he states a new fact or rule, change it in `base/bank.toml` or here in the same turn, replacing the old line. One place, never two.

## plan.toml

```toml
company = "Acme"
job_title = "Backend Engineer"          # title from the post, without Junior/Intern/Senior
headline = ["Backend Engineer", "Python, Django, PostgreSQL", "Cairo, Egypt", "Open to Relocation"]
summary = "Two nearly full lines, about 235 characters (a line fits about 125)."
order = ["Projects", "Experience", "Education and Training"]
keywords = ["Python", "REST API"]       # 25 to 35 real terms from the post, for the coverage report

[[projects]]                            # also [[experience]] and [[education]]
use = "platform"                        # section name in base/bank.toml
stack = "Python, Django, PostgreSQL"    # optional override
bullets = ["what2", "api2", "load2"]    # 3 per main project; in jobs "?key" may be dropped to fit
text = { api2 = "Reworded bullet, same facts." }   # optional

[skills]
"Languages" = "Python, TypeScript, SQL"
```
