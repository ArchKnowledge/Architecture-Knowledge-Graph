---
id: DA-PRI-0002
type: principle
title: Meaning Before Representation
domain: Semantic Architecture
layer:
- semantic
- information
status: proposed
quality: draft
confidence: medium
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
summary: The meaning of a concept is defined and governed before, and independently of, its representation in information and data models.
applies-to:
- '[[Information Model]]'
assessed-by:
- '[[Business Concepts Are Governed]]'
---

# Meaning Before Representation

## Statement

The meaning of a concept shall be defined and governed before, and independently of, its representation in information and data models.

## Rationale

When meaning is only implicit in models, code or column names, every consumer reinterprets it. Integration, migration and analytics then fail on semantic mismatch rather than on technology.

## Implications

- A governed [[Business Concept]] exists (at least `proposed`) before an entity representing it is approved.
- Model elements link to concepts ([[Concept-to-Model Traceability]]).
- Changing a definition is a semantic governance decision, not a model change ([[Decision Rights Model]]).

## Consequences

- Positive: stable meaning across systems; cheaper integration and migration.
- Negative: upfront effort; risk of analysis paralysis if applied dogmatically to low-value data.

## Applicability

Shared, integrated and regulated data; master and reference data.

## Exceptions

Local, single-application data without sharing ambitions. Prototypes, provided concepts are backfilled before production.

## Related Principles

- [[Decisions Belong to Their Layer]]
