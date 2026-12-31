---
id: DA-ROL-0005
type: role
title: Semantic Architect
domain: Semantic Architecture
layer:
- semantic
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
summary: Architect responsible for the structure, formalism and integrity of semantic models across domains.
part-of:
- '[[Governance Roles]]'
---

# Semantic Architect

## Purpose

Keep meaning explicit, consistent and reusable across domains ([[Meaning Before Representation]]).

This is a role, not a job. One person can have several; see [[Governance Roles]].

## Responsibilities

- Design semantic model structure and conventions.
- Select formalism ([[Select Semantic Modeling Formalism]]).
- Detect semantic overlaps, homonyms and conflicts.
- Maintain concept-to-model traceability conventions.

## Decision Rights

Semantic level: model structure and formalism; proposes definitions for owner approval.

## Inputs

Business concepts; domain input; standards ([[SKOS]], [[OWL 2]]).

## Outputs

Semantic models; conventions; conflict reports.

## Required Competencies

Semantic modeling; SKOS/OWL; facilitation.

## Escalation Paths

Conflicting meanings across domains → [[Architecture Board]].

## Related Governance Processes

- [[Decision Rights Model]]
- [[Architecture Change Process]]
- [[Governance Lifecycle]]
