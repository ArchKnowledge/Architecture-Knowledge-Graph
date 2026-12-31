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
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.1
created: 2026-09-29
updated: 2026-12-31
sources:
  - "DORA, Capabilities: Streamlining change approval, https://dora.dev/capabilities/streamlining-change-approval/"
evidence:
  - {type: source-check, ref: "DORA, Streamlining change approval", date: 2026-12-26, note: "Grade C. Supports in part, for software changes: approval by people outside the team slows delivery, no evidence was found that it makes fewer changes fail, and review during development works better. Not covered: data governance and architecture boards. A second independent source is still missing. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/233", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Governance is applied as a documentation and approval step at the end of delivery, instead of being embedded in the architecture and workflow.
violates:
- '[[Governance Is Embedded in Delivery]]'
mitigated-by:
- '[[Architecture Change Process]]'
---

# Governance as Afterthought

## Problem

Architecture review and data governance are added only at the end of a project, when the design is finished, as a gate to "get the stamp".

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

- Let a colleague and automated tests check normal changes during the work. Changes with a high risk get more attention; see [[Governance Is Embedded in Delivery]].
- Define decision rights per layer ([[Decision Rights Model]]); embed controls in the workflow ([[Architecture Change Process]]); automate evidence.

## Alternative Patterns

[[Architecture Change Process]], [[Data Contract]].

## When It May Be Acceptable

Never as a default; post-hoc review is acceptable for emergency changes, with retroactive recording.
