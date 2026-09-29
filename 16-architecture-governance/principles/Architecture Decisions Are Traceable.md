---
id: DA-PRI-0007
type: principle
title: Architecture Decisions Are Traceable
domain: Architecture Governance
layer:
- cross-layer
status: proposed
quality: draft
confidence: high
epistemic_status: recommendation
publication_tier: open
owner: unassigned
reviewer: unassigned
version: 0.1.0
created: 2026-09-29
updated: 2026-09-29
review_date: 2027-03-29
sources: []
summary: Significant architecture decisions are recorded with their context, options and rationale, and are traceable from source knowledge to implementation.
applies-to:
- '[[Architecture Decision]]'
validated-by:
- '[[Traceability Control]]'
- '[[Decision Approval Control]]'
assessed-by:
- '[[Architecture Decisions Are Recorded]]'
---

# Architecture Decisions Are Traceable

## Statement

Significant architecture decisions shall be recorded with their context, options and rationale, and be traceable along the chain *Source → Knowledge → Decision → Architecture → Implementation*.

## Rationale

Unrecorded decisions are re-debated, silently reversed, or cannot be defended to auditors.

## Implications

- Decisions use the ADR structure (see `00-system/templates/ADR Template.md`).
- Decisions link to the patterns and principles considered and to the architectures they affect.

## Consequences

- Positive: institutional memory, auditable architecture.
- Negative: documentation effort; mitigated by lightweight ADRs.

## Applicability

Decisions that are costly to reverse, cross team boundaries or affect governed data.

## Exceptions

Easily reversible local decisions.

## Related Principles

- [[Decisions Belong to Their Layer]]
