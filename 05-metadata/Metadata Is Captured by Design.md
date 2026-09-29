---
id: DA-PRI-0006
type: principle
title: Metadata Is Captured by Design
domain: Metadata Management
layer:
- cross-layer
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
publication_tier: open
owner: unassigned
reviewer: unassigned
version: 0.1.0
created: 2026-09-29
updated: 2026-09-29
review_date: 2027-03-29
sources: []
summary: Metadata is produced as part of designing and delivering data assets, preferably automatically, rather than documented afterwards.
applies-to:
- '[[Metadata]]'
validated-by:
- '[[Mandatory Metadata Control]]'
assessed-by:
- '[[Metadata Is Captured and Maintained]]'
---

# Metadata Is Captured by Design

## Statement

Metadata shall be produced as part of designing and delivering data assets — preferably automatically — rather than documented afterwards.

## Rationale

Metadata documented afterwards is incomplete and quickly outdated. Metadata created in the delivery flow is current by construction.

## Implications

- Definition of Done for data assets includes mandatory metadata ([[Mandatory Metadata Control]]).
- Technical and lineage metadata are harvested from tools ([[Metadata Harvesting]]); business metadata is captured in the modeling workflow.

## Consequences

- Positive: current catalog, reliable lineage.
- Negative: tooling investment; requires metadata standards.

## Applicability

All governed data assets.

## Exceptions

Legacy assets are catalogued incrementally, prioritised by use and risk.

## Related Principles

- [[Governance Is Embedded in Delivery]]
