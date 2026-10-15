# Notely — Notes management app

- Dates on CV: Jul 2025 – Sep 2025
- Repo: https://github.com/Solimany04/notely-exam

## Conflicting descriptions
- Current CV: "Full-Stack", React + Next.js, live WYSIWYG editor, CI/CD, Vercel, large datasets.
- His own project summary: React 19 + Vite, React Router 7, Tailwind 4, Context API, localStorage persistence with a service layer prepared for Axios/REST. No backend.
- 2026-10-15: he said the Next.js full-stack description is accurate. But the public repo (notely-exam) is React 19 + Vite with Axios calls to a json-server-style mock (backend/db.json, localhost:3000/notes) that were later commented out in favor of localStorage; no Next.js, no CI workflows. Live: https://notely-phi.vercel.app. Possibly a different/private full-stack version exists (unconfirmed). Until a repo shows it, describe the repo version.

## Confirmed details (from summary)
- Categories (Personal, Business, Home), real-time search, filter, sort; responsive 1–4 column grid.
- Service-layer pattern (notes.services.js) abstracting CRUD for a later REST migration.
- SweetAlert2 confirmations, live preview while editing.
