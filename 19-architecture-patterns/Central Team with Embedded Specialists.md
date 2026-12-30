---
id: DA-PAT-0124
type: pattern
title: Central Team with Embedded Specialists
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
version: 0.2.0
created: 2026-12-28
updated: 2026-12-30
sources:
  - "Grossman & Siegel, Organizational Models for Big Data and Analytics, Journal of Organization Design 3(1), 2014, pp. 20-25, https://doi.org/10.7146/jod.9799"
  - "Microsoft, Fabric adoption roadmap: Center of Excellence, Power BI documentation, https://learn.microsoft.com/en-us/power-bi/guidance/fabric-adoption-roadmap-center-of-excellence"
  - "Microsoft, Fabric adoption roadmap: Content ownership and management, https://learn.microsoft.com/en-us/power-bi/guidance/fabric-adoption-roadmap-content-ownership-and-management"
evidence:
  - {type: source-check, ref: "Grossman & Siegel 2014, Location of the analytics function", date: 2026-12-28, note: "Grade B. Supports: three models, of which the hybrid keeps a critical mass of specialists in a central unit and spreads the others over the organisation; a central unit may be far from the business; none of the three is perfect. About data scientists, not about all data work. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Center of Excellence, unified COE", date: 2026-12-28, note: "Grade C. Supports: one central team with members dedicated to a business unit understands its needs better, and those members answer to other people than those whom they serve. No archived copy saved yet. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Fabric adoption roadmap: Content ownership and management, ownership transfers", date: 2026-12-30, note: "Grade C, a supplier. Supports: work can move from a department to the central team and the other way round, with an agreed way to do that. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/219", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: One central team builds and maintains the shared data, while some of its people work in the departments and learn to know the data there.
aliases:
- Hub-and-Spoke Data Team
- Hybrid Data Team
realizes:
- '[[Data Ownership]]'
no_example_product: It divides work between people. No product does that.
---

# Central Team with Embedded Specialists

## Problem

A central team can keep up with the requests, but does not know the data of the departments well enough. The departments have nobody who can build with data.

## Context

Organisations that are too large for one team that knows everything, and in which the departments cannot do the work themselves.

## Forces

- Specialists together, who learn from each other, vs. specialists close to the business.

## Solution

Keep one central team with one way of working. Give some of its people a fixed department. They work there most of the time, build for that department, and bring what they learn back to the team. The central team keeps the platform, the shared data and the rules. Agree when work moves to the department for good, for example once it has people who can maintain it. Each data set still has an owner in the business ([[Data Has an Accountable Owner]]).

## Architecture

```text
Central team: platform, shared data, rules
   ├─ specialist in department A
   ├─ specialist in department B
   └─ specialist in department C
```

## Advantages

- The team learns to know the data and the questions of the departments.
- One way of working remains, and scarce skills stay in one team.

## Disadvantages

- The specialists serve two groups: their own team and the department.
- A department with one specialist depends on that person. Have a second person who knows the department, for holidays and departures.

## Risks

- The department and the central team want different things first. Agree beforehand who decides.
- A specialist drifts away from the shared rules → [[Data Silos by Design]].

## When to Use

- Results are wrong or unusable because the central team lacks knowledge of the data.
- As a step towards [[Federated Data Ownership]], while departments do not have their own people yet.

## When Not to Use

- One small team already knows all the data → [[Central Data Team]].
- The departments have people and time to build and maintain data → [[Federated Data Ownership]].

## Alternatives

[[Central Data Team]], [[Federated Data Ownership]].

## Examples

- A hospital group has a data team of twelve. Four of them each work three days a week in a clinic.

## Related Decisions

- [[Select Data Ownership Model]]
