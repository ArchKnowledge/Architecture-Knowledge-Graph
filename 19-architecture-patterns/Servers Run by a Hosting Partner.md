---
id: DA-PAT-0116
type: pattern
title: Servers Run by a Hosting Partner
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
version: 0.2.0
created: 2026-12-24
updated: 2026-12-30
sources:
  - "UK Government, Government Cloud First policy, https://www.gov.uk/guidance/government-cloud-first-policy"
  - "UK National Cyber Security Centre, Cloud security shared responsibility model, https://www.ncsc.gov.uk/collection/cloud/understanding-cloud-services/cloud-security-shared-responsibility-model"
  - "GDPR, Article 28, Processor, https://gdpr-info.eu/art-28-gdpr/"
evidence:
  - {type: source-check, ref: "GOV.UK, Government Cloud First policy", date: 2026-12-24, note: "Grade B, a government about its own organisations. Supports: private or shared environments are acceptable in specific cases where the public cloud is not possible. Checked by an AI assistant."}
  - {type: source-check, ref: "NCSC, Shared responsibility model", date: 2026-12-24, note: "Grade B, a government agency. Supports: with each form of outsourcing, supplier and customer share the responsibility for security; write down who does what. Checked by an AI assistant."}
  - {type: source-check, ref: "GDPR, Article 28", date: 2026-12-30, note: "Grade A, read in an unofficial copy. Supports: a contract is required with whoever processes personal data for you, and it covers deleting or returning the data. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/227", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Let a hosting company run servers that are only for you, in its own building.
realizes:
- '[[Data Platform]]'
aliases:
- Managed Hosting
- Hosted Private Cloud
no_example_product: It is a choice of place or supplier. Naming one would be advertising.
---

# Servers Run by a Hosting Partner

## Problem

The application cannot go to a public cloud, or is cheaper on fixed servers, and you have nobody to run servers.

## Context

A steady load, or a rule that asks for equipment of your own in a known place.

## Forces

- Known costs and place vs. a contract that is less flexible.

## Solution

Choose a partner that runs the servers, network and backups. Write down who does updates, how fast a failure is solved, and how you get everything back at the end. In the EU, a contract about personal data is required when there is any on the servers. It also says that the partner deletes or returns that data at the end. Test restoring a backup together, every year. Keep the description of the environment yourself.

## Architecture

```text
your part: application, data, rights
partner: servers only for you, network, backups, building
```

## Advantages

- No building or night shift of your own.
- The costs are known beforehand.

## Disadvantages

- Growing takes days or weeks.
- Fewer ready-made services than in a public cloud.

## Risks

- You depend on one, often smaller, company.

## When to Use

- The public cloud is not possible or clearly more expensive, and you cannot run servers yourself.

## When Not to Use

- The load goes up and down a lot, and nothing forbids the public cloud → [[Public Cloud with Managed Services]].

## Alternatives

[[Own Data Centre]]; [[Public Cloud with Managed Services]].

## Examples

- A housing association has its administration run by a regional company, on servers of its own.

## Related Decisions

- [[Select Cloud or Own Data Centre]]
