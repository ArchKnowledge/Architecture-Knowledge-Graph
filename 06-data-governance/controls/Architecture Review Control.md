---
id: DA-CTL-0004
type: control
title: Architecture Review Control
domain: Architecture Governance
layer:
- cross-layer
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/262", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Changes above the agreed threshold are reviewed for architectural validity against principles, layers and patterns.
mitigates:
- '[[Governance as Afterthought]]'
part-of:
- '[[Architecture Governance Model]]'
---

# Architecture Review Control

## Control

Changes above the agreed threshold are reviewed for architectural validity against principles, layers and patterns.

## Purpose

Establish 'architecturally valid' as distinct from 'technically valid'.

## Scope

Architecture changes; ADRs; new patterns and reference architectures.

## Owner

[[Data Architect]]; [[Architecture Board]] above threshold. A small organisation can do without a board: whoever decides first asks the people who are affected and the people who know the subject.

## Trigger

Step 3 of the [[Architecture Change Process]].

## Evidence

Review record referencing principles checked.

## Validation

Manual review with checklist derived from principles; pull request review in this repository.

## Exception Process

Principle exception decided by [[Architecture Board]]. Without a board, whoever decides writes down the exception and the reason.

## Consequences

Blocking for governance approval.
