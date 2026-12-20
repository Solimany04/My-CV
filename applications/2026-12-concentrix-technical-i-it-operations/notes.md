# Notes: Concentrix, Technical I, IT Operations (R1620226, Cairo)

Built 2026-12-18 from the latest tailored layout (PwC ETIC CV), rewritten for an IT support / IT operations reader. Internal application: he is a current Concentrix agent.

## What was emphasized

- Headline in the post's title: "Technical I, IT Operations | IT Support, Troubleshooting, Networking (TCP/IP), Windows, Linux | Cairo, Egypt".
- Summary (2 lines): CS graduate already on the Concentrix floor, moving into IT Operations; root-cause troubleshooting of Windows, network and application faults; clears user cases under pressure in fluent English.
- Experience above Projects, and Concentrix first: the post asks for call center experience and he is an internal applicant. Concentrix gets two bullets (enterprise CRM cases over voice and email, top performer on the floor; conflicting demands under pressure). Retail and e-commerce left out; no KPI or quality-audit wording (his rule).
- eksaudi: the Ordira CRM production deploy reworded as "installed and configured" (software installation and configuration).
- Tbarak: the performance bullet leads with tracing the fault to its root cause; "on the preview build" restored per CV lessons (perf PR not merged as of 2026-10-24). Second bullet keeps the owner-constraint decision and stakeholder coordination.
- Section renamed "Technical Projects". AI Task Platform told as systems troubleshooting: the Windows 0xc000001d crash traced to missing AVX-512 on his i7-10870H and the Windows port error; Cloudflare tunnel exposing one path with a secret header; hashed and encrypted credentials with retries and stuck-job recovery; Locust load test.
- School Management System: access control for 4 roles; deploys gated by 391 tests; 24 PRs reviewed (as change requests).
- PAB dropped (no IT operations angle).
- Coursework line: Computer Networks (TCP/IP, OSI model), Operating Systems, Linux, Databases (SQL). MLOps and Machine Learning dropped as irrelevant.
- Skills grouped IT Support, Systems, Networking, Security, Tools, Languages. Languages line added because the post requires fluent English.

## Keyword coverage (pdftotext, 36 terms from this post and other Technical I, IT Operations posts)

- Base CV: 4/36
- This CV: 17/36
- Still missing (no study or use on record, so not on the CV): work orders, upgrades, peripherals, switches/IDF, patching, inventory and reports, antivirus, desktop, telephony support, ITSM tool, SLAs, Active Directory, incident response, CCNA, MCSA, SCCM, BigFix.

## Gaps

- Certifications CCNA, MCSA, SCCM and BigFix: none held. MCSA was retired by Microsoft; current equivalents are role-based Microsoft certifications (check before booking). CCNA is the one most worth starting.
- Call center experience: about 5 months (Jul 2026 to now) vs 1+ year asked (another Cairo copy says 2+).
- No hands-on record of mounting switches, patch panels, hardware inventory, antivirus or Windows patch management, Active Directory, SCCM/BigFix or an ITSM ticketing tool.
- Hardware: the KB only says "hands-on repair and setup" with no details. If he has real examples (building or repairing PCs, setting up a home or office network, installing Windows), add them.
- Networking: coursework lists TCP/IP and OSI only. If his networks course also covered subnetting, switching, VLANs or routing, add them in the post's wording.
- Conflict with an earlier stated preference: in Dec 2026 he said developer roles only, no IT support. This CV was built on his explicit request on 2026-12-18.

## Likely interview questions

1. A user's PC can't reach the network. Walk me through your troubleshooting. (Cable and link light, IP config, ipconfig/ping/nslookup, DNS, gateway, switch port.)
2. What is the difference between a switch and a router? What is a VLAN? How does DHCP work?
3. Tell me about a hard technical fault you fixed. (AVX-512 crash: exit code 0xc000001d, CPU instruction set, pinned build.)
4. How would you prioritize 15 open tickets when a Severity 1 outage comes in?
5. How do you keep antivirus and Windows patches current across many machines? (SCCM/BigFix, WSUS, compliance reports; be honest about no hands-on use.)
6. What is Active Directory used for? How would you reset a user's password or unlock an account?
7. You work the floor today: what IT problems do agents hit most, and how would you reduce them?
8. A team leader asks you to bypass a security rule to get an agent working fast. What do you do? (Conflicting-demands story.)

---

# v2 (2026-12-20): rebuilt after a /context session

The research and his answers are in the KB "Context" tab. He confirmed: Technical I, IT Operations; internal move on Workday; IT Ops first, development as a bonus.

## What changed from v1

- Summary is now 3 short lines (he said lines are fine for this CV): solves colleagues' technical issues on the floor; builds his own PCs and fixes hardware, connectivity and network faults; trained in networks, OS, security and cloud, fluent English.
- Concentrix: 3 bullets. New: he troubleshoots colleagues' day-to-day technical issues (stated 2026-12-20). "Enterprise CRM ticketing system" (Amazon's CRM case system; client not named).
- eksaudi and Tbarak are titled "IT Operations & Systems Specialist". His rule is the post's exact title, but "Technical I" is a Concentrix internal grade, so he picked this title instead (2026-12-20).
- Tbarak PageSpeed bullet: "on the preview build" removed. CV lessons say the perf branch was merged on 2026-12-02.
- New project "Home IT Lab": PCs he built and upgraded; hardware, connectivity and network faults he fixed; home router, Wi-Fi and cabling; user accounts and permissions on Windows and Linux; a PowerShell script that maps a partition's largest folders as a size-sorted tree; In progress: AD lab and CCNA prep.
- AI Task Platform: first bullet now covers worker PCs joined to the server over LAN or the one-path Cloudflare tunnel.
- School Management System cut to make room.
- Coursework adds Computer Security, Cloud Computing, Embedded Systems (self-built ESP32 robot; he built the hardware himself) and Data Science (Excel).
- Skills: IT Operations, Hardware and Systems, Networking, Scripting (PowerShell, Python, C++ (Arduino), Assembly, SQL, Excel), In progress (Active Directory, ITSM incident and problem management (ITIL), CCNA, advanced Excel), Languages.

## Keyword coverage (pdftotext, 43 terms from R1620226 and other Technical I, IT Operations posts)

- v1: 17 of an older 36-term list. v2: 28/43.
- Still missing: work orders, peripherals, switches/IDF, inventory, antivirus, desktop, telephony, SLAs, L1, escalation, MCSA, SCCM, BigFix, documentation.

## In progress items to make real before the interview

- Active Directory: a Windows Server evaluation VM with a domain, users, groups and one Group Policy is enough to talk about it honestly.
- CCNA: start Cisco Networking Academy / Packet Tracer; know VLANs, subnetting, DHCP, switch vs router.
- ITSM/ITIL: incident vs problem vs change, priority and SLA, ticket lifecycle.
- Advanced Excel: XLOOKUP, pivot tables (the post asks for complex functions).

## Open details (ask when he has time)

- Scale of the home network and account work (devices, users). How many PCs he has built.
- Exact PowerShell script features (recursion depth, output format); whether it's on GitHub.
- What technical issues colleagues bring him on the floor (examples, how often).
- Robot: Wi-Fi or Bluetooth, firmware language.

## v2.1 (2026-12-20, his correction)

- Added the Tbarak contact-form security bullet (honeypot, Zod input and phone validation, Upstash rate limiting, Cloudflare Turnstile, Resend) and a Security skills row. He was right: it is security work and belongs on an IT Ops CV.
- Cut to make room: the AI Task Platform load-test bullet.
- Interview note: the form lives on its own branch since the static-export decision; be ready to say it was built and tested but the live site uses WhatsApp contact.

## v3 (2026-12-20): rebuilt content-first

- Full bullet inventory in content-inventory.md; he picked all 7 MAYBE bullets.
- All picks at full wording need about 1.3 pages (cv-2page.tex/pdf), which breaks his "one page or two well-filled pages" rule. Squeezing them onto one page meant gutting the strongest bullets, so it was not done.
- cv.tex/pdf (one page): v2.1 plus Concentrix colleague bullet first, Tbarak training bullet (T4), ESP32 robot as its own entry (R1). Not fitted: E2, A6, S1, S2, P1. NVIDIA line and Languages row cut (English is in the summary).
