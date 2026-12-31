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
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/266", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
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

None. In a project with one person, that person is also the one who proposes. Reviews are possible then, but nothing can be approved until a second person joins.
