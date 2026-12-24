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
version: 0.2.1
created: 2026-09-29
updated: 2026-12-24
sources:
  - "AWS Prescriptive Guidance, Best practices for cutting over network traffic during a migration, Cutover stage, https://docs.aws.amazon.com/prescriptive-guidance/latest/best-practices-migration-cutover/cutover-stage.html"
evidence:
  - {type: source-check, ref: "AWS, Cutover stage, phased approach", date: 2026-12-23, note: "Grade B. Supports: moving in steps lowers the risk, affects fewer users and is easier to roll back. Written about moving traffic of whole applications, not about waves of data or keeping source and target in sync. Checked by an AI assistant."}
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

Partition the data into waves. For each wave: migrate, reconcile, switch users/processes. Keep source and target synchronised (e.g. [[Change Data Capture]] or dual write) for data shared across waves.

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
