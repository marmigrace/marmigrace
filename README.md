<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="100%" alt="Marmi Richardson, platform architect in Newcastle NSW. I untangle systems that weren't meant to talk and turn them into platforms you can prove. A tangle of connected systems becomes intent, code and proof, and then a person signs.">
</picture>

# Hi, I'm Marmi 👋

**Status:** Active.

I'm a platform architect in Newcastle (Newy), NSW. I've spent 20+ years connecting systems that were never meant to talk to each other, across trains, banks and government. These days I'm a **professional untangler**: I turn messy technology requirements into platforms that are reusable, governed, testable and measurable.

Everything below is my own work, built in my own time. None of it is my employer's, and none of it speaks for anyone else.

**New here?** Start with [Azure Architecture as Code](#start-here-azure-architecture-as-code). It's the project that shows how I work best.

## How I work

**AI drafts, code decides, a person signs.** An assistant can write the first draft. A check, a test or a deployment decides whether it's right. Then a named person reads it and signs it off.

In practice that means:

- A design decision is written down with its sources, then turned into code and a check that can fail.
- Governance runs inside the pipeline, not in a document nobody opens.
- A claim comes with its evidence. Anything I haven't tested says so.

## Start here: Azure Architecture as Code

**[az-aac](https://github.com/marmigrace/az-aac)** shows platform architecture and continuous assurance. Status: Active, built in phases.

An architecture diagram tells you what should exist. It can't tell you whether the platform you deployed still meets the design.

az-aac joins those steps up for Azure. Each resource gets a cited standard (what must be true), a pattern (one configuration to build), Terraform, checks that test the standard before deployment (Checkov and OPA), and Azure Policy definitions that check it at runtime once an organisation assigns them. A test kit then deploys the pattern to a personal test subscription, reads it back and tears it down.

**One example, end to end.** The Event Hubs standard says local (shared-key) authentication must be off (`EH-STD-004`). In the [recorded Azure test](https://github.com/marmigrace/az-aac/blob/main/infra/tests/azure/event-hubs/evidence-2026-12-11.md), the kit simulated someone turning it on by hand. Terraform saw the drift and the as-built check failed on `EH-STD-004`. The fix brought both back to green. The run cost an estimated A$1 or less.

**Where it's up to (12 December 2026):** 74 Azure resources mapped, 15 patterns, 11 Terraform modules and 9 resources with a recorded Azure test, per its [coverage page](https://github.com/marmigrace/az-aac/blob/main/COVERAGE.md). It is not endorsed by Microsoft and isn't a production-certified platform. The examples haven't been verified end to end, and the README says so.

Start with: [Start here](https://github.com/marmigrace/az-aac/blob/main/START-HERE.md), then [Coverage](https://github.com/marmigrace/az-aac/blob/main/COVERAGE.md).

## Other things I've built

They follow a loop: **learn** in the open, **standardise** what works, **build** on it, then **prove** it.

- **[engineering-standards](https://github.com/marmigrace/engineering-standards)** (standardise). Status: Active, baseline 2026.12 released. A cross-discipline engineering baseline (AI, cloud, security, delivery) with its sources cited and a deterministic checker, `python3 scripts/check.py`, that runs in CI. Start with: [the docs site](https://marmigrace.github.io/engineering-standards/).
- **[what-if-architecture-simulator](https://github.com/marmigrace/what-if-architecture-simulator)** (build). Status: working personal demo. Security, FinOps and Reliability agents debate a design brief and a Chief Architect writes the verdict. Code sets a verdict floor, so the model can make a verdict stricter but never more lenient. It runs offline in demo mode with no API key, and its 23 tests passed in that mode on 12 December 2026. Start with: [Quick start](https://github.com/marmigrace/what-if-architecture-simulator#quick-start).
- **[logikos](https://github.com/marmigrace/logikos)** (build). Status: design stage, nothing released or for sale. Logikos Nexus is my long-term product idea: know what you have, see what a change will break, and prove it. Start with: [Where I'd start](https://github.com/marmigrace/logikos#where-id-start-nexus-discover).
- **[visual-notes](https://github.com/marmigrace/visual-notes)** (learn). Status: Active. 145 one-page study notes on TOGAF 10, FinOps and PRINCE2 7, generated with Gemini as an experiment in learning in public. They're AI-generated, not hand-drawn. Start with: [the featured notes](https://github.com/marmigrace/visual-notes#featured-notes).

## The career, speed-run 🚆💳🏛️

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/career-dark.svg">
  <img src="assets/career-light.svg" width="100%" alt="Career along one line: 2009 rail integration developer; 2016 payments, Australia's real-time NPP; 2018 government justice integration; 2018 rail IoT and cloud telemetry; 2022 enterprise integration lead for 240+ integrations; now platform architect across cloud, integration and AI.">
</picture>

I started in 2009 as an integration developer on rail fleet maintenance. In 2016 I worked on real-time payments for Australia's New Payments Platform (NPP), and in 2018 on government justice integration and on trains that send telemetry to the cloud. From 2022 I led enterprise integration across 240+ integrations. Now I'm a platform architect across cloud, integration and AI.

## Certifications

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/certifications-dark.svg">
  <img src="assets/certifications-light.svg" width="100%" alt="Certifications in four groups, each with its issuer's badge: architecture (three TOGAF certifications), cloud and AI (four Microsoft Fundamentals), cost and FinOps (two FinOps Foundation certifications), and service, security and delivery (ISO/IEC 27001 Foundation, ITIL 4 Foundation, CSM and CSPO). The list below has each one with its verification link.">
</picture>

<!-- certifications:start -->

- The Open Group Certified: Applied TOGAF Enterprise Architecture Practitioner, The Open Group, Sep 2026: [verify on Credly](https://www.credly.com/badges/f48810d3-39f5-4cbc-a8b0-c4ad7ea1bec5)
- TOGAF Enterprise Architecture Practitioner, The Open Group, Sep 2026: [verify on Credly](https://www.credly.com/users/marmi-richardson)
- TOGAF Enterprise Architecture Foundation, The Open Group, Aug 2026: [verify on Credly](https://www.credly.com/users/marmi-richardson)
- Microsoft Certified: Azure Fundamentals (AZ-900), Microsoft, Nov 2025: [verify on Microsoft Learn](https://learn.microsoft.com/en-us/users/marmigrace/credentials/d2de0215de3f8428)
- Microsoft Certified: Azure AI Fundamentals (AI-900), Microsoft, Dec 2025: [verify on Microsoft Learn](https://learn.microsoft.com/en-us/users/marmigrace/credentials/af0f33ea5e2f731e)
- Microsoft Certified: Azure Data Fundamentals (DP-900), Microsoft, Dec 2025: [verify on Microsoft Learn](https://learn.microsoft.com/en-us/users/marmigrace/credentials/1f42cd12b9bd4dcc)
- Microsoft Certified: Security, Compliance, and Identity Fundamentals (SC-900), Microsoft, Dec 2025: [verify on Microsoft Learn](https://learn.microsoft.com/en-us/users/marmigrace/credentials/b09865ce7314c46c)
- FinOps Certified Practitioner, FinOps Foundation, Dec 2025: [verify on the issuer](https://verify.skilljar.com/c/rn8qii5tjcgd)
- FinOps Certified FOCUS Analyst, FinOps Foundation, Jan 2026: [verify on the issuer](https://verify.skilljar.com/c/6xxkr8vf9whd)
- ISO/IEC 27001:2022 Foundation, PECB, Apr 2026: [verify on Credly](https://www.credly.com/badges/80c0d652-1c22-4a4e-871a-d170a6281897)
- ITIL 4 Foundation Certificate in IT Service Management, PeopleCert, Feb 2026: [verify on PeopleCert](https://badges.peoplecert.org/Badge/en/2/26077BF9-E715-4343-9D5E-462180AAAE4E)
- Certified ScrumMaster (CSM), Scrum Alliance, Jan 2026: listed on my professional profile
- Certified Scrum Product Owner (CSPO), Scrum Alliance, Feb 2026: [verify on Scrum Alliance](https://bcert.me/sdxfyefyk)

<!-- certifications:end -->

## Off the clock

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/off-the-clock-dark.svg">
  <img src="assets/off-the-clock-light.svg" width="100%" alt="Five illustrated tiles: Lego collector; Obie and Yuki, two dachshunds who run code review; learning golf; living in Newcastle (Newy), NSW by choice; and a certification frenzy that produced 145+ AI-generated study notes.">
</picture>

Lego, two dachshunds called Obie and Yuki who run code review, golf lessons, and Newy by choice.

## Get in touch

Open an issue on any of the repositories above. I read them all.

## Contributing

This is a profile repository and I maintain it alone. Changes start as an issue raised through intake, and a pull request then closes that issue. [AGENTS.md](AGENTS.md) has the steps. Run `python3 scripts/check.py` before you push: it checks links, images and alt text, and that the certifications banner matches [its data](data/certifications.json). CI adds the baseline check on every pull request.

To report a security problem, see [SECURITY.md](SECURITY.md).

## Licence

No licence is granted. All rights reserved.
