---
id: DA-PRI-0003
type: principle
title: Decisions Belong to Their Layer
domain: Architecture
layer:
- cross-layer
status: proposed
quality: draft
confidence: medium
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
summary: Each architecture decision is taken at the layer where it belongs, by the role with decision rights for that layer, and lower layers do not silently override higher-layer decisions.
applies-to:
- '[[Architecture Decision]]'
assessed-by:
- '[[Architecture Layers Are Separated]]'
---

# Decisions Belong to Their Layer

## Statement

Each architecture decision shall be taken at the [[Architecture Layer|layer]] where it belongs, by the role with decision rights for that layer; lower layers shall not silently override decisions of higher layers.

## Rationale

Mixing layers produces technology lock-in of meaning (e.g. semantics defined by a database product) and untraceable decisions.

## Implications

- Decision records state their layer (`layer` metadata).
- A physical design that cannot honour an information-level requirement is escalated, not worked around ([[Architecture Change Process]]).

## Consequences

- Positive: clean traceability, replaceable technology.
- Negative: more explicit hand-offs between roles.

## Applicability

All architecture work covered by this knowledge base.

## Exceptions

Small solutions where one person holds all roles still record the layer, but may combine approval steps.

## Related Principles

- [[Technology-Neutral Architecture First]]
- [[Meaning Before Representation]]
