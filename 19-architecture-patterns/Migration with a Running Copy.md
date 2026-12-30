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
version: 0.2.0
created: 2026-12-30
updated: 2026-12-30
sources:
  - "Microsoft, Migration execution, Cloud Adoption Framework, https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/migrate/execute-migration"
  - "PostgreSQL documentation, Logical Replication, Restrictions, https://www.postgresql.org/docs/current/logical-replication-restrictions.html"
  - "AWS, AWS DMS data validation, https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Validating.html"
evidence:
  - {type: source-check, ref: "Microsoft, Migration execution, section 2.2", date: 2026-12-30, note: "Grade C, a supplier on a subject wider than its product. Supports: for a move with hardly any downtime, copy the data while the source works on, keep both the same, and switch at the end with a short interruption. Checked by an AI assistant."}
  - {type: source-check, ref: "PostgreSQL documentation, Logical Replication, Restrictions", date: 2026-12-30, note: "Grade A for this product. Supports: changes of number counters are not passed on, so they have to be set before the switch. Checked by an AI assistant."}
  - {type: source-check, ref: "AWS, AWS DMS data validation", date: 2026-12-30, note: "Grade A for this product. Supports: a tool can compare each row in the source and the target, which takes extra work from both systems. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/227", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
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

Make a full copy in the new system while people work on in the old one. Then pass on every change, for example with [[Change Data Capture]], until the new system is only seconds behind. Check what the copy leaves out, such as the counters that give out new numbers. Compare the two for days or weeks: let a tool compare every row, and not only the totals. If that takes too long or slows down the systems, compare a sample. Choose a quiet moment, stop the old system, let the last changes arrive, compare once more, and switch. Decide beforehand who may call it off, and up to which moment you can go back.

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
