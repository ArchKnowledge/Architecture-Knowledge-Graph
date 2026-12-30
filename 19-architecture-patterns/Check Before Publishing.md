---
id: DA-PAT-0067
type: pattern
title: Check Before Publishing
domain: Data Quality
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
  - "Schelter et al., Automating Large-Scale Data Quality Verification, PVLDB 11(12), 2018, pp. 1781-1794, https://doi.org/10.14778/3229863.3229867"
  - "Apache Iceberg documentation, Branching and tagging, https://iceberg.apache.org/docs/latest/branching/"
  - "Databricks documentation, Manage data quality with pipeline expectations, https://docs.databricks.com/aws/en/ldp/expectations"
evidence:
  - {type: source-check, ref: "Schelter et al. 2018, lessons from use", date: 2026-12-24, note: "Grade B. Supports: producers of data can stop publishing it when a check fails. Checked by an AI assistant."}
  - {type: source-check, ref: "Apache Iceberg, Branching, audit branch", date: 2026-12-24, note: "Grade A for Apache Iceberg. Supports: write new data to a separate branch, check it there, and only then make it the main version. Checked by an AI assistant."}
  - {type: source-check, ref: "Databricks, Pipeline expectations", date: 2026-12-24, note: "Grade A for Databricks, grade C in general. Supports: a rule can stop the whole update, after which a person has to act. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/221", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Load new data where users cannot see it, check it as a whole, and only then let it replace the old data.
realizes:
- '[[Data Quality]]'
mitigates:
- '[[Repair in Every Report]]'
aliases:
- Write-Audit-Publish
- Staged Publishing
no_example_product: It is a way to design your data or software, and works with any product.
---

# Check Before Publishing

## Problem

A load is wrong as a whole, for example half of it is missing. By the time somebody sees it, the reports have been read.

## Context

Data that is refreshed in groups, such as every night, and that others count on.

## Forces

- New data vs. data that is right.

## Solution

Write the new data to a separate place. Check the whole: the number of rows, totals compared with the source, and values that suddenly change. Compare with the same day last week and not with yesterday: a quiet Sunday is not a mistake. If everything is right, switch the users to the new data in one step. If not, they keep the previous data and see its date, and somebody gets a message.

## Architecture

```text
Load → hidden copy → check the whole → right: switch users to it
                                     → wrong: users keep yesterday's data + message to the owner
```

## Advantages

- Users never see a half load.
- Going back is easy, because the old data is still there.

## Disadvantages

- Costs extra time and storage.
- Users wait longer when a check fails.

## Risks

- A check that is too strict keeps good data away. Then people learn to switch it off. Agree who may publish anyway after a failed check, and record it.
- Nobody notices that the data has been old for a week. Show the date.

## When to Use

- Mistakes show only when you look at the whole load, and old data is better than wrong data.

## When Not to Use

- Each record can be judged by itself → [[Data Quality Gate]].
- Data that comes in all the time and must be used at once.

## Alternatives

[[Data Quality Gate]], when a few wrong records may be set aside.

## Examples

- The sales of one country are missing from a night load. The dashboard keeps showing yesterday, with the date in view.

## Related Decisions

- [[Select Where Data Quality Is Checked]]
