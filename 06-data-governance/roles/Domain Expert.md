---
id: DA-ROL-0004
type: role
title: Domain Expert
domain: Semantic Architecture
layer:
- business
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
summary: Subject-matter authority whose knowledge of the business domain informs definitions and models.
supports:
- '[[Semantic Architect]]'
- '[[Data Steward]]'
part-of:
- '[[Governance Roles]]'
---

# Domain Expert

## Purpose

Provide authoritative input on meaning and business rules.

This is a role, not a job. One person can have several; see [[Governance Roles]].

## Responsibilities

- Explain business meaning, exceptions and edge cases.
- Review definitions and models for correctness.

## Decision Rights

None formally; consulted at the semantic and information levels.

## Inputs

Draft definitions and models.

## Outputs

Review comments; examples; edge cases.

## Required Competencies

Deep domain knowledge.

## Escalation Paths

Disagreements on meaning → [[Data Owner]].

## Related Governance Processes

- [[Decision Rights Model]]
- [[Architecture Change Process]]
- [[Governance Lifecycle]]
