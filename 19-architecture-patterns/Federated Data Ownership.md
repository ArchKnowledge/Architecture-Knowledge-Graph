---
id: DA-PAT-0035
type: pattern
title: Federated Data Ownership
domain: Data Governance
layer:
- business
- information
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.1
created: 2026-12-23
updated: 2026-12-31
sources:
  - "Dehghani, Data Mesh Principles and Logical Architecture, 2020, https://martinfowler.com/articles/data-mesh-principles.html"
  - "Bode et al., Towards Avoiding the Data Mess: Industry Insights from Data Mesh Implementations, 2024 version, https://arxiv.org/abs/2302.01713"
  - "Goedegebuure et al., Data Mesh: A Systematic Gray Literature Review, 2024 version, https://arxiv.org/abs/2304.01062"
evidence:
  - {type: source-check, ref: "Dehghani 2020", date: 2026-12-23, note: "Grade C, by the author of the idea. Supports: the four principles, and the split between local decisions and rules for all. Checked by an AI assistant."}
  - {type: source-check, ref: "Bode et al. 2024, section 4", date: 2026-12-23, note: "Grade B, 15 interviews. Supports: shared governance and the shift of responsibility are the hardest parts, and advice to use a steering unit, early results and small teams with time for it. Checked by an AI assistant."}
  - {type: source-check, ref: "Goedegebuure et al. 2024, applicability", date: 2026-12-23, note: "Grade B, a review of articles from practice. Supports: conditions in which it fits, and in which it does not. Checked by an AI assistant."}
  - {type: source-check, ref: "Bode et al. 2024, strategy on quick wins", date: 2026-12-30, note: "Grade B, 15 interviews. Supports: start with small, cheap data products that serve several uses and show a result quickly. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/219", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Business teams own and deliver their own data products, while a central group sets the few rules that all must follow and offers a shared platform.
realizes:
- '[[Data Ownership]]'
depends-on:
- '[[Data Contract]]'
aliases:
- Data Mesh
- Decentralised Data Ownership
- Decentralized Data Ownership
- Domain Ownership
no_example_product: It divides work between people. No product does that.
---

# Federated Data Ownership

## Problem

One central team cannot keep up. It also lacks the knowledge to judge the data of every department.

## Context

Large organisations with many data sources, many users of data, and independent teams per business area.

## Forces

- Speed and knowledge in the teams vs. data that still fits together.

## Solution

Each team owns the data of its business area and offers it as a [[Data Product]]. Some things stay central:

| Decided by each team | Decided for all |
|---|---|
| Content and meaning of its own data | Shared identifiers and definitions that cross teams |
| How its product is built | How a product is described and found |
| Priorities | Minimum quality, access rules and privacy |
| | The platform that all teams use |

A small group with people from the teams decides on the rules for all. The platform checks them automatically where possible.

Start with a few small, cheap data products that several teams will use.

## Architecture

```text
Team A → data product ─┐
Team B → data product ─┼→ users in other teams
Team C → data product ─┘
Shared rules and shared platform below all teams
```

## Advantages

- The people who know the data are responsible for it.
- Teams do not wait for one central team.

## Disadvantages

- Every team needs skills and time for data.
- Part of the work is done several times.

## Risks

- Teams get the responsibility without the people → [[Ownership in Name Only]].
- Each team makes its own rules → [[Data Silos by Design]].
- A team is split up or stops, and nobody looks after its data. Agree beforehand who takes over.

## When to Use

- The central team is a bottleneck, and the teams have the people.

## When Not to Use

- Few data sources or few independent teams.
- Little experience with [[Data Governance]].

## Alternatives

[[Central Data Team]], [[Central Team with Embedded Specialists]]. To give the domains only the decisions, and not the work, see [[Federated Data Governance]].

## Examples

- In a bank, payments, loans and customer service each offer data products. A group of their product owners decides how a customer is identified.

## Open Questions

- Evidence on long-term results is thin. The studies found are interviews and a review of articles from practice.

## Related Decisions

- [[Select Data Ownership Model]]
