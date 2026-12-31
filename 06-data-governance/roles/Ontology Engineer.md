---
id: DA-ROL-0006
type: role
title: Ontology Engineer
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
summary: Specialist who formalises semantic models as ontologies and ensures their logical consistency.
part-of:
- '[[Governance Roles]]'
---

# Ontology Engineer

## Purpose

Provide formal rigor where machine reasoning is required.

This is a role, not a job. One person can have several; see [[Governance Roles]].

## Responsibilities

- Formalise concepts as OWL classes, properties and axioms.
- Run reasoners and consistency checks.
- Manage IRIs, namespaces and versioning of ontologies.

## Decision Rights

Formal semantic level: axioms and formal consistency, within approved meaning.

## Inputs

Approved definitions; semantic model.

## Outputs

Ontologies; consistency reports.

## Required Competencies

Description logics; OWL; RDF tooling.

## Escalation Paths

Meaning ambiguities → [[Semantic Architect]].

## Related Governance Processes

- [[Decision Rights Model]]
- [[Architecture Change Process]]
- [[Governance Lifecycle]]
