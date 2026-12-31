---
id: DA-TPL-0002
type: template
title: Governance RACI Matrix
domain: Architecture Governance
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
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/264", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: RACI template mapping governance decisions per layer to the roles defined in this knowledge base.
schema_ref: role.schema.yaml
derived-from:
- '[[Decision Rights Model]]'
- '[[Governance Roles]]'
---

# Governance RACI Matrix

## Purpose

Tailor the [[Decision Rights Model]] to an organisation as a Responsible / Accountable / Consulted / Informed matrix.

## Template

| Decision (layer) | [[Data Owner]] | [[Data Steward]] | [[Semantic Architect]] | [[Information Architect]] | [[Data Architect]] | [[Solution Architect]] | [[Platform Architect]] | [[Architecture Board]] |
|---|---|---|---|---|---|---|---|---|
| Concept definition (semantic) | A | R | C | I | I | I | – | – |
| Information model change (information) | C | C | C | A/R | C | I | – | – |
| History mechanism (data architecture) | I | I | – | C | A/R | C | C | (A above threshold) |
| Integration style (data architecture) | I | – | – | – | A | R | C | (A above threshold) |
| Physical design (technical) | – | – | – | – | C | R | A | – |
| Principle exception | C | – | C | C | C | C | C | A |

Default values follow the [[Decision Rights Model]]; adjust per organisation and record deviations as governance decisions.

## Usage Guidance

Exactly one A per row. For history and integration, the A goes to the [[Architecture Board]] when the decision is above the threshold. Otherwise it stays with the [[Data Architect]]. If the A is unclear, the decision right is missing — escalate to the [[Enterprise Architect]].
