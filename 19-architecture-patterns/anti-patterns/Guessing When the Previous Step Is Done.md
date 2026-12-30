---
id: DA-APT-0021
type: anti-pattern
title: Guessing When the Previous Step Is Done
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
  - "Apache Airflow 3.4.1 documentation, Dags, https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html"
  - "Google, The Site Reliability Workbook, chapter 13: Data Processing Pipelines, https://sre.google/workbook/data-processing/"
evidence:
  - {type: source-check, ref: "Apache Airflow, Dags", date: 2026-12-24, note: "Grade A for this product. Supports: the alternative, in which the order of the steps is stated instead of guessed. Checked by an AI assistant."}
  - {type: source-check, ref: "Google SRE workbook, chapter 13", date: 2026-12-24, note: "Grade B. Supports: a pipeline has to expect that the steps before it are late or fail. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/235", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: A job starts at three o'clock, because the job before it is usually done by half past two.
aliases:
- Time-Based Dependency
- Schedule Guessing
mitigated-by:
- '[[Workflow Inside the Platform]]'
- '[[Separate Orchestrator]]'
- '[[Start When Data Arrives]]'
---

# Guessing When the Previous Step Is Done

## Problem

One job needs the result of another, but only the clock connects them.

## Symptoms

- Reports sometimes show the figures of the day before, without a warning.
- After each delay, somebody moves the starting times.
- There is an hour of waiting between two jobs, "to be safe".

## Root Causes

- It began with one job, and others were added.
- The two jobs belong to different teams.

## Consequences

- Wrong results that nobody notices, because no job failed.
- The night becomes too short, although the computers mostly wait.

## Detection

- For each job, ask what it reads, and who makes that. Look whether the timetable knows it.
- Compare the starting times with the longest running time of the job before it.

## Remediation

- State the order: [[Workflow Inside the Platform]] or [[Separate Orchestrator]].
- Between teams: [[Start When Data Arrives]].
- Show on each report how recent the data is, so that readers notice old figures.
- As a first step, let a job check whether its input is complete, and stop if it is not.

## Alternative Patterns

[[Workflow Inside the Platform]], [[Separate Orchestrator]], [[Start When Data Arrives]].

## When It May Be Acceptable

When the later job checks its input itself, and old figures do no harm.
