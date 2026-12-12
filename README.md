<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="100%" alt="Marmi Richardson, systems architect in Newcastle NSW, who turns requirements into code. I untangle systems that weren't meant to talk and turn them into platforms you can prove. A tangle of connected systems becomes intent, code and proof, and then a person signs.">
</picture>

# Hi, I'm Marmi 👋

*Systems architect who turns requirements into code. Also a professional untangler of systems that were never properly introduced.*

**Status:** Active, and mildly over-caffeinated.

I live in Newcastle (Newy), NSW. For 20-odd years I've been the person who gets called when two systems refuse to talk to each other: trains, banks and government, mostly. I'd love to say that was a career plan. Mostly I just kept volunteering to read the logs.

These days I try to turn messy technology requirements into platforms that are reusable, governed, testable and measurable. "Try" is doing honest work in that sentence, which is why everything below shows its evidence.

It's all my own work, built on my own time, usually after the dogs have gone to bed. None of it is my employer's, and none of it speaks for anyone else.

**New here?** Start with [Azure Architecture as Code](#start-here-azure-architecture-as-code). It's the one I'd show you first if we were standing at a whiteboard.

## How I work

**AI drafts, code decides, a person signs.** I let an assistant write the first draft, because it types faster than I do. Then a check, a test or a deployment decides whether it's actually right. Then a named person (usually me, sometimes squinting) reads it and signs it off.

- Decisions get written down with their sources, then turned into code and a check that can fail. A check that can't fail is just a wish.
- Governance lives in the pipeline, not in a document nobody opens. I've written a few of those documents. I'm sorry.
- Claims come with evidence. If I haven't tested something, the README says so.

## Start here: Azure Architecture as Code

**[az-aac](https://github.com/marmigrace/az-aac)** is platform architecture with receipts. Status: Active, built in phases.

An architecture diagram tells you what should exist. It goes very quiet when you ask whether the platform you deployed still matches it.

az-aac joins those steps up for Azure. Each resource gets a cited standard (what must be true), a pattern (one configuration to build) and Terraform. Checks test the standard before deployment (Checkov and OPA), and Azure Policy definitions check it at runtime once an organisation assigns them. A test kit then deploys the pattern to a personal test subscription, reads it back and tears it down, ideally before it costs me anything interesting.

**One example, end to end.** The Event Hubs standard says local (shared-key) authentication must be off (`EH-STD-004`). In the [recorded Azure test](https://github.com/marmigrace/az-aac/blob/main/infra/tests/azure/event-hubs/evidence-2026-12-11.md), the kit played the villain and turned it back on by hand. Terraform noticed the drift, the as-built check failed on `EH-STD-004`, and the fix put both back to green. Total damage: an estimated A$1 or less.

**Where it's up to (12 December 2026):** 74 Azure resources mapped, 15 patterns, 11 Terraform modules and 9 resources with a recorded Azure test, per its [coverage page](https://github.com/marmigrace/az-aac/blob/main/COVERAGE.md). It isn't endorsed by Microsoft and it isn't a production-certified platform. The examples haven't been verified end to end yet, and the README admits it.

Start with: [Start here](https://github.com/marmigrace/az-aac/blob/main/START-HERE.md), then [Coverage](https://github.com/marmigrace/az-aac/blob/main/COVERAGE.md).

## Other things I've built

They follow a loop I didn't plan but now pretend I did: **learn** in the open, **standardise** what works, **build** on it, then **prove** it.

- **[engineering-standards](https://github.com/marmigrace/engineering-standards)** (standardise). Status: Active, baseline 2026.12 released. The engineering baseline I wish someone had handed me years ago (AI, cloud, security, delivery), with its sources cited and a checker, `python3 scripts/check.py`, that runs in CI and doesn't care about my feelings. Start with: [the docs site](https://marmigrace.github.io/engineering-standards/).
- **[what-if-architecture-simulator](https://github.com/marmigrace/what-if-architecture-simulator)** (build). Status: working personal demo. Security, FinOps and Reliability agents argue about a design brief so you don't have to, and a Chief Architect agent writes the verdict. Code sets a verdict floor, so the model can be stricter than the rules but never more lenient. It runs offline in demo mode with no API key, and its 23 tests passed in that mode on 12 December 2026. Start with: [Quick start](https://github.com/marmigrace/what-if-architecture-simulator#quick-start).
- **[logikos](https://github.com/marmigrace/logikos)** (build). Status: design stage, nothing released or for sale. Logikos Nexus is my long-term product idea, currently living mostly in design docs and my head: know what you have, see what a change will break, and prove it. Start with: [Where I'd start](https://github.com/marmigrace/logikos#where-id-start-nexus-discover).
- **[visual-notes](https://github.com/marmigrace/visual-notes)** (learn). Status: Active. 145 one-page study notes on TOGAF 10, FinOps and PRINCE2 7, generated with Gemini as an experiment in learning in public. They're AI-generated, not hand-drawn. Trust me, my handwriting would not have helped anyone. Start with: [the featured notes](https://github.com/marmigrace/visual-notes#featured-notes).

## The career, speed-run 🚆💳🏛️

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/career-dark.svg">
  <img src="assets/career-light.svg" width="100%" alt="Career along one line: 2009 rail integration developer; 2016 payments, Australia's real-time NPP; 2018 government justice integration; 2018 rail IoT and cloud telemetry; 2022 enterprise integration lead for 240+ integrations; now systems architect across cloud, integration and AI.">
</picture>

I started in 2009 as an integration developer on rail fleet maintenance. In 2016 I worked on real-time payments for Australia's New Payments Platform (NPP), and in 2018 on government justice integration and on trains that send telemetry to the cloud. From 2022 I led enterprise integration across 240+ integrations. Now I'm a systems architect across cloud, integration and AI. Along the way I learnt that every integration is easy until the second system joins.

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

Lego, golf lessons (results pending), Newy by choice, and two dachshunds called Obie and Yuki who run code review. Their approval process is mostly snacks.

<p align="center">
  <img src="assets/dogs/dogs-watercolour.jpg" width="640" alt="Watercolour illustration of two long-haired dachshunds: Yuki, cream with red speckles, on the left and Obie, black and tan, on the right, sitting beside a code review printout with a pawprint stamp. AI-generated with Gemini.">
  <br><sub>Yuki (left) and Obie (right), senior reviewers. Illustration AI-generated with Gemini.</sub>
</p>

## Get in touch

Open an issue on any of the repositories above. I read them all, usually with a coffee in hand.

<p align="center">
  <img src="assets/dogs/dogs-sticker.jpg" width="120" alt="Cartoon sticker of Yuki, cream with red speckles, and Obie, black and tan, peeking over a laptop that shows a green tick. AI-generated with Gemini.">
  <br><sub>Approved by Yuki and Obie. Illustration AI-generated with Gemini.</sub>
</p>

## Contributing

This is a profile repository and I maintain it alone. Changes start as an issue raised through intake, and a pull request then closes that issue. [AGENTS.md](AGENTS.md) has the steps. Run `python3 scripts/check.py` before you push: it checks links, images and alt text, and that the certifications banner matches [its data](data/certifications.json). CI adds the baseline check on every pull request.

To report a security problem, see [SECURITY.md](SECURITY.md).

## Licence

No licence is granted. All rights reserved.
