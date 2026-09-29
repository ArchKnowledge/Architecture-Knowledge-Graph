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
publication_tier: professional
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

[[Data Architect]]; [[Architecture Board]] above threshold.

## Trigger

Step 3 of the [[Architecture Change Process]].

## Evidence

Review record referencing principles checked.

## Validation

Manual review with checklist derived from principles; pull request review in this repository.

## Exception Process

Principle exception decided by [[Architecture Board]].

## Consequences

Blocking for governance approval.
