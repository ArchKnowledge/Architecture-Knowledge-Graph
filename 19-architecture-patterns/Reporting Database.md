---
id: DA-PAT-0126
type: pattern
title: Reporting Database
domain: Data Platforms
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
  - "Fowler, Reporting Database, 2014, https://martinfowler.com/bliki/ReportingDatabase.html"
evidence:
  - {type: source-check, ref: "Fowler 2014", date: 2026-12-30, note: "Grade C. Supports: a copy with a structure made for reports, no load on the operational database, a nightly run is often enough, and the copy has to be kept up to date. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/201", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Copy the data for reports to one ordinary database, apart from the systems for daily work.
aliases:
- Reporting Copy
- Small Reporting Environment
realizes:
- '[[Data Platform]]'
---

# Reporting Database

## Problem

Reports slow down the systems for daily work, or need history that those systems do not keep. A complete data warehouse is more than a small organisation can look after.

## Context

Some systems, only tables, and an amount of data that one ordinary database can handle.

## Forces

- Little to look after vs. room to grow.

## Solution

Set up one ordinary relational database for reports. Fill it with a scheduled job, often each night. Give the tables a structure that suits the reports, such as a [[Dimensional Model]], and add new rows instead of overwriting, so that history stays. After each run, compare the numbers of rows and the totals with the source, and show in the reports how old the figures are. Test beforehand with your own data whether it is fast enough.

## Architecture

```text
System A ─┐
System B ─┼→ nightly job → reporting database → reports
System C ─┘
```

## Advantages

- The team already knows this kind of database.
- Daily work does not suffer from heavy reports.

## Disadvantages

- The figures are as old as the last run.
- It becomes slow when the amount of data grows a lot.

## Risks

- It grows into a warehouse without rules, owners or checks. Agree on those from the start, and measure each year whether it is still fast enough.
- History keeps personal data too. Agree on how long you keep it; see [[Deletion on Schedule]].

## When to Use

- A few systems, only tables, and a test shows that one ordinary database is fast enough.

## When Not to Use

- The amount of data or the number of users is too large for one ordinary database → [[Data Warehouse]].
- Documents, images or sensor files have to be stored as well → [[Data Lakehouse]] or [[Data Lake]].

## Alternatives

[[Data Warehouse]], [[Data Virtualization]].

## Examples

- A housing association copies three systems to one database each night, and makes its monthly reports on it.

## Related Decisions

- [[Select Data Platform Architecture]]
