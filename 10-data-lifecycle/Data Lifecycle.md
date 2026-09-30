---
id: DA-CON-0023
type: concept
title: Data Lifecycle
domain: Data Lifecycle
layer:
- business
- cross-layer
status: proposed
quality: draft
confidence: high
epistemic_status: common-practice
maturity: 2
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
definition: The sequence of stages data passes through — creation or acquisition, storage, use, change, sharing, archiving and disposal — together with the rules governing each transition.
governed-by:
- '[[Data Governance]]'
constrained-by:
- '[[GDPR]]'
- '[[Historical Requirements Are Explicit]]'
---

# Data Lifecycle

## Definition

The Data Lifecycle is the sequence of stages data passes through — creation or acquisition, storage, use, change, sharing, archiving and disposal — together with the rules governing each transition.

## Explanation

Architecturally relevant lifecycle decisions:

- **Change**: is history kept, and which kind? → [[Temporal Data Management]].
- **Retention**: how long must data be kept (legal, business), and how long may it be kept (privacy: storage limitation under [[GDPR]])?
- **Archiving**: when does data move to cheaper, less accessible storage, and can it still be queried?
- **Disposal**: deletion, anonymisation or pseudonymisation; proving it happened.

Retention *obligations* and deletion *obligations* can conflict (e.g. audit history vs. right to erasure). Such conflicts must be flagged and decided by the [[Data Owner]] with the [[Privacy Specialist]], not silently resolved in design.

## Distinctions

- Data lifecycle vs **knowledge lifecycle**: the [[Governance Lifecycle]] governs knowledge objects and architecture artifacts, not business data.

## Examples

- Claims data: active use 2 years, archive 5 years, anonymise afterwards unless under litigation hold.
