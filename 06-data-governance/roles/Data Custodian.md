---
id: DA-ROL-0003
type: role
title: Data Custodian
domain: Data Governance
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
summary: Technical role operating the storage, security and availability of data according to owner decisions.
depends-on:
- '[[Data Owner]]'
part-of:
- '[[Governance Roles]]'
---

# Data Custodian

## Purpose

Safeguard data technically without deciding on its meaning or use.

## Responsibilities

- Operate databases and platforms.
- Implement access controls as decided.
- Run backup, recovery and retention jobs.
- Provide technical metadata.

## Decision Rights

Technical/formal level: operational configuration within standards. No rights on meaning or access policy.

## Inputs

Access decisions; retention rules; platform standards.

## Outputs

Operated environments; technical metadata; incident reports.

## Required Competencies

Database/platform operations; security operations.

## Escalation Paths

Policy conflicts → [[Data Owner]]; technical conflicts → [[Platform Architect]].

## Related Governance Processes

- [[Decision Rights Model]]
- [[Architecture Change Process]]
- [[Governance Lifecycle]]
