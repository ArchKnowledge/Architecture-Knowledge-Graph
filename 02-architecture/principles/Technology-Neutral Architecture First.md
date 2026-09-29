---
id: DA-PRI-0004
type: principle
title: Technology-Neutral Architecture First
domain: Architecture
layer:
- conceptual
- semantic
- information
- logical
status: proposed
quality: draft
confidence: high
epistemic_status: recommendation
publication_tier: community
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-09-29
updated: 2026-09-29
review_cycle: semiannual
review_date: 2027-03-29
sources: []
evidence: []
summary: Architecture is expressed in technology-neutral concepts and patterns first; technology-specific choices reference and realize them.
supports:
- '[[Decisions Belong to Their Layer]]'
---

# Technology-Neutral Architecture First

## Statement

Architecture shall be expressed in technology-neutral concepts and patterns first; technology-specific choices shall reference and realize them.

## Rationale

Technologies change faster than business meaning and architectural intent. Neutral architecture survives product replacement and allows fair comparison of alternatives.

## Implications

- Every [[SQL Server Temporal Tables|technology object]] links to the generic concept or pattern it implements.
- Requirements are stated as capabilities before product selection.

## Consequences

- Positive: portability, clearer evaluation of products.
- Negative: an extra abstraction step; risk of "neutral" designs that ignore real platform constraints.

## Applicability

Conceptual through logical layers; platform capability models.

## Exceptions

When a technology is a hard constraint (e.g. mandated by enterprise standard), record it as a constraint in the relevant [[Architecture Decision]].

## Related Principles

- [[Decisions Belong to Their Layer]]
