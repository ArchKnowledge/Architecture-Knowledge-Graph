---
id: DA-PRI-0010
type: principle
title: Historical Requirements Are Explicit
domain: Data Lifecycle
layer:
- business
- information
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
summary: Requirements for history — which data, which time dimensions, which reconstruction questions and retention — are stated explicitly at the information layer before a history mechanism is chosen.
applies-to:
- '[[Temporal Data Management]]'
- '[[Data Lifecycle]]'
supports:
- '[[Database History Pattern Decision Tree]]'
assessed-by:
- '[[History Requirements Are Specified]]'
---

# Historical Requirements Are Explicit

## Statement

Requirements for history — which data, which time dimensions (valid time, transaction time), which reconstruction questions and which retention — shall be stated explicitly at the information layer before a history mechanism is chosen.

## Rationale

History mechanisms are expensive to change after go-live. Choosing [[System-Versioned History Table|system versioning]] when the business needs valid-time corrections — or vice versa — is a common and costly mistake.

## Implications

- Information models annotate history requirements per entity/attribute.
- The mechanism is selected with [[Database History Pattern Decision Tree]].

## Consequences

- Positive: right-sized history, fewer rebuilds.
- Negative: requires business stakeholders to answer temporal questions they rarely consider.

## Applicability

Operational and analytical data subject to audit, correction or regulatory reconstruction.

## Exceptions

Data without any history requirement is explicitly marked as "current-state only".

## Related Principles

- [[Decisions Belong to Their Layer]]
