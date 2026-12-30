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
version: 0.2.0
created: 2026-12-24
updated: 2026-12-30
sources:
  - "Martin Fowler, Microservice Prerequisites, https://martinfowler.com/bliki/MicroservicePrerequisites.html"
evidence:
  - {type: source-check, ref: "Martin Fowler, Microservice Prerequisites", date: 2026-12-30, note: "Grade C, an expert's opinion. Supports: quick setup of servers, basic monitoring and quick releases must be in place before you use services. That automated releases may already end the waiting is our own reasoning. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/189", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes."}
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

You can go from 1 to 2 to 3, one part at a time. Automate the releases of the one application before the first step, because that may already end the waiting. Going back is possible too, but costs more. Not an option: [[Services That Must Be Released Together]].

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
