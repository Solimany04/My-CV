# My-CV repo — instructions for Claude

The knowledge base about AbdurRahman (Abdelrhman Sherif Mahmoud) is no longer in this repo.
It lives in a tabbed Claude Doc: **AbdurRahman - CV Knowledge Base**
https://claude.ai/artifact/AdiyNxTfFS83QLzXmd2Rzq (doc id `4e02e3cd-47e9-4d1b-a85b-057757715b62`)

- Its "Start here" tab has the tab map (tab ids and body ids). Read only the tabs a task needs.
- Its "Operating manual" tab holds the full rules for the Interview and Sync modes.
- The old `knowledge/` folder was removed on 2026-10-24; it is in git history (commit 86bd49e) for reference only.

## Tailoring a CV

Follow `TAILORING.md` and read only it and `base/bank.toml`. It replaces the doc's Mode 3, Tailoring checklist and CV lessons tabs for this job, so do not read the doc.

## What stays in this repo

| Path | What it is |
|---|---|
| `Abdelrhman Sherif CV.tex` / `.pdf` | Master CV (older Jake's Resume layout; the base CV has the current one) |
| `base/cv.tex` / `.pdf` | Base CV for any technical role (Full-Stack Developer + LLM integration, A4). `tools/cv.py` takes the layout and contact line from it |
| `TAILORING.md` | The tailoring procedure and all his CV rules |
| `base/bank.toml` | Every CV-ready bullet with its facts and limits; tailored CVs pick from it |
| `tools/cv.py` | Builds, fits and checks a CV from a `plan.toml` |
| `applications/<YYYY-MM>-<company>-<role>/` | One folder per job: `job.md`, `plan.toml`, `cv.tex`, `cv.pdf`, `notes.md` |
| `Source Content/` | Raw project dumps; input only |
| `Prompts/` | AbdurRahman's prompt templates (fact extractor, LaTeX bullet writer with CPL rules) |

New facts from interviews or Sync go in the doc and, when CV-worthy, in `base/bank.toml` too.
The account is shared with Ahmed (a designer); this repo is about AbdurRahman only. No emojis.
