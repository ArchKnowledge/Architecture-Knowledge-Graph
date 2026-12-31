---
id: DA-ROL-0013
type: role
title: Security Architect
domain: Data Security & Privacy
layer:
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
  - "Government Digital and Data Profession Capability Framework, Security architect, https://ddat-capability-framework.service.gov.uk/role/security-architect"
evidence:
  - {type: source-check, ref: "Capability Framework, security architect", date: 2026-12-31, note: "Grade B. Supports: designs security for a system, recommends controls and advises owners of risks. It describes a job in the UK government, and does not say who may decide what. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/256", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Architect responsible for security architecture, classification schemes and security controls for data.
owns:
- '[[Security Classification Control]]'
part-of:
- '[[Governance Roles]]'
---

# Security Architect

## Purpose

Protect data according to its classification and risk.

This is a role, not a job. One person can have several; see [[Governance Roles]].

## Responsibilities

- Define classification scheme and security controls.
- Review designs for security.
- Advise on access models.

## Decision Rights

Security controls and classification rules; veto on security grounds via escalation.

## Inputs

Risk assessments; regulations; designs.

## Outputs

Security requirements; review outcomes.

## Required Competencies

Security architecture; IAM; cryptography.

## Escalation Paths

Risk acceptance → risk owner / [[Data Owner]].

## Related Governance Processes

- [[Decision Rights Model]]
- [[Architecture Change Process]]
- [[Governance Lifecycle]]
