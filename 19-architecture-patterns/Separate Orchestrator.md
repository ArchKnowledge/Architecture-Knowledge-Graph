---
id: DA-PAT-0097
type: pattern
title: Separate Orchestrator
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
version: 0.2.1
created: 2026-12-24
updated: 2026-12-31
sources:
  - "Apache Airflow 3.4.1 documentation, What is Airflow?, https://airflow.apache.org/docs/apache-airflow/stable/index.html"
  - "Apache Airflow 3.4.1 documentation, Dags, https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html"
  - "Apache Airflow documentation, Checking Airflow Health Status, https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/logging-monitoring/check-health.html"
  - "Apache Airflow documentation, Secrets Backend, https://airflow.apache.org/docs/apache-airflow/stable/security/secrets/secrets-backend/index.html"
evidence:
  - {type: source-check, ref: "Apache Airflow, What is Airflow?", date: 2026-12-24, note: "Grade A for this product. Supports: workflows as code with versions and tests, one place to see and repair them, running only the failed steps again, and processing old periods again. It is meant for work with a clear start and end. Checked by an AI assistant."}
  - {type: source-check, ref: "Apache Airflow, Dags", date: 2026-12-24, note: "Grade A for this product. Supports: the orchestrator does not care what happens inside a step, only about order, repeating and time limits. Checked by an AI assistant."}
  - {type: source-check, ref: "Apache Airflow, Checking Airflow Health Status", date: 2026-12-30, note: "Grade A for this product. Supports: other systems can ask at an address whether it is still healthy. Checked by an AI assistant."}
  - {type: source-check, ref: "Apache Airflow, Secrets Backend", date: 2026-12-30, note: "Grade A for this product. Supports: passwords and connections can be kept in a separate system for secrets. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/223", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Let one separate tool start the steps in all other tools, in the right order.
realizes:
- '[[Data Integration]]'
aliases:
- Workflow Orchestrator
- Data Orchestrator
---

# Separate Orchestrator

## Problem

A result needs steps or jobs in several tools, and no tool sees them all. Nobody has an overview of what failed.

## Context

For example: fetch files, load a database, start a calculation elsewhere, refresh a report.

## Forces

- One overview of everything vs. one more important system to maintain.

## Solution

Describe the whole workflow as code in a separate tool. It starts each step in the tool where that step belongs, waits for the result, and starts the next one. Keep the heavy work out of the orchestrator itself. Test and review the workflows like other code. Make it possible to run one step again, or a period in the past.

## Architecture

```text
              orchestrator: order, repeat, messages, overview
               │            │             │             │
          fetch files → load database → calculate → refresh report
```

## Advantages

- One place that shows what ran, what failed and what waits for it.
- Only the failed part has to run again.

## Disadvantages

- An extra system, with updates, access rights and support.
- People have to learn it, and usually to write code.

## Risks

- When it stops, everything stops. Let another system watch whether it is still running, because it cannot report its own failure.
- It holds the keys to all other systems, which makes it a target. Keep those in a separate safe for secrets, and give it only the rights that it needs.

## When to Use

- Steps depend on each other and run in several tools.

## When Not to Use

- Everything runs in one platform → [[Workflow Inside the Platform]].
- Each record has to be processed within seconds → [[Stream Processing]].

## Alternatives

[[Workflow Inside the Platform]]; [[Start When Data Arrives]].

## Examples

- Every night: fetch files from three partners, load them, train a model elsewhere, and refresh a report.

## Related Decisions

- [[Select Pipeline Orchestration]]
