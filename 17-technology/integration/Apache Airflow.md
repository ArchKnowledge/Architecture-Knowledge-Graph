---
id: DA-TEC-0017
type: technology
title: Apache Airflow
domain: Technologies
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.1
created: 2026-12-24
updated: 2026-12-31
sources:
  - "Apache Airflow 3.4.1 documentation, What is Airflow?, https://airflow.apache.org/docs/apache-airflow/stable/index.html"
  - "Apache Airflow documentation, Overview and Asset-aware scheduling, https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/asset-scheduling.html"
evidence:
  - {type: source-check, ref: "Apache Airflow, What is Airflow?", date: 2026-12-24, note: "Grade A for the product itself. Supports: workflows as Python code for work with a clear start and end, a web page to follow and repair them, and running failed steps or old periods again. Checked by an AI assistant."}
  - {type: source-check, ref: "Apache Airflow, Overview and Asset-aware scheduling", date: 2026-12-24, note: "Grade A for the product itself. Supports: batch data pipelines, and starting a pipeline when another task has updated its data. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/258", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Open-source tool that starts the steps of data workflows in other tools, in the right order.
vendor: Apache Software Foundation (open source)
technology_version: Airflow 3.4
lifecycle_status: mature
implements:
- '[[Batch Extract-Transform-Load]]'
- '[[Start When Data Arrives]]'
- '[[Separate Orchestrator]]'
---

# Apache Airflow

## Purpose

Run workflows with several steps in several tools, and show what happened.

## Capabilities

- Runs batch pipelines.
- Starts a pipeline when the data that it needs has been updated.
- Workflows are Python code, so they can be reviewed, tested and kept in versions.
- Runs only the failed steps again, or a period in the past.
- Can start a workflow at a set time, or when a data set has been updated.

## Limitations

- Always needs some programming, as the project says itself.
- Meant for work with a clear start and end, and not for a stream of separate records.

## Architecture Role

Director of steps that run elsewhere.

## Applicable Patterns

[[Batch Extract-Transform-Load]], [[Start When Data Arrives]], [[Separate Orchestrator]]

## Alternatives

[[Workflow Inside the Platform]]; workflow services of cloud suppliers.

## Integration

Starts work in many other tools, and can report origins of data with [[OpenLineage]].

## Verification Notes

An example of the pattern, not a recommendation. Support dates were not looked up.
