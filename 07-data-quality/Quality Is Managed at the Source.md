---
id: DA-PRI-0005
type: principle
title: Quality Is Managed at the Source
domain: Data Quality
layer:
- business
- cross-layer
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
summary: Data quality issues are prevented and corrected as close as possible to where data is created, rather than repaired downstream.
assessed-by:
- '[[Data Quality Rules Are Defined and Measured]]'
---

# Quality Is Managed at the Source

## Statement

Data quality issues shall be prevented and corrected as close as possible to where data is created, rather than repaired downstream.

## Rationale

Downstream repairs multiply (every consumer fixes the same problem differently) and hide root causes.

## Implications

- Quality rules are owned by the producing domain and enforced at entry or at the producer interface ([[Data Contract]]).
- Downstream [[Data Quality Gate|quality gates]] detect and report, and route issues back to the source.

## Consequences

- Positive: single fix, consistent data.
- Negative: sources may be legacy or external systems that cannot be changed; then downstream correction is a documented, temporary exception.

## Applicability

All shared data.

## Exceptions

External data sources beyond organisational control; migration cleansing ([[Data Migration]]) as a one-time activity.

## Related Principles

- [[Data Has an Accountable Owner]]
