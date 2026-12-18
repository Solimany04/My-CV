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
