# Notes: Coca-Cola HBC, Microsoft SharePoint Developer (2026-12-04)

## Fit, stated plainly
This is a long shot. The post is a Microsoft-stack specialist role: SharePoint Online and SPFx, C#/.NET, Microsoft Graph, Azure Functions, Key Vault and Storage, Viva, Entra ID, and at least 3 years of SharePoint development. He has none of these on record. What overlaps is the front end (React, TypeScript, JavaScript, HTML/CSS, Node.js), integrations, testing, CI, Git, performance work and stakeholder work. The one opening is the post's own line about taking a risk on people without the perfect experience.

## What was emphasized
- Headline: Full-Stack Developer | React.js, TypeScript, Python/Django, Third-Party Integrations. "Open to Remote" dropped (on-site, New Cairo).
- Summary: responsive React and TypeScript web apps, secure integrations, tests and CI; troubleshooter who turns business needs into software with English-speaking stakeholders.
- AI Platform: stack line TypeScript and React first; API bullet reframed as secure third-party integrations; queue bullet reframed as troubleshooting; last bullet on releases through PRs, version control, CI and 247 tests (local chat summaries dropped).
- Tbarak moved above eksaudi (main React/TypeScript proof); first bullet adds responsive, React, TypeScript and owner-managed content; PageSpeed bullet says "on the preview build" (perf PR still not merged).
- PAB cut to 2 bullets: backend dashboard and the Gemini integration; stack adds Node.js.
- Skills renamed "Skills", grouped Frontend, Backend and Integrations, Quality and DevOps, AI, using the post's wording (React.js, HTML/CSS, Git (version control)).

## Keyword coverage (37 terms from the post)
- Base CV: 11/37. Tailored: 19/37.
- Added: release, version control, secure, stakeholders, third-party integrations, HTML/CSS, troubleshooting, responsive.

## Gaps (not on the CV, and must not be)
- SharePoint Online, SPFx, site and site-collection management, app catalog packaging, SharePoint and Microsoft 365 Search, PnP JS, PnP Search web parts
- C#/.NET
- Microsoft Graph, Microsoft 365, Viva Connections, Viva Engage, Viva Amplify, Entra ID targeting
- Azure Functions, Azure Key Vault, Azure Storage
- Gulp, Heft, Yeoman, Webpack, Fluent UI React
- WCAG 2.0 AA accessibility (nothing recorded)
- Information architecture, metadata and taxonomy (nothing beyond Tbarak's CMS)
- Agile (claimed earlier, no proof)
- About 1 year of experience vs 3+ years of SharePoint asked

## Fastest ways to narrow the gap (if he wants this track)
- Free Microsoft 365 Developer Program tenant (if he qualifies) and build one SPFx web part in React and TypeScript with Fluent UI, calling Microsoft Graph through PnP JS, deployed through the app catalog. That covers about 8 missing keywords with real proof.
- An Azure Function that reads a secret from Key Vault would cover two more.

## Likely interview questions
- Have you used SharePoint, SPFx or Microsoft Graph? (Answer honestly; point to React/TypeScript and the integration API.)
- Walk us through securing the REST API (hashed keys, rate limits, idempotency).
- How did you find the font-loading stall on Tbarak?
- How do you handle a stakeholder who rules out your preferred design? (Tbarak static export story.)
- What would you do in your first month to learn our SharePoint estate?
- How much of the code did AI agents write? (Be ready to explain the split.)
