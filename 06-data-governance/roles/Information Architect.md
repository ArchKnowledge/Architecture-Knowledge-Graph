---
id: DA-ROL-0007
type: role
title: Information Architect
domain: Architecture
layer:
- information
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/256", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown. No source supports the division of tasks."}
summary: Architect responsible for information models that represent meaning as paradigm-independent structures.
owns:
- '[[Information Model]]'
part-of:
- '[[Governance Roles]]'
---

# Information Architect

## Purpose

Bridge meaning and data structures.

This is a role, not a job. One person can have several; see [[Governance Roles]].

## Responsibilities

- Design and maintain [[Information Model|information models]].
- State information-level history and quality requirements.
- Ensure [[Concept-to-Model Traceability]].

## Decision Rights

Information model level lead approver; owner sign-off for governed concepts.

## Inputs

Semantic model; requirements.

## Outputs

Information models; traceability links.

## Required Competencies

Information modeling (UML/ER); semantics.

## Escalation Paths

Semantic gaps → [[Semantic Architect]]; realization conflicts → [[Data Architect]].

## Related Governance Processes

- [[Decision Rights Model]]
- [[Architecture Change Process]]
- [[Governance Lifecycle]]
