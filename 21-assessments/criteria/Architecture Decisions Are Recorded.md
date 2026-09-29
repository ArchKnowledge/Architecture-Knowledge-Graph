---
id: DA-ACR-0004
type: assessment-criterion
title: Architecture Decisions Are Recorded
domain: Architecture Governance
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
publication_tier: professional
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
summary: Are significant architecture decisions recorded with context, options and rationale, and approved by the right role?
scoring: ordinal-1-5
maturity_level: 4
assesses:
- '[[Architecture Decision]]'
part-of:
- '[[Data Architecture Practice Assessment]]'
---

# Architecture Decisions Are Recorded

## Question

Are significant architecture decisions recorded with context, options and rationale, and approved by the right role?

## Criterion

ADRs exist for significant decisions, are approved per decision rights, and are linked to affected architecture.

## Evidence

ADR repository; approval records; links from architecture to ADRs.

## Scoring Mechanism

1 none · 2 ad hoc · 3 ADRs for most significant decisions · 4 approved and linked · 5 decisions validated against implementations

## Interpretation

Low scores mean decisions will be re-debated or silently reversed.

## Recommended Actions

Use the ADR template; implement [[Decision Approval Control]] and [[Traceability Control]].

## Related Maturity Level

Evidences level 4 of the practice maturity scale (see [[Data Architecture Practice Assessment]]).
