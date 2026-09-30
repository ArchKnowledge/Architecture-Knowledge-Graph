---
id: DA-CTL-0005
type: control
title: Decision Approval Control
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
summary: Architecture decisions are approved by the role holding decision rights for their layer and recorded before implementation.
realizes:
- '[[Architecture Decisions Are Traceable]]'
part-of:
- '[[Architecture Governance Model]]'
---

# Decision Approval Control

## Control

Architecture decisions are approved by the role holding decision rights for their layer and recorded before implementation.

## Purpose

Ensure legitimacy and traceability of decisions.

## Scope

ADRs and governance decisions.

## Owner

[[Enterprise Architect]] (defines thresholds).

## Trigger

Decision status changes to accepted; object status to approved.

## Evidence

Approver identity and date recorded (PR approval, governance decision object).

## Validation

Validator: approved objects must have owner and reviewer (E060). Manual: approver matches [[Decision Rights Model]].

## Exception Process

None — an unapproved decision is a proposal.

## Consequences

Blocking: implementation without approval is non-compliant.
