<picture>
  <source media="(max-width: 1011px) and (prefers-color-scheme: dark)" srcset="assets/hero-phone-dark.svg">
  <source media="(max-width: 1011px)" srcset="assets/hero-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="100%" alt="Marmi Richardson, integration, cloud and AI, Newcastle NSW. I untangle systems that weren't meant to talk, then write the checks that catch me out. AI drafts, code decides, a person signs. With a drawn portrait of Marmi.">
</picture>

# Hi, I'm Marmi

**I work out why two systems have stopped talking, get them talking again, and leave a check behind for next time.**

I've worked in IT for more than 20 years, including at **Accenture**, **Logica** (now CGI), **Downer**, the **Reserve Bank of Australia** and **Pacific National**, where I was Integration Principal. I started in integration in 2009, and it has taken me through trains, payments and government systems.

Logs are a system's diary, and I read them for a living. I'd love to say that was a career plan. In truth, I kept volunteering, and nobody fought me for the job.

It pays off. One platform I looked after needed a restart at least once a week. I redesigned the parts that jammed and taught it to notice when it was stuck and restart itself. Incidents fell by 95 percent.

**Status:** Active. I build cloud and AI projects with Azure, Terraform, GitHub Actions and Python, and publish the code and test results here.

[I broke my own rule](#i-broke-my-own-rule-on-purpose) · [What I do](#what-i-do) · [How I got here](#how-i-got-here) · [What I'm building](#what-im-building-now) · [Certifications](#certifications) · [Get in touch](#get-in-touch)

## I broke my own rule on purpose

I have a rule for Azure Event Hubs: no shared keys, everyone signs in with Microsoft Entra ID. I wrote the [Event Hubs standard](https://github.com/marmigrace/az-aac/blob/main/architecture/standards/event-hubs.md). I wrote the [Terraform that sets it](https://github.com/marmigrace/az-aac/blob/main/infra/terraform/modules/integration/event-hubs/main.tf).

Then, in a test subscription, I ran a script that switched shared keys on, to see if anything would notice.

<p align="center">
  <img src="assets/dogs/dogs-broken-rule.jpg" width="640" alt="Watercolour illustration of a brass lever wired to a ringing bell on a stone bench, beside a checklist with one line circled. Two long-haired dachshunds lie in front: Yuki, cream with red patches and speckles, looks away while Obie, black and tan, stares straight at you. AI-generated with Gemini.">
  <br><sub>Obie (right) knows who touched the switch. Yuki (left) isn't getting involved. Illustration AI-generated with Gemini.</sub>
</p>

Something did. Terraform spotted the change, and my own check named the exact rule I'd broken:

```text
EH-STD-004: properties.disableLocalAuth
is false, expected true
```

I put it back. Terraform reported no changes, the check passed, and I had been caught by my own paperwork. [Read the test record](https://github.com/marmigrace/az-aac/blob/main/infra/tests/azure/event-hubs/evidence-2026-12-11.md#drift-check-result).

That's [Azure Architecture as Code](https://github.com/marmigrace/az-aac): the decision, the code that carries it out and the evidence, kept together in Git. [Coverage varies by service](https://github.com/marmigrace/az-aac/blob/main/COVERAGE.md).

It's the rule I work to: **AI drafts, code decides, a person signs.** Often that person is me, which takes some of the grandeur out of it.

## What I do

- **Get systems talking.** Real-time payments, train telemetry, government agencies. My [integration patterns](https://github.com/marmigrace/fdai-enterprise-integration) assume any message can turn up twice, because it will.
- **Work out what broke.** Then redesign the part that keeps breaking, so nobody has to restart it every week.
- **Turn a rule into a check that can fail.** The Event Hubs story above is one.
- **Put limits around AI.** A [document assistant](https://github.com/marmigrace/fdai-enterprise-rag) that answers with a checked quote or not at all, and an [evaluation harness](https://github.com/marmigrace/fdai-llm-evaluation) that fails the run when a mandatory check fails. Both use stand-in models for now.
- **Explain the bill.** [AI FinOps](https://github.com/marmigrace/fdai-ai-finops) reports what each successful task cost, not just the total.
- **Set standards people can run.** My [engineering standards](https://github.com/marmigrace/engineering-standards#the-repository-baseline) come with a command that checks them.

## How I got here

**It started in a factory.** I studied computer science in Iligan City, in the southern Philippines, and finished in 2000. My early jobs were at **Maxim**, a semiconductor company, and at a manufacturer, where I looked after the planning, payroll, maintenance and quality systems. Payroll teaches you early that "mostly works" isn't a status.

**Then came code.** At **Accenture** I wrote Java for a credit system at **İşbank** in Turkey and the tills at **O'Reilly Auto Parts** in the US, and built prescription reports for **Walgreens**. Later I led a team building a student records system. Consulting clients over the years have also included the **US Postal Service** and **DB Cargo**.

**Then a train.** In 2009 **Logica**, now part of CGI, hired me for my Java and put me on a rail project as an integration developer, with zero integration experience. A week later I had built and tested my first message flow. Six months later I was discussing the design with the architects, and they kept letting me. The team had been more than 70 people. I was one of five kept on to take the system to production. The feedback had been good. It also helped that I knew where the logs were.

**Then money.** I led systems analysis on projects for the **Asian Development Bank**. At the **Reserve Bank of Australia** I worked on the New Payments Platform, which moves money between Australian banks in real time, and I stayed with that platform through its go-live.

**Then more trains.** At **Downer** I worked on getting trains to report on their own doors, traction and air conditioning, and designed a simulator so we could test the connection without borrowing a train. At **Pacific National** I was Integration Principal and owned the enterprise integration platform. I set the strategy, led delivery and support, and mentored the engineers.

A factory, a bank and a train turn out to have the same problem. Two things need to talk, and each is sure the other one is broken. Every integration is easy until the second system joins.

<picture>
  <source media="(max-width: 1011px) and (prefers-color-scheme: dark)" srcset="assets/career-phone-dark.svg">
  <source media="(max-width: 1011px)" srcset="assets/career-phone-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/career-dark.svg">
  <img src="assets/career-light.svg" width="100%" alt="Timeline of roles from 2001 to now, from systems analyst to Integration Principal at Pacific National. The same list follows as text.">
</picture>

<details>
<summary>The same career, as text</summary>

- 2001, manufacturing: systems analyst (planning, payroll, quality)
- 2005, Accenture: Java developer (credit for İşbank, tills for O'Reilly Auto Parts)
- 2009, Logica (now CGI): first integration role, on a rail project
- 2013, Downer: integration specialist (fleet maintenance)
- 2016, Reserve Bank of Australia: real-time payments (New Payments Platform)
- 2018, Downer: trains that send data to the cloud
- 2022, Pacific National: Integration Principal (enterprise platform owner)
- Now: still reading logs (cloud, integration, AI)

</details>

## What I'm building now

AI needs what integration always needed: clear limits, evidence, and a person who decides. So that's what I build around it.

<p align="center">
  <img src="assets/practising-ai.jpg" width="640" alt="Watercolour illustration of a small round robot on stabiliser wheels carefully stacking a tower of wooden blocks on a solid stone foundation with railway tracks and cables built into it. AI-generated with Gemini.">
  <br><sub>The robot stacks. The foundation was there first. Illustration AI-generated with Gemini.</sub>
</p>

The [Forward-Deployed AI Lab](https://github.com/marmigrace/fdai-portfolio) is nine public repositories. Each has a small working version that runs on your own computer with made-up data, and a README that says what it doesn't prove. The models are stand-ins, and none of it has run in production.

Three to start with:

- **[Incident investigator](https://github.com/marmigrace/fdai-incident-investigator)** ranks likely causes, with evidence for and against, or says it doesn't have enough. It has never met a real incident, so it's very relaxed.
- **[Enterprise integration](https://github.com/marmigrace/fdai-enterprise-integration)** handles contract events that repeat, arrive late or fail halfway. When it isn't sure, a person decides.
- **[AI FinOps](https://github.com/marmigrace/fdai-ai-finops)** prices AI usage by team and checks it against a mock bill. Every figure is invented, so it's the only bill I've enjoyed.

Also on the bench:

- **[What-if architecture simulator](https://github.com/marmigrace/what-if-architecture-simulator#quick-start)**. Change the budget or availability target and compare two design reviews, offline.
- **[Logikos Nexus](https://github.com/marmigrace/logikos)**. If a payments API loses a field, [which applications need to change](https://github.com/marmigrace/logikos/blob/main/examples/bank-scenario.md)? It's at design stage, with an invented bank as the example.
- **[Visual notes](https://github.com/marmigrace/visual-notes#featured-notes)**. One-page study notes for TOGAF and FinOps, and for PRINCE2, which I'm still studying. Drawn with Gemini, because my handwriting wouldn't have helped anyone.

## Certifications

13 in under a year, from November 2025 to September 2026. I'd call it discipline. The dogs had other words for it.

<!-- certifications:start -->

<p>
  <a href="https://www.credly.com/badges/f48810d3-39f5-4cbc-a8b0-c4ad7ea1bec5"><img src="assets/badges/togaf-applied-practitioner.png" width="72" alt="The Open Group Certified: Applied TOGAF Enterprise Architecture Practitioner, The Open Group, Sep 2026"></a>
  <a href="https://www.credly.com/badges/f086c6a4-2897-464e-8cba-b84d74e2d72a"><img src="assets/badges/togaf-practitioner.png" width="72" alt="TOGAF Enterprise Architecture Practitioner, The Open Group, Sep 2026"></a>
  <a href="https://www.credly.com/badges/9fc54c6c-3fcc-4866-9f17-492f326cb0bd"><img src="assets/badges/togaf-foundation.png" width="72" alt="TOGAF Enterprise Architecture Foundation, The Open Group, Aug 2026"></a>
  <a href="https://learn.microsoft.com/en-us/users/marmigrace/credentials/d2de0215de3f8428"><img src="assets/badges/microsoft-fundamentals.png" width="72" alt="Microsoft Certified: Azure Fundamentals (AZ-900), Microsoft, Nov 2025"></a>
  <a href="https://learn.microsoft.com/en-us/users/marmigrace/credentials/af0f33ea5e2f731e"><img src="assets/badges/microsoft-fundamentals.png" width="72" alt="Microsoft Certified: Azure AI Fundamentals (AI-900), Microsoft, Dec 2025"></a>
  <a href="https://learn.microsoft.com/en-us/users/marmigrace/credentials/1f42cd12b9bd4dcc"><img src="assets/badges/microsoft-fundamentals.png" width="72" alt="Microsoft Certified: Azure Data Fundamentals (DP-900), Microsoft, Dec 2025"></a>
  <a href="https://learn.microsoft.com/en-us/users/marmigrace/credentials/b09865ce7314c46c"><img src="assets/badges/microsoft-fundamentals.png" width="72" alt="Microsoft Certified: Security, Compliance, and Identity Fundamentals (SC-900), Microsoft, Dec 2025"></a>
  <a href="https://verify.skilljar.com/c/rn8qii5tjcgd"><img src="assets/badges/finops-practitioner.png" width="72" alt="FinOps Certified Practitioner, FinOps Foundation, Dec 2025"></a>
  <a href="https://verify.skilljar.com/c/6xxkr8vf9whd"><img src="assets/badges/finops-focus-analyst.png" width="72" alt="FinOps Certified FOCUS Analyst, FinOps Foundation, Jan 2026"></a>
  <a href="https://www.credly.com/badges/80c0d652-1c22-4a4e-871a-d170a6281897"><img src="assets/badges/iso27001-foundation.png" width="72" alt="ISO/IEC 27001:2022 Foundation, PECB, Apr 2026"></a>
  <a href="https://badges.peoplecert.org/Badge/en/2/26077BF9-E715-4343-9D5E-462180AAAE4E"><img src="assets/badges/itil4-foundation.png" width="72" alt="ITIL 4 Foundation Certificate in IT Service Management, PeopleCert, Feb 2026"></a>
  <img src="assets/badges/csm.png" width="72" alt="Certified ScrumMaster (CSM), Scrum Alliance, Jan 2026">
  <a href="https://bcert.me/sdxfyefyk"><img src="assets/badges/cspo.png" width="72" alt="Certified Scrum Product Owner (CSPO), Scrum Alliance, Feb 2026"></a>
</p>

<details>
<summary>All 13 by name, 12 with links to check them</summary>

- [The Open Group Certified: Applied TOGAF Enterprise Architecture Practitioner](https://www.credly.com/badges/f48810d3-39f5-4cbc-a8b0-c4ad7ea1bec5), The Open Group, Sep 2026
- [TOGAF Enterprise Architecture Practitioner](https://www.credly.com/badges/f086c6a4-2897-464e-8cba-b84d74e2d72a), The Open Group, Sep 2026
- [TOGAF Enterprise Architecture Foundation](https://www.credly.com/badges/9fc54c6c-3fcc-4866-9f17-492f326cb0bd), The Open Group, Aug 2026
- [Microsoft Certified: Azure Fundamentals (AZ-900)](https://learn.microsoft.com/en-us/users/marmigrace/credentials/d2de0215de3f8428), Microsoft, Nov 2025
- [Microsoft Certified: Azure AI Fundamentals (AI-900)](https://learn.microsoft.com/en-us/users/marmigrace/credentials/af0f33ea5e2f731e), Microsoft, Dec 2025
- [Microsoft Certified: Azure Data Fundamentals (DP-900)](https://learn.microsoft.com/en-us/users/marmigrace/credentials/1f42cd12b9bd4dcc), Microsoft, Dec 2025
- [Microsoft Certified: Security, Compliance, and Identity Fundamentals (SC-900)](https://learn.microsoft.com/en-us/users/marmigrace/credentials/b09865ce7314c46c), Microsoft, Dec 2025
- [FinOps Certified Practitioner](https://verify.skilljar.com/c/rn8qii5tjcgd), FinOps Foundation, Dec 2025
- [FinOps Certified FOCUS Analyst](https://verify.skilljar.com/c/6xxkr8vf9whd), FinOps Foundation, Jan 2026
- [ISO/IEC 27001:2022 Foundation](https://www.credly.com/badges/80c0d652-1c22-4a4e-871a-d170a6281897), PECB, Apr 2026
- [ITIL 4 Foundation Certificate in IT Service Management](https://badges.peoplecert.org/Badge/en/2/26077BF9-E715-4343-9D5E-462180AAAE4E), PeopleCert, Feb 2026
- Certified ScrumMaster (CSM), Scrum Alliance, Jan 2026 (listed on my professional profile)
- [Certified Scrum Product Owner (CSPO)](https://bcert.me/sdxfyefyk), Scrum Alliance, Feb 2026

</details>

<!-- certifications:end -->

## Who I am underneath

Curious, mostly. I'd rather find out than guess, which explains the logs, the certifications and the evenings spent building checks that tell me I'm wrong.

The rest is Lego, golf lessons (results pending), Newcastle by choice, and two dachshunds who run code review. Their approval process is mostly snacks.

<p align="center">
  <img src="assets/dogs/dogs-log-readers.jpg" width="640" alt="Watercolour illustration of two long-haired dachshunds with a printout that runs off a desk and across the floor: Yuki, cream with red speckles, reads it in small round glasses while Obie, black and tan, sleeps on it. AI-generated with Gemini.">
  <br><sub>Yuki (left) is reading. Obie (right) has read enough. Illustration AI-generated with Gemini.</sub>
</p>

## Get in touch

Say hello on [LinkedIn](https://www.linkedin.com/in/marmirichardson), or open an issue on any of the repositories above. I read them all. You've seen what I'm like with logs.

These are personal projects, built in my own time, usually after the dogs have gone to bed. They don't represent my employer or clients, past or present.

## Contributing

I maintain this page alone. Changes start as an issue, and [AGENTS.md](AGENTS.md) has the steps. To report a security problem, see [SECURITY.md](SECURITY.md).

## Licence

No licence is granted. All rights reserved.
