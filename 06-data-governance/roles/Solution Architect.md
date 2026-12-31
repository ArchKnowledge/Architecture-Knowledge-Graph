---
id: DA-ROL-0011
type: role
title: Solution Architect
domain: Architecture
layer:
- physical
- technical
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
sources:
  - "Government Digital and Data Profession Capability Framework, Solution architect, https://ddat-capability-framework.service.gov.uk/role/solution-architect"
evidence:
  - {type: source-check, ref: "Capability Framework, solution architect", date: 2026-12-31, note: "Grade B. Supports: designs a solution for one problem, within its scope and the goals of the organisation. It describes a job in the UK government, and does not say who may decide what. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/256", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Architect responsible for the design of a specific solution within enterprise and data architecture constraints.
depends-on:
- '[[Data Architect]]'
part-of:
- '[[Governance Roles]]'
---

# Solution Architect

## Purpose

Deliver solution designs that honour higher-layer decisions.

This is a role, not a job. One person can have several; see [[Governance Roles]].

## Responsibilities

- Design solution components and interfaces.
- Select integration style per flow ([[Select Data Integration Style]]).
- Escalate when higher-layer decisions cannot be honoured.

## Decision Rights

Technical level within standards; data architecture choices for the solution below threshold.

## Inputs

Requirements; data architecture; platform standards.

## Outputs

Solution designs; solution ADRs.

## Required Competencies

Solution design; integration; delivery.

## Escalation Paths

Conflicts with data architecture → [[Data Architect]].

## Related Governance Processes

- [[Decision Rights Model]]
- [[Architecture Change Process]]
- [[Governance Lifecycle]]
