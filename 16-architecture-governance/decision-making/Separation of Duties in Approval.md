---
id: DA-GRL-0003
type: governance-rule
title: Separation of Duties in Approval
domain: Architecture Governance
layer:
- cross-layer
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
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
summary: Nobody approves a change they proposed or an object they own.
rule_ref: AR-003
applies-to:
- '[[Knowledge Repository Governance]]'
part-of:
- '[[Architecture Governance Model]]'
---

# Separation of Duties in Approval

## Rule

A decider in a governance record is neither the record's `proposed_by` nor the object's `owner` (or a member of the owner role).

## Rationale

Four-eyes principle; prevents self-approval.

## Scope

All governance records.

## Enforcement

Automated: E096. Machine definition: AR-003.

## Exceptions

None.
