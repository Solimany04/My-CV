# Notes: Hatch, Forward Deployed Engineer (2026-12-21)

Built from the content inventory he approved ("approved"), /mnt/project-files/cv-applications/hatch-fde-inventory.md. The 6 inventory questions were not answered, so nothing from them went into bullets.

## Emphasized
- Headline: Forward Deployed Engineer | Python, TypeScript, LLMs | Cairo, Egypt | Open to Relocation (San Francisco).
- Summary: root-causes production failures, ships LLM apps, tool-calling agents and API integrations, works directly with clients; has served American customers (FDE rule; Hatch serves US service businesses).
- eksaudi and Tbarak titled Forward Deployed Engineer. eksaudi led by debugging and deploying the partner CRM; LLM chat-review spec second. Tbarak led by the Chrome-trace performance root cause.
- Concentrix one 2-line bullet: American, European and Gulf customers, enterprise CRM, pressure, top performer.
- AI Task Platform: real users, webhooks/REST integration, load test with simulated workers plus worker instrumentation, LLM evaluation and guardrails.
- PAB one line (MCP tool calling). School Management System one bullet (AI coding agents, CI catching regressions).
- Education and Training: degree with coursework, DEPI, NVIDIA (tool calling). Skills in the post's words; In Progress: Elixir, Go, voice AI agents.

## Keyword coverage
Base CV about 13/40; this CV about 27/40.

## Gaps (interview prep only)
- No Elixir or Go yet (listed In Progress).
- No voice AI / telephony (STT, TTS, Twilio); post says it is taught on the job.
- No feature flags, OpenTelemetry spans or a data warehouse; observability shown via heartbeats, load tests and Chrome traces.
- No A/B comparison of models on real traffic.
- No CRM or scheduling API connector built (deployed a CRM, built Telegram webhooks).
- About 1 year of paid tech work vs 1-4 asked (inside the range).
- Hybrid San Francisco: needs relocation and US work authorization.

## Likely interview questions
- Walk through one production failure you root-caused end to end (Tbarak font stall with Chrome traces; partner CRM build blockers).
- How would you debug a voice agent that booked the wrong appointment slot? (trace the tool-call arguments vs the scheduling API response)
- How do you know a fix worked in production? (load tests, heartbeats, measured before/after numbers)
- How did you catch and stop the hallucinated quote? What evals would you add?
- When does a fix belong in client config, the integration layer or the core pipeline?
- Tell us about handling a frustrated American customer under pressure (Concentrix).
- How do you use AI coding tools while owning correctness? (247 and 450 test suites, PR review)
- Visa and relocation to San Francisco.
