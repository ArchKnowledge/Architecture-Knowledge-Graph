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
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/262", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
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

Automated for this knowledge graph: an approved object needs a governance record (E092) with a decision for each level (E095). Whoever decides has the role for that level (E097), and did not propose the change or own the object (E096). The object has an owner and a reviewer (E060). For other architecture decisions, a person compares the approver with the [[Decision Rights Model]].

## Exception Process

None — an unapproved decision is a proposal.

## Consequences

Blocking: implementation without approval is non-compliant.
