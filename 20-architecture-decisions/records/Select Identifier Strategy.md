---
id: DA-ADR-0022
type: decision
title: Select Identifier Strategy
domain: Data Modeling
layer:
- logical
- physical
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
summary: Reusable decision record for choosing how records are identified, with an existing code, a sequence number, a UUID or a separate public identifier.
aliases:
- Primary Key Strategy
- Key Design
decision_status: proposed
decided-by:
- '[[Data Architect]]'
supported-by:
- '[[Identifier Decision Tree]]'
decides:
- '[[Logical Data Model]]'
---

# Select Identifier Strategy

## Context

A new table, system or interface needs identifiers. Other systems will store them, so changing them later is expensive. Decision archetype.

## Problem

How do we identify records, so that the identifier never has to change?

## Options

1. [[Natural Identifier]]
2. [[Sequence Number]]
3. [[Time-Ordered UUID]]
4. [[Separate Public Identifier]], next to a sequence number

## Evaluation Criteria

Never changes; can be created without asking one place; small and fast; shows outsiders nothing; people can read it.

## Trade-offs

An existing code is readable, but somebody else controls it. A number is small, but comes from one place and can be guessed. A UUID can be made anywhere, but is long.

## Decision

Pending — per context.

## Consequences

Interfaces and other systems will store the chosen identifier.

## Assumptions

- Access is checked for every request, whatever the identifier looks like.

## Constraints

- Law and policy for numbers that are personal data.

## Related Architecture

- [[Logical Data Model]]
- [[Master Data Hub]]: linking records that already have different identifiers is a separate problem.
