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
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-30
sources:
  - "Fowler, Bounded Context, 2014, https://martinfowler.com/bliki/BoundedContext.html"
evidence:
  - {type: source-check, ref: "Fowler, Bounded Context", date: 2026-12-30, note: "Grade C, an expert. Supports: parts of a large organisation use the same word in different ways, and one model for everything is not feasible. It does not say that meaning has to be governed first. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/231", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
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
- One word may have several meanings. Do not force departments to agree on one, but write down each meaning and where it holds; see [[Bounded Context]].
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
