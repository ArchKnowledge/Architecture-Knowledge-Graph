---
id: DA-PAT-0115
type: pattern
title: Public Cloud with Managed Services
domain: Data Platforms
layer:
- logical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-12-24
updated: 2026-12-30
sources:
  - "UK Government, Use cloud first, last updated 17 December 2026, https://www.gov.uk/guidance/use-cloud-first"
  - "UK National Cyber Security Centre, Cloud security shared responsibility model, https://www.ncsc.gov.uk/collection/cloud/understanding-cloud-services/cloud-security-shared-responsibility-model"
  - "European Commission, Data Act explained, https://digital-strategy.ec.europa.eu/en/factpages/data-act-explained"
  - "Regulation (EU) 2023/2854 (Data Act), https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:L_202302854"
  - "Google Cloud, Create, edit, or delete budgets and budget alerts, https://cloud.google.com/billing/docs/how-to/budgets"
evidence:
  - {type: source-check, ref: "GOV.UK, Use cloud first", date: 2026-12-24, note: "Grade B, a government about its own organisations. Supports: nothing to buy beforehand, pay for what you use, and managed services bring updates and protection that are hard to reach in a data centre of your own. Checked by an AI assistant."}
  - {type: source-check, ref: "NCSC, Shared responsibility model", date: 2026-12-24, note: "Grade B, a government agency. Supports: security is a shared task; the more the supplier manages, the smaller your own part, but it never becomes zero. Checked by an AI assistant."}
  - {type: source-check, ref: "European Commission, Data Act explained, chapter VI", date: 2026-12-24, note: "Grade B. Supports: in the EU, the Data Act sets minimum requirements for cloud suppliers so that customers can switch. Checked by an AI assistant."}
  - {type: source-check, ref: "Data Act, articles 25, 29, 31 and 34", date: 2026-12-30, note: "Grade A for the EU. Supports: a contract has to allow switching, in principle within 30 days after the notice period, no switching charges from 12 January 2027 and only the costs of the switch before that, and exceptions for services built for one customer and for using two suppliers side by side. Checked by an AI assistant."}
  - {type: source-check, ref: "Google Cloud, budgets and budget alerts", date: 2026-12-30, note: "Grade A for this supplier. Supports: a budget with only alerts does not stop use or costs; a real limit exists for some services. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/227", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Run the application at a large cloud supplier, and let that supplier manage as much as possible.
realizes:
- '[[Data Platform]]'
aliases:
- Public Cloud
- Cloud Hosting
no_example_product: It is a choice of place or supplier. Naming one would be advertising.
---

# Public Cloud with Managed Services

## Problem

A team spends more time on servers, updates and backups than on the application itself.

## Context

An application without a reason to stay in the building, and a load that is unknown or goes up and down.

## Forces

- Less work and room to grow vs. a bill that grows along, and a supplier that is hard to leave.

## Solution

Use services that the supplier manages, such as a database and a queue, instead of renting servers and doing everything yourself. Describe the whole environment in files, so that you can build it again. Set a budget with a warning on the costs, and check whether it also stops anything, because often it only sends a message. Write down what leaving would take, and decide which parts may depend on this supplier. Choose the region where the data may be.

## Architecture

```text
your part: application, rights, settings, data
supplier: database, queue, servers, building, power
```

## Advantages

- Start within a day, and grow or shrink with the load.
- Updates and repairs of the base are done for you.

## Disadvantages

- With a steady, heavy load, it can cost more than servers of your own.
- Some services exist at one supplier only.
- Leaving takes work. In the EU, a supplier may not charge for the switch itself from 12 January 2027, and that includes moving your data out. Your own work to adapt the application stays, and so do normal fees and a penalty for ending a contract early.

## Risks

- A wrong setting makes data public. That part stays your own task.
- Nobody watches the bill.

## When to Use

- No written rule or physical reason against it, and no calculation that shows another option is clearly cheaper.

## When Not to Use

- A machine needs an answer within milliseconds, or a rule forbids it → [[Own Data Centre]] or [[Servers Run by a Hosting Partner]].

## Alternatives

[[Servers Run by a Hosting Partner]].

## Examples

- A ticket shop pays for ten times as many servers on one day a year, and not on the other days.

## Related Decisions

- [[Select Cloud or Own Data Centre]]
