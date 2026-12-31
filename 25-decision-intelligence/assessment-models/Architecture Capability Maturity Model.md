---
id: DA-ASM-0003
type: assessment
title: Architecture Capability Maturity Model
domain: Decision Intelligence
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
summary: Five-level maturity model - fragmented, documented, structured, governed, executable - applied to an organisation's architecture capabilities, mirroring the maturity model of this knowledge base.
levels:
- level: 1
  name: Fragmented
  description: The capability exists informally; knowledge is in people and scattered documents.
- level: 2
  name: Documented
  description: The capability is described; artifacts exist but are not connected.
- level: 3
  name: Structured
  description: Artifacts are structured objects with explicit relationships (models, decisions, rules).
- level: 4
  name: Governed
  description: Ownership, decision rights, lifecycle and evidence are managed; changes are approved and auditable.
- level: 5
  name: Executable
  description: Knowledge drives decisions, validation and automation of the capability.
assesses:
- '[[Historical Data Reconstruction Capability]]'
- '[[Architecture Decision Management Capability]]'
derived-from:
- '[[Knowledge Base Maturity Model]]'
---

# Architecture Capability Maturity Model

## Purpose

Use one maturity scale for both the knowledge base itself ([[Knowledge Base Maturity Model]]) and the architecture capabilities of organisations that use it.

## Scope

Any capability object (type `capability`), e.g. [[Historical Data Reconstruction Capability]].

## Structure

<!-- BEGIN GENERATED -->
| Level | Name | Description |
|---|---|---|
| 1 | **Fragmented** | The capability exists informally; knowledge is in people and scattered documents. |
| 2 | **Documented** | The capability is described; artifacts exist but are not connected. |
| 3 | **Structured** | Artifacts are structured objects with explicit relationships (models, decisions, rules). |
| 4 | **Governed** | Ownership, decision rights, lifecycle and evidence are managed; changes are approved and auditable. |
| 5 | **Executable** | Knowledge drives decisions, validation and automation of the capability. |
<!-- END GENERATED -->

## Scoring Mechanism

Ordinal: the highest level whose description is fully met, per capability, with evidence. Capability objects list observable indicators per level in their "Maturity Indicators" section.

## Interpretation

Level 3 is the threshold for decision support; level 4 for auditable governance; level 5 for automation.

## Recommended Actions

Move one level at a time; the indicators of the next level are the backlog.
