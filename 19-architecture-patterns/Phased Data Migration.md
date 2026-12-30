---
id: DA-PAT-0015
type: pattern
title: Phased Data Migration
domain: Data Migration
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
created: 2026-09-29
updated: 2026-12-30
sources:
  - "AWS Prescriptive Guidance, Best practices for cutting over network traffic during a migration, Cutover stage, https://docs.aws.amazon.com/prescriptive-guidance/latest/best-practices-migration-cutover/cutover-stage.html"
  - "AWS Prescriptive Guidance, Portfolio playbook for AWS large migrations, Task 5: Defining the wave planning process, https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-portfolio-playbook/wave-planning.html"
evidence:
  - {type: source-check, ref: "AWS, Cutover stage, phased approach", date: 2026-12-23, note: "Grade B. Supports: moving in steps lowers the risk, affects fewer users and is easier to roll back. Written about moving traffic of whole applications, not about waves of data or keeping source and target in sync. Checked by an AI assistant."}
  - {type: source-check, ref: "AWS Prescriptive Guidance, Wave planning", date: 2026-12-30, note: "Grade C, a supplier, written about moving applications. Supports: small first waves, and simple parts that are not critical before the others. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/227", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Migrate data in successive waves (by product, region or entity), with source and target coexisting and synchronised during the transition.
aliases:
- Incremental Migration
- Trickle Migration
realizes:
- '[[Data Migration]]'
alternative-to:
- '[[Big Bang Data Migration]]'
depends-on:
- '[[Change Data Capture]]'
no_example_product: It is a way to plan the work. The tools are the ones that you already have.
---

# Phased Data Migration

## Problem

A single cut-over is too risky or impossible within the available downtime.

## Context

Large or business-critical migrations; systems that can coexist.

## Forces

- Risk reduction vs. cost and complexity of coexistence.

## Solution

Partition the data into waves. Start with a small, simple part that is not critical, and learn from it. For each wave: migrate, reconcile, switch users/processes. Keep source and target synchronised (e.g. [[Change Data Capture]] or dual write) for data shared across waves. Agree for each kind of data which system leads while both are running.

## Architecture

```text
Legacy ──wave 1..n migration──▶ Target
   ▲  ◀──── synchronisation (bidirectional where needed) ────┘
```

## Advantages

- Smaller blast radius; learning between waves.

## Disadvantages

- Coexistence complexity; longer total duration; temporary interfaces.

## Risks

- Synchronisation errors; wave boundaries that cut through shared entities.

## When to Use

- High risk, limited downtime, separable data.

## When Not to Use

- Tightly coupled data that cannot be partitioned; small volumes.

## Alternatives

[[Big Bang Data Migration]].

## Examples

- Migrating policies product line by product line.

## Related Decisions

- [[Select Data Migration Approach]]
