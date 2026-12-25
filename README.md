<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="100%" alt="Marmi Richardson, professional log reader in Newcastle NSW, who occasionally turns requirements into code. I untangle systems that weren't meant to talk and turn them into platforms you can prove. A tangle of connected systems becomes intent, code and proof, and then a person signs.">
</picture>

# Hi, I'm Marmi

*Professional log reader who occasionally turns requirements into code. Also an untangler of systems that were never properly introduced.*

**Status:** Active, and mildly over-caffeinated.

<p>
  <img src="https://img.shields.io/badge/Azure-0078D4?style=flat&logo=microsoftazure&logoColor=white" alt="Azure">
  <img src="https://img.shields.io/badge/Terraform-7B42BC?style=flat&logo=terraform&logoColor=white" alt="Terraform">
  <img src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat&logo=githubactions&logoColor=white" alt="GitHub Actions">
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Claude-D97757?style=flat&logo=claude&logoColor=white" alt="Claude">
</p>

I live in Newcastle (Newy), NSW, and since 2009 I've been the person who gets called when two systems refuse to talk to each other: trains, banks and government, mostly. I'd love to say that was a career plan. In truth, I kept volunteering to read the logs, and nobody fought me for the job.

These days it's cloud platforms and integration. AI is the next thing, so I'm practising it in public, on top of a career that started in 2000, 240+ integrations and 13 certifications. It's a solid foundation. I'm the one on stabilisers.

**Start with [the time I broke my own rule](#start-here-azure-architecture-as-code).** I did it in a test subscription, to see if anything would notice. Something did.

These are personal projects, built in my own time, usually after the dogs have gone to bed. They don’t represent my employer or clients.

## What I can do

| I can | Don't take my word for it |
| --- | --- |
| Get systems talking | I've led a portfolio of 240+ integrations and worked on real-time payments. The [integration patterns](https://github.com/marmigrace/fdai-enterprise-integration) I'm writing down assume any message can turn up twice |
| Turn a design rule into a check that can fail | [A test record](https://github.com/marmigrace/az-aac/blob/main/infra/tests/azure/event-hubs/evidence-2026-12-11.md#drift-check-result) of Terraform catching the person who wrote the rule. Me |
| Work out what broke | My changes cut incidents by 95 percent on one integration platform. The [incident investigator](https://github.com/marmigrace/fdai-incident-investigator) is my attempt to teach the habit to code |
| Put AI to work with guardrails | [A document assistant](https://github.com/marmigrace/fdai-enterprise-rag) that answers with a checked quote or not at all, and [an evaluation harness](https://github.com/marmigrace/fdai-llm-evaluation) that fails the run when a mandatory check fails. Both practise on stand-in models for now |
| Explain the bill | Two FinOps certifications, and [AI FinOps](https://github.com/marmigrace/fdai-ai-finops), which reports the cost per successful task |
| Set standards people can run | [Engineering standards](https://github.com/marmigrace/engineering-standards#the-repository-baseline) with a command that checks them, including on me |

The projects run on made-up data unless they say otherwise. The career numbers are real.

## How I work

**AI drafts, code decides, a person signs.** I use AI to help draft a design. I write down why a decision matters and give the requirement an ID. When I can test it, I want to see the test fail for the right reason. A person still decides whether the design fits and whether to accept an exception. Often that's me, which takes some of the grandeur out of it.

## Start here: Azure Architecture as Code

In [az-aac](https://github.com/marmigrace/az-aac), the design decision, the code that implements it and the evidence live together in Git. That’s what I mean by **Architecture as Code**.

Take Azure Event Hubs. I want clients to use Microsoft Entra ID. The [standard](https://github.com/marmigrace/az-aac/blob/main/architecture/standards/event-hubs.md) calls that requirement `EH-STD-004`, and the [Terraform module](https://github.com/marmigrace/az-aac/blob/main/infra/terraform/modules/integration/event-hubs/main.tf) switches off local authentication.

Then I turned it back on in a test subscription.

Terraform spotted the change. The check against the deployed namespace told me **which design requirement I’d broken**. After the fix, Terraform reported no changes and the check passed.

[Read the test record](https://github.com/marmigrace/az-aac/blob/main/infra/tests/azure/event-hubs/evidence-2026-12-11.md#drift-check-result) or [check coverage for another service](https://github.com/marmigrace/az-aac/blob/main/COVERAGE.md). The project is active. Coverage varies by service, and a test in my subscription can’t establish readiness for yours.

## Practising for the next thing

I could read about AI, or I could build the parts that keep it honest and find out where they break. So far the models are stand-ins, so what's being tested is the checks, and me. The [Forward-Deployed AI Lab](https://github.com/marmigrace/fdai-portfolio) is where I practise: nine public, MIT-licensed repositories, so you can practise with them too. Each has a first slice that runs locally on made-up data, and a README that says what it doesn't prove. None has run in production.

<p align="center">
  <img src="assets/practising-ai.jpg" width="640" alt="Watercolour illustration of a small round robot on stabiliser wheels carefully stacking a tower of wooden blocks on a solid stone foundation with railway tracks and cables built into it. AI-generated with Gemini.">
  <br><sub>Solid foundation, learner on top. Illustration AI-generated with Gemini.</sub>
</p>

Three to start with:

- **[Incident investigator](https://github.com/marmigrace/fdai-incident-investigator)**. Ranks likely causes for three made-up faults, with evidence for and against, or says it doesn't have enough. Read-only, fixed rules, no AI model yet. It has never met a real incident, so it's very relaxed.
- **[Enterprise integration](https://github.com/marmigrace/fdai-enterprise-integration)**. Contract events that repeat, arrive late or fail halfway. A repeat has no further effect, a person decides when extraction is unsure, and the destination is simulated.
- **[AI FinOps](https://github.com/marmigrace/fdai-ai-finops)**. Prices AI usage by team, checks it against a mock bill and reports cost per successful task. Every figure is invented, so it's the only bill I've enjoyed.

## Other things I've built

- **[Engineering standards](https://github.com/marmigrace/engineering-standards)**. The conventions I reuse across projects. [Try the baseline checks](https://github.com/marmigrace/engineering-standards#the-repository-baseline) and see which decisions still need a reviewer.
- **[What-if architecture simulator](https://github.com/marmigrace/what-if-architecture-simulator#quick-start)**. Change the budget or availability target and compare two design reviews. The demo runs offline without an API key.
- **[Logikos Nexus](https://github.com/marmigrace/logikos)**. A design I’m exploring: if a payments API loses a field, [which applications need to change](https://github.com/marmigrace/logikos/blob/main/examples/bank-scenario.md)? The bank is invented and there’s no product release yet.
- **[Visual notes](https://github.com/marmigrace/visual-notes#featured-notes)**. My TOGAF, FinOps and PRINCE2 study notes, generated with Gemini. My handwriting wouldn’t have helped anyone.

## The career, speed-run 🚆💳🏛️

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/career-dark.svg">
  <img src="assets/career-light.svg" width="100%" alt="Career in two rows, working since 2000: 2001 manufacturing systems analyst for planning, payroll and quality; 2005 consulting Java developer on credit, tills and student records; 2009 rail integration developer; 2016 payments, Australia's real-time NPP; 2018 government justice integration; 2018 rail IoT and cloud telemetry; 2022 enterprise integration lead for 240+ integrations; now still reading logs, across cloud, integration and AI.">
</picture>

I started work in 2000 as a graduate student assistant at my old university, while doing my master's. I'd just finished a computer science degree and gone straight back for more. By 2001 I was looking after a manufacturer's systems: planning, payroll, maintenance and quality. From 2005 I was a consultant, writing Java for bank credit, shop tills and student records. For the last of those I led a team of developers.

In 2009 a rail fleet maintenance project hired me for my Java, as an integration developer with zero integration experience. A week later I was building message flows. Six months later I was discussing the design with the architects, and they kept letting me. From a team of more than 70, I was one of five people kept on to take that system to production. The feedback had been good. It also helped that I knew where the logs were.

After a stint as a systems analyst in 2011, I was back on rail by 2013. In 2016 came real-time payments for Australia's New Payments Platform (NPP). In 2018 I worked on government justice integration, and on trains that send telemetry to the cloud. From 2022 I led enterprise integration across 240+ integrations. Along the way I learnt that every integration is easy until the second system joins.

<p align="center">
  <img src="assets/dogs/dogs-log-readers.jpg" width="640" alt="Watercolour illustration of two long-haired dachshunds with a printout that runs off a desk and across the floor: Yuki, cream with red speckles, reads it in small round glasses while Obie, black and tan, sleeps on it. AI-generated with Gemini.">
  <br><sub>Log review in progress. Yuki (left) is reading. Obie (right) has read enough. Illustration AI-generated with Gemini.</sub>
</p>

## Certifications

13 certifications in eleven months, from November 2025 to September 2026. I'd call it discipline. The dogs had other words for it.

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

## Who I am underneath

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/off-the-clock-dark.svg">
  <img src="assets/off-the-clock-light.svg" width="100%" alt="Five illustrated tiles: Lego collector; Obie and Yuki, two dachshunds who run code review; learning golf; living in Newcastle (Newy), NSW by choice; and a certification frenzy that produced 145+ AI-generated study notes.">
</picture>

Curious, mostly. I'd rather find out than guess, which explains the logs, the certifications and the evenings spent building checks that tell me I'm wrong.

The rest is Lego, golf lessons (results pending), Newy by choice, and two dachshunds called Obie and Yuki who run code review. Their approval process is mostly snacks.

<p align="center">
  <img src="assets/dogs/dogs-watercolour.jpg" width="640" alt="Watercolour illustration of two long-haired dachshunds: Yuki, cream with red speckles, on the left and Obie, black and tan, on the right, sitting beside a code review printout with a pawprint stamp. AI-generated with Gemini.">
  <br><sub>Yuki (left) and Obie (right), senior reviewers. Illustration AI-generated with Gemini.</sub>
</p>

## Get in touch

Open an issue on any of the repositories above. I read them all. You've seen what I'm like with logs.

## Contributing

This is a profile repository and I maintain it alone. Changes start as an issue raised through intake, and a pull request then closes that issue. [AGENTS.md](AGENTS.md) has the steps. Run `python3 scripts/check.py` before you push: it checks links, images and alt text, and that the certifications banner matches [its data](data/certifications.json). CI adds the baseline check on every pull request.

To report a security problem, see [SECURITY.md](SECURITY.md).

## Licence

No licence is granted. All rights reserved.
