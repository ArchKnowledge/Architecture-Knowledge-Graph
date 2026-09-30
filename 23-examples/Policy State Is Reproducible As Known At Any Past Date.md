---
id: DA-REQ-0001
type: requirement
title: Policy State Is Reproducible As Known At Any Past Date
domain: Examples & Case Studies
status: proposed
quality: draft
confidence: medium
epistemic_status: hypothesis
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
summary: 'Fictitious example requirement: the policy administration must reproduce any policy as it was valid on a date and as it was recorded at another date.'
constrained-by:
- '[[Historical Requirements Are Explicit]]'
addressed-by:
- '[[Bitemporal Data Model]]'
---

# Policy State Is Reproducible As Known At Any Past Date

## Requirement

**Fictitious, for illustration.** For every policy, the system shall reproduce its state as valid on any date V as it was known on any date T (T ≥ V or T < V), for at least seven years.

## Rationale

Backdated premium corrections are frequent; regulators may ask how an invoice was computed at the time.

## Acceptance Criteria

- A query "policy P, valid on V, as known at T" returns the recorded values.
- Correcting a past value does not change the result of queries with T before the correction.
