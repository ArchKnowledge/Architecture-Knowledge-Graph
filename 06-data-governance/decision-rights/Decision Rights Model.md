---
id: DA-GOV-0002
type: governance
title: Decision Rights Model
domain: Architecture Governance
layer:
- cross-layer
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/266", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Defines the governance decision hierarchy — semantic, information model, data architecture, technical/formal governance — and the decision rights, approvers and evidence per level.
part-of:
- '[[Architecture Governance Model]]'
realizes:
- '[[Decisions Belong to Their Layer]]'
---

# Decision Rights Model

## Purpose

Make explicit **who may decide what at which layer**, so that meaning, representation, realization and implementation are decided by the right roles and in the right order.

## Scope

All architecture and data decisions; applies equally to knowledge objects in this repository.

## Governance Decision Hierarchy

```text
SEMANTIC GOVERNANCE              defines meaning
        ▼
INFORMATION MODEL GOVERNANCE     defines representation in an information model
        ▼
DATA ARCHITECTURE GOVERNANCE     defines architectural realization
        ▼
TECHNICAL / FORMAL GOVERNANCE    defines implementation
        ▼
IMPLEMENTATION
```

A lower level may not change a decision of a higher level. If it cannot comply, it escalates through the [[Architecture Change Process]].

Machine-readable in `00-system/governance/decision-rights.yaml`: the levels an object needs are derived from its layers, and an approval must contain one decision per level ([[Separate Decision per Governance Level]]).

## Decision Rights per Level

| Level | Layers | Decides | Proposes | Approves | Consulted | Evidence required |
|---|---|---|---|---|---|---|
| Semantic | business, conceptual, semantic | definitions, identity criteria, specialization, equivalence, preferred terms | [[Semantic Architect]], [[Data Steward]] | [[Data Owner]] | [[Domain Expert]], [[Ontology Engineer]] | definition per [[Terminology Governance]], source/rationale, impact on existing concepts |
| Information model | information | classes/entities, attributes, cardinalities, information-level history and quality requirements | [[Information Architect]] | [[Information Architect]] (lead) with [[Data Owner]] sign-off for governed concepts | [[Semantic Architect]], [[Data Steward]] | [[Concept-to-Model Traceability]] links, validation report |
| Data architecture | logical, cross-system | paradigms, authoritative sources, integration style, history mechanism, MDM style | [[Data Architect]] | [[Architecture Board]] (above threshold) or [[Data Architect]] (below) | [[Solution Architect]], [[Security Architect]], [[Privacy Specialist]] | ADR, option analysis, principle compliance |
| Technical / formal | physical, technical | data types, partitioning, products, pipelines, naming conformance | [[Solution Architect]], [[Platform Architect]] | [[Platform Architect]] / technical design authority | [[Data Custodian]], [[Security Architect]] | design review, automated checks ([[Model Validation Control]], [[Naming Standard Control]]) |

Nobody approves their own proposal ([[Separation of Duties in Approval]]). When the same role proposes and approves, these are two different people.

"Threshold" (e.g. cross-domain impact, regulatory impact, cost) is organisation-specific and must be set by the [[Enterprise Architect]].

## Escalation

Conflicts between levels escalate upward; conflicts between domains at the same level escalate to the [[Architecture Board]]. Contradictions are flagged and recorded, never silently resolved.

## Human Decision Rights

Automated tools and LLM assistants have **no** decision rights. They may propose, classify, link and validate; approval is always by a human role ([[Knowledge Repository Governance]]).
