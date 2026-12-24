---
id: DA-PAT-0095
type: pattern
title: Separate Timers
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
version: 0.1.1
created: 2026-12-24
updated: 2026-12-24
sources:
  - "Google, Site Reliability Engineering, chapter 24: Distributed Periodic Scheduling with Cron, https://sre.google/sre-book/distributed-periodic-scheduling/"
  - "Kubernetes documentation, CronJob, https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/"
evidence:
  - {type: source-check, ref: "Google SRE book, chapter 24", date: 2026-12-24, note: "Grade B. Supports: a timer can skip a run or start it twice; which of the two is worse depends on the job, and the owner should watch the result. Checked by an AI assistant."}
  - {type: source-check, ref: "Kubernetes documentation, CronJob", date: 2026-12-24, note: "Grade A for this product. Supports: what happens when a run is not finished before the next one starts is a choice, and jobs should be safe to repeat. Checked by an AI assistant."}
summary: Start each job at its own fixed time, independent of all others.
realizes:
- '[[Data Integration]]'
aliases:
- Scheduled Jobs
- Cron Jobs
no_example_product: It uses a function of software that you already have.
---

# Separate Timers

## Problem

A job has to run every night or every hour.

## Context

The job needs nothing from other jobs.

## Forces

- Very simple vs. nobody sees the whole.

## Solution

Give each job its own time. Decide what happens when the last run is not finished yet: wait, skip or stop the old one. Let someone know when a run failed, and also when a run did not start at all.

## Architecture

```text
02:00 → job A          03:00 → job B          (A and B do not need each other)
```

## Advantages

- Every system can do it, without an extra product.
- A problem with one job does not touch the others.

## Disadvantages

- No overview of all jobs in one place.
- Running again after a failure is done by hand.

## Risks

- Jobs start to depend on each other without anyone noticing; see [[Guessing When the Previous Step Is Done]].
- A run is skipped, or starts twice.

## When to Use

- A few jobs that do not need each other.

## When Not to Use

- A job needs the result of another job → [[Workflow Inside the Platform]] or [[Separate Orchestrator]].

## Alternatives

[[Start When Data Arrives]].

## Examples

- Clean up old temporary files every night.

## Related Decisions

- [[Select Pipeline Orchestration]]
