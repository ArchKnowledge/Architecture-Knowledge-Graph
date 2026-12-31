---
id: DA-ADR-0017
type: decision
title: Select Data Ownership Model
domain: Data Governance
layer:
- business
- information
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.1
created: 2026-12-23
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-28, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/149", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Not all situations were asked; the scores were not judged."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/249", note: "Prepared by an AI assistant. Verdict: good, given on a description. The reviewer saw one small situation with the advice before and after, not the wording of the new question."}
summary: Reusable decision record for choosing between one central data team, a central team with people in the departments, and business teams that own their data products.
aliases:
- Data Operating Model
- Introduce Data Mesh
decision_status: proposed
decided-by:
- '[[Enterprise Architect]]'
supported-by:
- '[[Data Ownership Model Decision Tree]]'
depends-on:
- '[[Data Has an Accountable Owner]]'
decides:
- '[[Governed Analytical Data Platform]]'
---

# Select Data Ownership Model

## Context

An organisation wants to use more data, or its data team cannot keep up. Decision archetype.

## Problem

Who builds and maintains data for others: one central team, the teams that know the data, or something in between?

## Options

1. [[Central Data Team]]
2. [[Central Team with Embedded Specialists]], known as hub and spoke
3. [[Federated Data Ownership]], known as data mesh
4. No data team yet: one or two people do it beside their other work

## Evaluation Criteria

Where requests get stuck; how well the central team knows the data; number of independent teams; skills in those teams; shared rules and platform that exist already.

## Trade-offs

Without a team there is nothing to organise, but everything depends on one or two people. So let a second person know how it works. A central team uses scarce skills well and becomes a bottleneck when demand grows. Placing some of its people in the departments brings knowledge of the data, but those people serve two groups. Teams that own their data know it better, but each needs people, and the whole needs rules to keep fitting together.

## Decision

Pending — per context. The board of the organisation has to support it, because it moves people and budgets.

## Consequences

In all models, each data set has one accountable owner in the business. What changes is who does the work.

## Assumptions

- The choice can differ per business area. Most organisations are somewhere in between.

## Constraints

- Budgets, and how the organisation is structured.

## Related Architecture

- [[Select Data Governance Model]]: who makes the rules for data is a separate choice.
- [[Governed Analytical Data Platform]]
