---
id: DA-PAT-0075
type: pattern
title: Old Data Kept in Place
domain: Data Lifecycle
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
  - "PostgreSQL documentation, Table Partitioning, https://www.postgresql.org/docs/current/ddl-partitioning.html"
evidence:
  - {type: source-check, ref: "PostgreSQL, Table Partitioning", date: 2026-12-24, note: "Grade A for PostgreSQL. Supports: a table can be divided by time; queries then skip the parts that they do not need, and an old part can be removed or taken apart in one step. Checked by an AI assistant."}
  - {type: source-check, ref: "PostgreSQL documentation, Table Partitioning, on skipping parts", date: 2026-12-30, note: "Grade A for PostgreSQL. Supports: the database skips a part only when the conditions of the question show that nothing in it can match. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/213", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Keep old data in the same system, but divided by age, so that daily work is not slowed down and a whole period can be removed at once.
realizes:
- '[[Data Lifecycle]]'
aliases:
- Time Partitioning
- Partitioning by Date
no_example_product: It is a way to plan the work. The tools are the ones that you already have.
---

# Old Data Kept in Place

## Problem

People still look at old data regularly, but daily work gets slower with each year that is added.

## Context

Databases with orders, measurements or bookings, where most questions are about recent data.

## Forces

- Everything at hand vs. speed for daily work.

## Solution

Divide the table by month or year. The database then opens only the parts that a question is about. Show recent data first, and older data only when somebody asks for it. Give fewer people access to old personal data. At the end of the period, remove a whole part in one step.

## Architecture

```text
Orders 2026 | Orders 2025 | Orders 2024 | Orders 2019 → end of the period → removed in one step
     ↑ daily work            ↑ on request
```

## Advantages

- Nothing changes for the user, and answers stay quick.
- Removing a year takes seconds.

## Disadvantages

- Stays on expensive storage.
- Questions about all years stay slow, and so do questions that do not say which date they are about. The database then opens every part.

## Risks

- The data is divided by the wrong date. Use the date on which the period starts, or the date that most questions use.
- Because it is still there, nobody asks whether it may be.

## When to Use

- There is a duty or a purpose to keep data, and people need it regularly or at once.

## When Not to Use

- Hardly anybody looks at it → [[Separate Archive]].
- Each record has its own end date. Then a whole part can never go at once.

## Alternatives

Copy old data to the data platform, and delete it from the system in use.

## Examples

- A bank shows customers their payments of the last years at once. Each January, the oldest year is removed.

## Related Decisions

- [[Select Retention and Archiving Approach]]
