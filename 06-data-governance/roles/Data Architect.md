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
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-31
sources:
  - "Government Digital and Data Profession Capability Framework, Data architect, https://ddat-capability-framework.service.gov.uk/role/data-architect"
evidence:
  - {type: source-check, ref: "Capability Framework, data architect", date: 2026-12-31, note: "Grade B. Supports: designs data models, and looks after metadata, integration and rules for data. It describes a job in the UK government, and does not say who may decide what. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/256", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Architect responsible for the realization of information in data structures, flows, history mechanisms and authoritative sources.
owns:
- '[[Logical Data Model]]'
part-of:
- '[[Governance Roles]]'
---

# Data Architect

## Purpose

Design data architecture that realizes information models within principles and standards.

This is a role, not a job. One person can have several; see [[Governance Roles]].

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
