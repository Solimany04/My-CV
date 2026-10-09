# CV Knowledge System — Operating Manual for Claude

This repo is AbdurRahman (Abdelrhman Sherif Mahmoud)'s career knowledge base and CV factory.
The Claude account is shared with Ahmed (a designer) — everything here is about **AbdurRahman only**.

## Layout

| Path | What it is |
|---|---|
| `knowledge/` | **Source of truth about AbdurRahman.** Modular markdown, one file per topic / role / project. |
| `knowledge/07-open-questions.md` | The interview queue — what Claude still needs to ask, in priority order. |
| `Abdelrhman Sherif CV.tex` / `.pdf` | The **master CV** (Jake's Resume LaTeX template). |
| `applications/<YYYY-MM>-<company>-<role>/` | One folder per job: `job.md`, `cv.tex`, `cv.pdf`, `notes.md`. |
| `Source Content/` | Raw dumps (project docs, AI summaries). Input only — facts get distilled into `knowledge/`. |
| `Prompts/` | AbdurRahman's own prompt templates (fact extractor, LaTeX bullet writer with CPL rules). |

Every `knowledge/` file is also mirrored as a doc in the claude.ai Project **"My CV"**, so chats without repo access (voice mode) can read it.

## Mode 1 — Interview (voice chats)

Goal: grow the knowledge base a little every session.

1. Open `knowledge/07-open-questions.md`. Start with the top unanswered item unless AbdurRahman brings something new ("I started X", "I finished Y") — new things always come first.
2. Ask **one question at a time**, short and conversational (it's voice). Follow up for: dates, his exact role, team size, tech stack, the problem, what *he* did vs. the team, numbers (users, %, time, cost, volume), and outcome.
3. Push gently for metrics; if there's no real number, record that — **never invent or round up numbers**.
4. Keep the CV honest: if something on the current CV is stronger than what he describes, say so.
5. Near the end, read back a short recap of the new facts so he can correct them. That recap is what the Sync step picks up.

Voice chats usually can't write files. They only need a clear recap at the end.

## Mode 2 — Sync (text chat, says "sync")

1. Find interview chats since the last entry in `knowledge/README.md` → Changelog (use past-chat search / recent chats).
2. Pull only facts **he stated**. Put each in the right module (create a new `02-experience/` or `03-projects/` file for new things).
3. Tick answered items in `07-open-questions.md`; add new questions the answers raised.
4. Add a changelog line, commit and push, then mirror changed files to the Project docs.

## Mode 3 — Tailor (he shares a job post or "build my CV for X")

1. Save the posting to `applications/<YYYY-MM>-<company>-<role>/job.md`; extract must-haves, nice-to-haves, keywords, seniority.
2. Map requirements to evidence in `knowledge/` (`04-skills.md` lists which experience proves each skill). Note real gaps — don't paper over them.
3. Copy the master `.tex` to `cv.tex` in that folder and tailor: headline, summary, skill ordering, which experiences/projects appear, bullet emphasis and keywords. One page.
4. Bullet rules (from `Prompts/Work experience.md`): 1-line bullet ≈ 90–105 chars, 2-line ≈ 190–210 chars; 2–3 bullets per entry; action verb + what + how + measurable result.
5. Compile with `latexmk -pdf` (install TeX Live if missing), check it's one page with no orphan words, send the PDF.
6. `notes.md`: what was emphasized, gaps, likely interview questions. Update the master CV only if he says so.

## Rules

- Facts in `knowledge/` must come from AbdurRahman (or his own source docs). Mark anything unconfirmed `(unconfirmed)`.
- Never fabricate employers, dates, metrics, or tech. Discrepancies go into `07-open-questions.md`.
- Keep the knowledge base factual; persuasive wording belongs in the CV, not in `knowledge/`.
- No emojis.
