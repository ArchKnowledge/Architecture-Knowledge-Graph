---
id: DA-PAT-0096
type: pattern
title: Workflow Inside the Platform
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
  - "AWS, What is Step Functions?, https://docs.aws.amazon.com/step-functions/latest/dg/welcome.html"
  - "AWS, Handling errors in Step Functions workflows, https://docs.aws.amazon.com/step-functions/latest/dg/concepts-error-handling.html"
evidence:
  - {type: source-check, ref: "Apache Airflow, Dags", date: 2026-12-24, note: "Grade A for this product. Supports: a workflow states the order of the steps, how often it runs, and how often a step is tried again. Checked by an AI assistant."}
  - {type: source-check, ref: "AWS, What is Step Functions?", date: 2026-12-24, note: "Grade C, a supplier. Supports: a cloud platform offers workflows as a series of steps, which you can look at and repair in one place. Checked by an AI assistant."}
  - {type: source-check, ref: "AWS, Handling errors in Step Functions workflows", date: 2026-12-30, note: "Grade A for this product. Supports: settings for the number of attempts and for a waiting time that grows after each one. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/223", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Use the workflow function of the data platform or tool that you already have, for steps that all run there.
realizes:
- '[[Data Integration]]'
aliases:
- Built-In Scheduler
- Built-In Workflow
no_example_product: It uses a function of software that you already have.
---

# Workflow Inside the Platform

## Problem

Several steps have to run in a fixed order, and all of them run in the same platform.

## Context

A data platform or integration tool that can run steps in order by itself.

## Forces

- Nothing extra to maintain vs. tied to this one platform.

## Solution

Describe the steps and their order in the platform itself. A step only starts when the steps before it have succeeded. Set how often a failed step is tried again, and who gets a message. Wait longer before each new attempt, and stop after a few. Keep the description of the workflow under version control when the platform allows that.

## Architecture

```text
platform:  load → check → transform → publish      (stops at the first failure)
```

## Advantages

- No extra product, and no extra people to run it.
- Failures and running times are in one overview.

## Disadvantages

- Sees nothing outside the platform.
- Moving to another platform means building the workflows again.

## Risks

- Bit by bit, scripts are added that call other systems, until nobody understands the whole.

## When to Use

- All steps run in one platform.

## When Not to Use

- Steps run in several tools → [[Separate Orchestrator]].

## Alternatives

[[Separate Orchestrator]]; [[Separate Timers]] for jobs that do not need each other.

## Examples

- A warehouse loads, checks and publishes the sales of yesterday with its own workflow function.

## Related Decisions

- [[Select Pipeline Orchestration]]
