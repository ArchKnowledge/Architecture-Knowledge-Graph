---
id: DA-ROL-0009
type: role
title: Domain Architect
domain: Architecture
layer:
- logical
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
summary: Architect accountable for coherent architecture within one business domain, aligned with enterprise principles.
specializes:
- '[[Data Architect]]'
part-of:
- '[[Governance Roles]]'
---

# Domain Architect

## Purpose

Keep a domain's architecture coherent and aligned.

This is a role, not a job. One person can have several; see [[Governance Roles]].

## Responsibilities

- Maintain domain architecture and roadmap.
- Apply enterprise principles in the domain.
- Coordinate domain data owners and architects.

## Decision Rights

Data architecture level within the domain, below cross-domain threshold.

## Inputs

Enterprise principles; domain strategy.

## Outputs

Domain architecture; domain ADRs.

## Required Competencies

Domain knowledge; architecture methods.

## Escalation Paths

Cross-domain issues → [[Enterprise Architect]].

## Related Governance Processes

- [[Decision Rights Model]]
- [[Architecture Change Process]]
- [[Governance Lifecycle]]
