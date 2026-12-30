---
id: DA-PRI-0004
type: principle
title: Technology-Neutral Architecture First
domain: Architecture
layer:
- conceptual
- semantic
- information
- logical
status: proposed
quality: draft
confidence: high
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-30
sources:
  - "Hohpe, Don't get locked up into avoiding lock-in, 2019, https://martinfowler.com/articles/oss-lockin.html"
evidence:
  - {type: source-check, ref: "Hohpe, Don't get locked up into avoiding lock-in", date: 2026-12-30, note: "Grade C, an expert. Supports: some lock-in cannot be avoided, and it is acceptable when the return is good enough. It does not ask for neutral designs first. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/231", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Architecture is expressed in technology-neutral concepts and patterns first; technology-specific choices reference and realize them.
supports:
- '[[Decisions Belong to Their Layer]]'
---

# Technology-Neutral Architecture First

## Statement

Architecture shall be expressed in technology-neutral concepts and patterns first; technology-specific choices shall reference and realize them.

## Rationale

Technologies change faster than business meaning and architectural intent. Neutral architecture survives product replacement and allows fair comparison of alternatives.

## Implications

- Every [[SQL Server Temporal Tables|technology object]] links to the generic concept or pattern it implements.
- Being tied to a product is acceptable when it is a conscious choice that gives enough in return. Avoiding every tie costs money too.
- Requirements are stated as capabilities before product selection; see [[Select Build or Buy]].

## Consequences

- Positive: portability, clearer evaluation of products.
- Negative: an extra abstraction step; risk of "neutral" designs that ignore real platform constraints.

## Applicability

Conceptual through logical layers; platform capability models.

## Exceptions

When a technology is a hard constraint (e.g. mandated by enterprise standard), record it as a constraint in the relevant [[Architecture Decision]].

## Related Principles

- [[Decisions Belong to Their Layer]]
