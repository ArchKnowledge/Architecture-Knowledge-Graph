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
version: 0.1.0
created: 2026-12-24
updated: 2026-12-24
sources:
  - "Apache Airflow 3.4.1 documentation, What is Airflow?, https://airflow.apache.org/docs/apache-airflow/stable/index.html"
evidence:
  - {type: source-check, ref: "Apache Airflow, What is Airflow?", date: 2026-12-24, note: "Grade A for the product itself. Supports: workflows as Python code for work with a clear start and end, a web page to follow and repair them, and running failed steps or old periods again. Checked by an AI assistant."}
summary: Open-source tool that starts the steps of data workflows in other tools, in the right order.
vendor: Apache Software Foundation (open source)
technology_version: Airflow 3.4
lifecycle_status: mature
implements:
- '[[Separate Orchestrator]]'
---

# Apache Airflow

## Purpose

Run workflows with several steps in several tools, and show what happened.

## Capabilities

- Workflows are Python code, so they can be reviewed, tested and kept in versions.
- Runs only the failed steps again, or a period in the past.
- Can start a workflow at a set time, or when a data set has been updated.

## Limitations

- Always needs some programming, as the project says itself.
- Meant for work with a clear start and end, and not for a stream of separate records.

## Architecture Role

Director of steps that run elsewhere.

## Applicable Patterns

[[Separate Orchestrator]], [[Start When Data Arrives]], [[Batch Extract-Transform-Load]]

## Alternatives

[[Workflow Inside the Platform]]; workflow services of cloud suppliers.

## Integration

Starts work in many other tools, and can report origins of data with [[OpenLineage]].

## Verification Notes

An example of the pattern, not a recommendation. Support dates were not looked up.
