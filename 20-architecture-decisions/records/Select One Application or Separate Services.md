---
id: DA-ADR-0038
type: decision
title: Select One Application or Separate Services
domain: Architecture
layer:
- logical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-24
updated: 2026-12-24
sources: []
evidence: []
summary: Reusable decision record for choosing between one application, one part split off, and separate services per domain.
aliases:
- Monolith or Microservices
- Microservices Decision
decision_status: proposed
decided-by:
- '[[Solution Architect]]'
supported-by:
- '[[Application Division Decision Tree]]'
decides:
- '[[Bounded Context]]'
---

# Select One Application or Separate Services

## Context

An application is new, or has grown so large that people consider dividing it. Decision archetype.

## Problem

Do we build and release this as one application, or as separate services?

## Options

1. [[One Application with Modules]]
2. [[One Part as a Separate Service]]
3. [[Separate Services per Domain]]

You can go from 1 to 2 to 3, one part at a time. Going back is possible too, but costs more. Not an option: [[Services That Must Be Released Together]].

## Evaluation Criteria

Teams can release on their own; parts can grow apart; simple to run; easy to move a border; data stays consistent.

## Trade-offs

Services solve a problem of organisation, namely teams that wait for each other. They cost technical simplicity. Without that problem, only the costs remain.

## Decision

Pending — per application. Count first how often a team waited for another team in the past three months. The [[Solution Architect]] decides, together with the teams that will run it.

## Consequences

- In every option, the borders follow the business, and each table has one owner.
- With services, the choices about messages, versions and shared data come up at once.

## Assumptions

- The teams can stay responsible for what they release.

## Constraints

- The number of teams, their skills, and what the platform offers.

## Related Architecture

- [[Bounded Context]]: how to find the borders.
- [[Select Interaction Style Between Systems]]
- [[Select Data Migration Approach]]: when a part takes its data along.

## Open Questions

- Most published experience comes from large software companies and from consultants. Research that compares both forms in ordinary organisations has not been looked up yet.
