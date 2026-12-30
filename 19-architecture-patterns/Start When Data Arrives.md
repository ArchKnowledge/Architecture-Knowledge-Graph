---
id: DA-PAT-0098
type: pattern
title: Start When Data Arrives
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
  - "Apache Airflow 3.4.1 documentation, Asset-Aware Scheduling, https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/asset-scheduling.html"
  - "Microsoft, Choreography pattern, Azure Architecture Center, https://learn.microsoft.com/en-us/azure/architecture/patterns/choreography"
  - "AWS, Using a manifest to specify data files, https://docs.aws.amazon.com/redshift/latest/dg/loading-data-files-using-manifest.html"
evidence:
  - {type: source-check, ref: "Apache Airflow, Asset-Aware Scheduling", date: 2026-12-24, note: "Grade A for this product. Supports: a workflow can start when another workflow has updated a data set, instead of at a fixed time. Checked by an AI assistant."}
  - {type: source-check, ref: "Azure Architecture Center, Choreography pattern", date: 2026-12-24, note: "Grade C, a supplier. Supports: parts that react to a message instead of a central director are easier to replace, but this suits simple flows better than complex ones. Checked by an AI assistant."}
  - {type: source-check, ref: "AWS, Using a manifest to specify data files", date: 2026-12-30, note: "Grade A for Amazon Redshift. Supports: a list of files makes sure that all of them are loaded and no others. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/223", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Start processing as soon as the data is there, instead of at a fixed time.
realizes:
- '[[Data Integration]]'
aliases:
- Event-Triggered Pipeline
- Data-Aware Scheduling
---

# Start When Data Arrives

## Problem

Data arrives at changing moments. A fixed time is too early on one day, and needlessly late on another.

## Context

Files from partners, or data sets that another team finishes when it is ready.

## Forces

- No waiting for nothing vs. harder to see that something is missing.

## Solution

Let the arrival of a complete data set start the processing. The sender says when it is complete, for example with a separate last file or a message. A list of all files, made by the sender, shows whether something is missing. Decide what happens when the same data arrives twice, and when only a part arrives. Also set a latest moment: if nothing has arrived by then, somebody gets a message.

## Architecture

```text
data set complete → message → processing starts
nothing by 08:00  → message to a person
```

## Advantages

- Results are ready as early as possible.
- Teams do not have to know each other's timetable.

## Disadvantages

- Nothing happens when nothing arrives, and that is easy to miss.
- It is harder to see what will run today.

## Risks

- Processing starts on half a file.
- A chain of reactions grows that nobody can follow.

## When to Use

- The moment of arrival changes, or depends on another team.

## When Not to Use

- Each separate record needs a reaction → [[Stream Processing]].

## Alternatives

A fixed time with a check whether everything is there; [[Event-Driven Integration]].

## Examples

- A hospital sends its figures somewhere between the first and the fifth of the month.

## Related Decisions

- [[Select Pipeline Orchestration]]
