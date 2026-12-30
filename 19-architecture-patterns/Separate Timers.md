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
version: 0.3.0
created: 2026-12-24
updated: 2026-12-30
sources:
  - "Google, Site Reliability Engineering, chapter 24: Distributed Periodic Scheduling with Cron, https://sre.google/sre-book/distributed-periodic-scheduling/"
  - "Kubernetes documentation, CronJob, https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/"
  - "Linux man-pages, cron(8), https://man7.org/linux/man-pages/man8/cron.8.html"
evidence:
  - {type: source-check, ref: "Google SRE book, chapter 24", date: 2026-12-24, note: "Grade B. Supports: a timer can skip a run or start it twice; which of the two is worse depends on the job, and the owner should watch the result. Checked by an AI assistant."}
  - {type: source-check, ref: "Kubernetes documentation, CronJob", date: 2026-12-24, note: "Grade A for this product. Supports: what happens when a run is not finished before the next one starts is a choice, and jobs should be safe to repeat. Checked by an AI assistant."}
  - {type: source-check, ref: "cron(8), description", date: 2026-12-30, note: "Grade A for this scheduler. Supports: it treats the change to and from summer time in a special way, runs skipped jobs at once and avoids running the same job twice. Other schedulers may not. Checked by an AI assistant."}
  - {type: source-check, ref: "Google, Site Reliability Engineering, chapter 24, on spikes", date: 2026-12-30, note: "Grade B. Supports: when many teams start their daily job at midnight, the load has large peaks; spreading the times helps. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/223", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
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

Give each job its own time. Spread the times, and do not start everything at midnight. Decide what happens when the last run is not finished yet: wait, skip or stop the old one. Let someone know when a run failed, and also when a run did not start at all. Find out what your scheduler does when summer time starts or ends. If you do not know, choose a time outside those hours, or let the scheduler use UTC.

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
- A run is skipped, or starts twice. This can happen in the nights when summer time starts and ends: one hour does not exist, and another comes twice.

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
