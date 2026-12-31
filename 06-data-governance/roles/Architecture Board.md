---
id: DA-ROL-0015
type: role
title: Architecture Board
domain: Architecture Governance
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
  - "Harmel-Law, Scaling the Practice of Architecture, Conversationally, https://martinfowler.com/articles/scaling-architecture-conversationally.html"
evidence:
  - {type: source-check, ref: "Harmel-Law, Scaling the Practice of Architecture, Conversationally", date: 2026-12-31, note: "Grade C, a recognised author. Supports the way of working without a board: anyone may decide after asking those affected and experts, and records the advice. It does not describe the tasks of a board. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/256", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Governance body that approves architecture decisions above the agreed threshold and decides on exceptions and cross-domain conflicts.
decides:
- '[[Architecture Decision]]'
part-of:
- '[[Governance Roles]]'
---

# Architecture Board

## Purpose

Provide a legitimate, cross-domain decision forum.

A small organisation can do without a board. Then one person chooses, after asking the people who are affected and the people who know the subject, and keeps their advice.

This is a role, not a job. One person can have several; see [[Governance Roles]].

## Responsibilities

- Approve significant ADRs.
- Grant or refuse exceptions to principles.
- Resolve cross-domain conflicts.
- Monitor architecture compliance.

## Decision Rights

Data architecture level above threshold; exceptions to principles.

## Inputs

ADRs; impact analyses; review reports.

## Outputs

Governance decisions (recorded with the Governance Decision Template).

## Required Competencies

Composite: enterprise, data, security architects and business representatives.

## Escalation Paths

Strategic issues → executive management.

## Related Governance Processes

- [[Decision Rights Model]]
- [[Architecture Change Process]]
- [[Governance Lifecycle]]
