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
confidence: medium
epistemic_status: common-practice
maturity: 2
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.1
created: 2026-09-29
updated: 2026-12-24
review_cycle: biennial
review_date: 2027-10-18
sources:
  - "UK Government, The Government Data Quality Framework, 2020, https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework"
evidence:
  - {type: source-check, ref: "UK Government 2020, the data lifecycle", date: 2026-12-23, note: "Grade B. Supports: the stages that data goes through, from collection to archiving or destruction. Its stages are plan, collect, prepare, use, share, and archive or destroy, and it calls them an illustration, not a rule. Does not cover the rules for each transition. Checked by an AI assistant."}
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
- **Archiving**: when does data move to cheaper, less accessible storage, and can it still be queried? → [[Select Retention and Archiving Approach]].
- **Disposal**: deletion, anonymisation or pseudonymisation; proving it happened.

Retention *obligations* and deletion *obligations* can conflict (e.g. audit history vs. right to erasure). Such conflicts must be flagged and decided by the [[Data Owner]] with the [[Privacy Specialist]], not silently resolved in design.

## Distinctions

- Data lifecycle vs **knowledge lifecycle**: the [[Governance Lifecycle]] governs knowledge objects and architecture artifacts, not business data.

## Examples

- Claims data: active use 2 years, archive 5 years, anonymise afterwards unless under litigation hold.
