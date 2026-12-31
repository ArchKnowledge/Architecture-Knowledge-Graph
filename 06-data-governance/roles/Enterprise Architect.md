---
id: DA-ROL-0010
type: role
title: Enterprise Architect
domain: Architecture
layer:
- business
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
  - "Government Digital and Data Profession Capability Framework, Enterprise architect, https://ddat-capability-framework.service.gov.uk/role/enterprise-architect"
evidence:
  - {type: source-check, ref: "Capability Framework, enterprise architect", date: 2026-12-31, note: "Grade B. Supports: sets principles, policies and standards, and keeps business, technology and data decisions in line with the strategy. It describes a job in the UK government, and does not say who may decide what. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/256", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Architect accountable for enterprise-wide principles, standards and cross-domain coherence.
governs:
- '[[Data Architecture]]'
part-of:
- '[[Governance Roles]]'
---

# Enterprise Architect

## Purpose

Set the frame within which all other architecture decisions are taken.

This is a role, not a job. One person can have several; see [[Governance Roles]].

## Responsibilities

- Define principles and standards.
- Set thresholds for board-level decisions.
- Resolve cross-domain architecture conflicts.

## Decision Rights

Enterprise principles, standards, thresholds; chairs or advises the [[Architecture Board]].

## Inputs

Strategy; regulation; domain architectures.

## Outputs

Principles; standards; board decisions.

## Required Competencies

Enterprise architecture; governance; stakeholder management.

## Escalation Paths

Strategic conflicts → executive management.

## Related Governance Processes

- [[Decision Rights Model]]
- [[Architecture Change Process]]
- [[Governance Lifecycle]]
