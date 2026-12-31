---
id: DA-PAT-0141
type: pattern
title: Dated Copy
domain: Data Modeling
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
created: 2026-12-31
updated: 2026-12-31
sources:
  - "Kimball Group, Periodic Snapshot Fact Tables, https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/periodic-snapshot-fact-table/"
evidence:
  - {type: source-check, ref: "Kimball Group, Periodic Snapshot Fact Tables", date: 2026-12-31, note: "Grade B, recognised authors. Supports: a table with one row for each period is a recognised form. It is about figures per period, and not about copies of a whole list. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/249", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Keep a copy of the data as it was at a few fixed moments, such as the last day of each year.
realizes:
- '[[Temporal Data Management]]'
aliases:
- Periodic Snapshot
- Yearly Copy
no_example_product: It is a way to keep your data, and works with any product.
---

# Dated Copy

## Problem

You want to know how things were on a certain date. Keeping every change would be a lot of work for one figure a year.

## Context

The dates are known beforehand, such as 1 January or the end of each month. Nobody asks what happened in between.

## Forces

- Little work vs. nothing about the days in between.

## Solution

Copy the data at each fixed moment, and add the date. Put the copies together in one table, with the date as a column, so that you can compare the years. Copy only the fields that you need. Let nobody change a copy afterwards. Write down how long you keep the copies.

## Architecture

```text
list of today → on 1 January → copy with the date 2027-01-01 → one table with all copies
```

## Advantages

- Everybody can read it: one date is one list.
- The daily system does not change.

## Disadvantages

- You cannot see what changed between two moments, or when.
- Copies of large tables take much space.

## Risks

- Somebody forgets the copy, and that moment is gone for good. Let a program do it, or put it in two calendars.
- The copies hold personal data that you should have deleted. Leave out names when you only count.

## When to Use

- How many members each choir had on 1 January.
- The stock at the end of each month.

## When Not to Use

- You need to know the state at any moment → [[System-Versioned History Table]].
- A sale has to keep the segment that the customer had that day → [[Slowly Changing Dimension Type 2]].

## Alternatives

[[Slowly Changing Dimension Type 2]]; [[System-Versioned History Table]].

## Examples

- A sports association counts its members per club every first of January, and keeps that list with the date.

## Related Decisions

- [[Select Historical Data Strategy]]
