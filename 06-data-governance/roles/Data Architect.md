---
id: DA-ROL-0008
type: role
title: Data Architect
domain: Architecture
layer:
- logical
- cross-layer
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
summary: Architect responsible for the realization of information in data structures, flows, history mechanisms and authoritative sources.
owns:
- '[[Logical Data Model]]'
part-of:
- '[[Governance Roles]]'
---

# Data Architect

## Purpose

Design data architecture that realizes information models within principles and standards.

## Responsibilities

- Design logical models and data flows.
- Decide history, integration and MDM approaches (with ADRs).
- Designate authoritative sources.
- Perform impact analysis.

## Decision Rights

Data architecture level: logical structures, integration style, history mechanism; above threshold via [[Architecture Board]].

## Inputs

Information models; principles; platform capabilities.

## Outputs

Logical models; ADRs; data flow designs.

## Required Competencies

Data modeling; integration; temporal data; governance.

## Escalation Paths

Cross-domain or principle exceptions → [[Architecture Board]].

## Related Governance Processes

- [[Decision Rights Model]]
- [[Architecture Change Process]]
- [[Governance Lifecycle]]
