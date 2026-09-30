---
id: DA-PRI-0008
type: principle
title: Each Data Element Has an Authoritative Source
domain: Architecture
layer:
- conceptual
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
summary: For every shared data element, exactly one authoritative source is designated; other copies are derived and traceable to it.
aliases:
- Single Authoritative Source
applies-to:
- '[[Master Data]]'
- '[[Reference Data]]'
- '[[Data Integration]]'
assessed-by:
- '[[Authoritative Sources Are Designated]]'
---

# Each Data Element Has an Authoritative Source

## Statement

For every shared data element, exactly one authoritative source shall be designated; other copies are derived and traceable to it.

## Rationale

Multiple uncoordinated sources of the same fact produce contradictory answers and unresolvable reconciliation disputes.

## Implications

- Authoritative source is recorded as metadata per data element or data set.
- Copies are read-only derivations with [[Data Lineage|lineage]].
- Where several systems legitimately create the same entity, a [[Master Data Hub]] defines authority per attribute.

## Consequences

- Positive: defensible answers, simpler integration.
- Negative: may require re-platforming data entry.

## Applicability

Shared master, reference and key transactional data.

## Exceptions

Transitional states during [[Data Migration]], explicitly time-boxed.

## Related Principles

- [[Data Has an Accountable Owner]]
