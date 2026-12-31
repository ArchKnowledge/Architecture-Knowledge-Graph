---
id: DA-ACR-0002
type: assessment-criterion
title: Business Concepts Are Governed
domain: Semantic Architecture
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/264", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Are key business concepts defined, owned and approved independently of data models?
scoring: ordinal-1-5
maturity_level: 4
assesses:
- '[[Business Concept]]'
part-of:
- '[[Data Architecture Practice Assessment]]'
---

# Business Concepts Are Governed

## Question

Are key business concepts defined, owned and approved independently of data models?

## Criterion

Key concepts have preferred terms, definitions, owners and lifecycle status; models link to them.

## Evidence

Glossary/vocabulary with statuses; sample of model elements with concept links.

## Scoring Mechanism

1 implicit · 2 glossary exists · 3 governed definitions for key concepts · 4 models traced to concepts · 5 traceability validated automatically

## Interpretation

Low scores predict integration and migration problems ([[Implicit Semantics]]).

## Recommended Actions

Introduce [[Terminology Governance]]; apply [[Concept-to-Model Traceability]]; choose formalism via [[Semantic Modeling Approach Decision Tree]].

## Related Maturity Level

Evidences level 4 of the practice maturity scale (see [[Data Architecture Practice Assessment]]).
