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
version: 0.1.0
created: 2026-12-23
updated: 2026-12-23
review_cycle: semiannual
review_date: 2027-03-22
sources: []
evidence: []
summary: Reusable decision record for choosing between one central data team and business teams that own their data products.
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

Who builds and maintains data for others: one central team, or the teams that know the data?

## Options

1. [[Central Data Team]]
2. [[Federated Data Ownership]], known as data mesh

## Evaluation Criteria

Where requests get stuck; number of independent teams; skills in those teams; shared rules and platform that exist already.

## Trade-offs

A central team uses scarce skills well and becomes a bottleneck when demand grows. Teams that own their data know it better, but each needs people, and the whole needs rules to keep fitting together.

## Decision

Pending — per context. The board of the organisation has to support it, because it moves people and budgets.

## Consequences

In both models, each data set has one accountable owner in the business. What changes is who does the work.

## Assumptions

- The choice can differ per business area. Most organisations are somewhere in between.

## Constraints

- Budgets, and how the organisation is structured.

## Related Architecture

- [[Governed Analytical Data Platform]]
