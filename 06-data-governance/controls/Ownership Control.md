---
id: DA-CTL-0007
type: control
title: Ownership Control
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
summary: Governed objects and data sets have an assigned owner and reviewer before entering review.
realizes:
- '[[Data Has an Accountable Owner]]'
part-of:
- '[[Architecture Governance Model]]'
---

# Ownership Control

## Control

Governed objects and data sets have an assigned owner and reviewer before entering review.

## Purpose

Implement [[Data Has an Accountable Owner]].

## Scope

Knowledge objects from `under-review`; governed data sets.

## Owner

Domain owner.

## Trigger

Status transition to under-review or later.

## Evidence

Owner/reviewer fields populated with a real role or person.

## Validation

Automated: E060 in validator.

## Exception Process

None for approved objects.

## Consequences

Blocking.
