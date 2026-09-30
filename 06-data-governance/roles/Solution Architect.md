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
publication_tier: community
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-09-29
updated: 2026-09-29
review_cycle: semiannual
review_date: 2027-03-29
sources: []
evidence: []
summary: Architect responsible for the design of a specific solution within enterprise and data architecture constraints.
depends-on:
- '[[Data Architect]]'
part-of:
- '[[Governance Roles]]'
---

# Solution Architect

## Purpose

Deliver solution designs that honour higher-layer decisions.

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
