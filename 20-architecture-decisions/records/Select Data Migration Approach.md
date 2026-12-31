---
id: DA-ADR-0009
type: decision
title: Select Data Migration Approach
domain: Data Migration
layer:
- logical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.1
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/191", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/247", note: "Prepared by an AI assistant. Verdict: good, given on a description. The reviewer saw one small situation with the advice before and after, not the wording of the new question."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/273", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Reusable decision record for choosing between big-bang and phased migration, including history migration and reconciliation strategy.
decision_status: proposed
decided-by:
- '[[Data Architect]]'
supported-by:
- '[[Data Migration Approach Decision Tree]]'
---

# Select Data Migration Approach

## Context

Data must be moved to a new system. Decision archetype.

## Problem

Which cut-over approach and which scope of history migration?

## Options

1. [[Big Bang Data Migration]]
2. [[Phased Data Migration]]
3. [[Migration with a Running Copy]]
4. [[Small Job by Hand]], for so little data that people can check every record

Decide on the history as well: move all of it, move what people use every day and put the rest in a [[Separate Archive]], or move only what people use every day.

## Evaluation Criteria

Downtime tolerance; partitionability of data; volume; coexistence feasibility; regulatory history obligations; reconciliation effort.

## Trade-offs

By hand: nothing to build, but only for little data. Big bang: simple, concentrated risk. Phased: lower per-event risk, coexistence cost. Running copy: hardly any interruption, but the hardest to build and still one switch.

## Decision

Pending — per context; [[Data Architect]] proposes, business owner accepts the risk.

## Consequences

Reconciliation and [[Data Quality Gate|quality gates]] are mandatory in every approach. With a [[Small Job by Hand]], people check each record instead.

## Assumptions

- Source data is profiled (avoid [[Migration Without Data Profiling]]).

## Constraints

- Contractual end dates of legacy systems.

## Related Architecture

- [[Data Migration Reference Architecture]]: the steps and building blocks that every approach needs.
