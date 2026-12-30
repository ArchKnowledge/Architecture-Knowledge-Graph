---
id: DA-PAT-0099
type: pattern
title: Repeatable Load Step
domain: Data Integration
layer:
- logical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-12-24
updated: 2026-12-30
sources:
  - "Apache Airflow 3.4.1 documentation, Best Practices, https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html"
  - "Google, The Site Reliability Workbook, chapter 13: Data Processing Pipelines, https://sre.google/workbook/data-processing/"
  - "dbt Labs, About microbatch incremental models, https://docs.getdbt.com/docs/build/incremental-microbatch"
evidence:
  - {type: source-check, ref: "Apache Airflow, Best Practices", date: 2026-12-24, note: "Grade A for this product. Supports: a step gives the same result each time it runs, never leaves half results, replaces instead of adds, and reads a fixed period instead of the latest data. Checked by an AI assistant."}
  - {type: source-check, ref: "Google SRE workbook, chapter 13", date: 2026-12-24, note: "Grade B. Supports: processing that can be repeated with the same result prevents double or wrong data after a failure. Checked by an AI assistant."}
  - {type: source-check, ref: "dbt Labs, About microbatch incremental models", date: 2026-12-30, note: "Grade A for dbt. Supports: a setting to process a number of earlier periods again, for records that arrive late. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/223", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Build each step so that running it again gives the same result, without double or half data.
realizes:
- '[[Data Integration]]'
aliases:
- Idempotent Load
- Rerunnable Step
no_example_product: It is a way to design your data or software, and works with any product.
---

# Repeatable Load Step

## Problem

A step fails halfway. Nobody dares to run it again, because half of the data is already there.

## Context

Every pipeline. Sooner or later each step fails once.

## Forces

- A little more work for each step vs. a night of repair after a failure.

## Solution

Let a step work on a fixed period, such as "24 December", and not on "everything that is new". Replace the result of that period as a whole, instead of adding to it. Write to a temporary place first, and make the result visible in one go. Do not use the present time in a calculation. Process the last few days again each time, because some data arrives late. Write down in which time zone a day begins and ends.

## Architecture

```text
input of 24 December → step → temporary result → replaces 24 December in one go
```

## Advantages

- After a failure, you simply run it again.
- Old periods can be calculated again after a correction.

## Disadvantages

- Replacing a period costs more than only adding the new records.
- Needs a source that still has the old period.

## Risks

- A step that also sends e-mails or payments cannot be repeated safely. Keep those apart; see [[Idempotent Receiver]].

## When to Use

- Every load, whichever way of starting you choose.

## When Not to Use

- Steps with an effect outside your systems. Those need another protection.

## Alternatives

Repairing by hand after each failure.

## Examples

- The load of one day first removes that day in the target, and then writes it again, in one transaction.

## Related Decisions

- [[Select Pipeline Orchestration]]
