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
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/262", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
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

Automated for the topics in this knowledge graph: E060. It does not see your own data sets. Check those with [[Data Set Names One Owner]]; see [[Architecture Checks in the Delivery Pipeline]].

## Exception Process

None for approved objects.

## Consequences

Blocking.
