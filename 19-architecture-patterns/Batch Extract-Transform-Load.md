---
id: DA-PAT-0006
type: pattern
title: Batch Extract-Transform-Load
domain: Data Integration
layer:
- logical
- technical
status: proposed
quality: draft
confidence: high
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-09-29
updated: 2026-12-30
sources:
  - "Vassiliadis, A Survey of Extract-Transform-Load Technology, International Journal of Data Warehousing and Mining 5(3), 2009, pp. 1-27, https://doi.org/10.4018/jdwm.2009070101"
evidence:
  - {type: source-check, ref: "Vassiliadis 2009, abstract and the sections on loading and near-real-time ETL", date: 2026-12-23, note: "Grade B, read in the author's copy. Supports: extract, transform and load to refresh a warehouse periodically, traditionally in a nightly window, later every few hours or minutes. Not covered: transforming after loading (ELT). Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/203", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Periodically extract data sets from sources, transform them and load them into a target, in scheduled batches (ETL or ELT).
aliases:
- ETL
- ELT
- Batch Integration
realizes:
- '[[Data Integration]]'
---

# Batch Extract-Transform-Load

## Problem

Data from several sources must be combined and made available in a target on a predictable schedule.

## Context

Analytical platforms, reporting, periodic interfaces, migrations.

## Forces

- Simplicity and robustness vs. latency.
- Source load windows.

## Solution

Scheduled jobs extract full or incremental data sets, transform them (before load: ETL; after load in the target: ELT), and load them into the target with restartable, idempotent steps.

## Architecture

```text
Sources → extract (full/incremental) → staging → transform → target → quality gate → publish
```

## Advantages

- Simple, mature, easy to reason about and reconcile.
- Low runtime coupling.

## Disadvantages

- Latency equals schedule.
- Incremental extraction without CDC may miss deletes. Compare all keys with the source regularly, for example each week, and handle what is gone.

## Risks

- Growing batch windows; silent partial loads without reconciliation.

## When to Use

- Latency of hours is acceptable; large set-based transformations.

## When Not to Use

- Results may be at most some minutes old → [[Micro-Batch Processing]].
- Near-real-time requirements → [[Change Data Capture]] to collect the changes, [[Stream Processing]] to process them.

## Alternatives

[[Change Data Capture]], [[Data Virtualization]].

## Examples

- Nightly load of finance ledgers into a warehouse.

## Related Decisions

- [[Select Data Integration Style]]
- [[Select Data Processing Style]]
- [[Select Pipeline Orchestration]]: what starts each step, and what happens after a failure.
