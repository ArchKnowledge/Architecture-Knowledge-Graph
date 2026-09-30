---
id: DA-APT-0004
type: anti-pattern
title: Governance as Afterthought
domain: Architecture Governance
layer:
- cross-layer
status: proposed
quality: draft
confidence: medium
epistemic_status: expert-interpretation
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
summary: Governance is applied as a documentation and approval step at the end of delivery, instead of being embedded in the architecture and workflow.
violates:
- '[[Governance Is Embedded in Delivery]]'
mitigated-by:
- '[[Architecture Change Process]]'
---

# Governance as Afterthought

## Problem

Architecture review and data governance happen after design is finished, as a gate to "get the stamp".

## Symptoms

- Review boards reject or wave through finished work.
- Documentation written after go-live.
- Governance perceived as bureaucracy.

## Root Causes

- Governance modeled as documents rather than decisions; no decision rights per layer.

## Consequences

- Late, expensive rework or accepted non-compliance.

## Detection

- Compare decision dates to implementation dates; count ADRs created after deployment.

## Remediation

- Define decision rights per layer ([[Decision Rights Model]]); embed controls in the workflow ([[Architecture Change Process]]); automate evidence.

## Alternative Patterns

[[Architecture Change Process]], [[Data Contract]].

## When It May Be Acceptable

Never as a default; post-hoc review is acceptable for emergency changes, with retroactive recording.
