---
id: DA-GRL-0002
type: governance-rule
title: Separate Decision per Governance Level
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
version: 0.1.0
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/266", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: An approval contains one decision for each governance level the object's layers require - semantic, information model, data architecture, technical - never a single combined approval.
rule_ref: AR-002
applies-to:
- '[[Decision Rights Model]]'
derived-from:
- '[[Decisions Belong to Their Layer]]'
part-of:
- '[[Architecture Governance Model]]'
---

# Separate Decision per Governance Level

## Rule

Required levels are derived from the object's `layer` (`decision-rights.yaml` `layer_levels`). The governance record must hold a positive decision per level, by an approver role of that level (E095, E097).

## Rationale

"What does it mean?", "how is it represented?", "how does it participate in the architecture?" and "how is it technically represented?" are different questions with different deciders ([[Decision Rights Model]]).

## Scope

All approvals.

## Enforcement

Automated: E095, E097. Machine definition: AR-002, AR-004.

## Exceptions

None; small teams may have one person in several roles, but the decisions are still recorded separately.
