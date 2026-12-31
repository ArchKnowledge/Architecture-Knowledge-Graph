---
id: DA-REQ-0001
type: requirement
title: Policy State Is Reproducible As Known At Any Past Date
domain: Examples & Case Studies
status: proposed
quality: draft
confidence: medium
epistemic_status: hypothesis
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.1
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/262", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: 'Fictitious example requirement: the policy administration must reproduce any policy as it was valid on a date and as it was recorded at another date.'
constrained-by:
- '[[Historical Requirements Are Explicit]]'
addressed-by:
- '[[Bitemporal Data Model]]'
---

# Policy State Is Reproducible As Known At Any Past Date

## Requirement

**Fictitious, for illustration.** For every policy, the system shall reproduce its state as valid on any date V as it was known on any date T (any combination of the two dates, also when T is before V), for at least seven years.

## Rationale

Backdated premium corrections are frequent; regulators may ask how an invoice was computed at the time.

## Acceptance Criteria

- A query "policy P, valid on V, as known at T" returns the recorded values.
- Correcting a past value does not change the result of queries with T before the correction.
