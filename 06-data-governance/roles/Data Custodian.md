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
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-31
sources:
  - "UK Government, Data ownership model, https://www.gov.uk/government/publications/data-ownership-in-government/data-ownership-model"
evidence:
  - {type: source-check, ref: "UK Government, Data ownership model, data custodians", date: 2026-12-31, note: "Grade B. Supports: a technical expert on a system, who stores and disposes of data as the owner requires, and carries out decisions in that system. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/256", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Technical role operating the storage, security and availability of data according to owner decisions.
depends-on:
- '[[Data Owner]]'
part-of:
- '[[Governance Roles]]'
---

# Data Custodian

## Purpose

Safeguard data technically without deciding on its meaning or use.

This is a role, not a job. One person can have several; see [[Governance Roles]].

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
