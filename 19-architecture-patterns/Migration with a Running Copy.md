---
id: DA-PAT-0134
type: pattern
title: Migration with a Running Copy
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
version: 0.1.0
created: 2026-12-30
updated: 2026-12-30
sources:
  - "Microsoft, Migration execution, Cloud Adoption Framework, https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/migrate/execute-migration"
evidence:
  - {type: source-check, ref: "Microsoft, Migration execution, section 2.2", date: 2026-12-30, note: "Grade C, a supplier on a subject wider than its product. Supports: for a move with hardly any downtime, copy the data while the source works on, keep both the same, and switch at the end with a short interruption. Checked by an AI assistant."}
summary: Copy all data while the old system runs, keep the copy up to date, and then switch everybody in a few minutes.
aliases:
- Near-Zero Downtime Migration
- Online Data Migration
realizes:
- '[[Data Migration]]'
depends-on:
- '[[Change Data Capture]]'
no_example_product: It is a way to plan the work. The tools are the ones that you already have.
---

# Migration with a Running Copy

## Problem

The old system may not stop for hours, and its data cannot be moved in parts.

## Context

Everything belongs together, and people work with it nearly all the time. A break of a few minutes is possible.

## Forces

- Hardly any interruption vs. more technology that has to work at the same time.

## Solution

Make a full copy in the new system while people work on in the old one. Then pass on every change, for example with [[Change Data Capture]], until the new system is only seconds behind. Compare the two for days or weeks. Choose a quiet moment, stop the old system, let the last changes arrive, compare once more, and switch. Decide beforehand who may call it off, and up to which moment you can go back.

## Architecture

```text
old system ── full copy ──────────► new system
     └────── every change since ──►     │ compare
quiet moment: stop old → last changes → compare → switch
```

## Advantages

- People notice only a few minutes.
- You can compare with real data for a long time before the switch.

## Disadvantages

- Passing on changes between two different structures is hard to build and to test.
- Still one switch for everybody.

## Risks

- A change is missed, and nobody notices without a comparison.
- After the switch, new data exists only in the new system. Going back then needs a stream of changes in the other direction.

## When to Use

- The system may stop for minutes but not for hours, and the data cannot be split.

## When Not to Use

- A quiet weekend is available → [[Big Bang Data Migration]]. That is simpler.
- The data can be split → [[Phased Data Migration]], which has less at stake each time.

## Alternatives

[[Big Bang Data Migration]]; [[Phased Data Migration]].

## Examples

- A hospital copies its planning system in advance, and switches in ten minutes on a Sunday night.

## Related Decisions

- [[Select Data Migration Approach]]
