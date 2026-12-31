---
id: DA-PAT-0140
type: pattern
title: One Shared Spreadsheet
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
version: 0.1.0
created: 2026-12-31
updated: 2026-12-31
sources:
  - "Microsoft, Using Access or Excel to manage your data, https://support.microsoft.com/en-us/office/using-access-or-excel-to-manage-your-data-09576147-47d1-4c6f-9312-e825227fcaea"
  - "Panko, Spreadsheet Errors: What We Know. What We Think We Can Do, 2008, https://arxiv.org/abs/0802.3457"
  - "Broman and Woo, Data Organization in Spreadsheets, https://kbroman.org/dataorg/"
evidence:
  - {type: source-check, ref: "Microsoft, Using Access or Excel, flat versus relational data", date: 2026-12-31, note: "Grade C, a supplier about its own products. Supports: a simple list with one line per customer suits a spreadsheet, and data that needs several tables suits a database. Checked by an AI assistant."}
  - {type: source-check, ref: "Panko 2008, abstract", date: 2026-12-31, note: "Grade B; only the abstract was read. Supports: research agrees that mistakes in spreadsheets are common and not trivial. Checked by an AI assistant."}
  - {type: source-check, ref: "Broman and Woo, Data Organization in Spreadsheets", date: 2026-12-31, note: "Grade B, recognised authors. Supports: one thing in a cell, dates as YYYY-MM-DD, no calculations in the raw data, and backups. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/247", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Keep one simple list in one shared spreadsheet, instead of a database with an application around it.
realizes:
- '[[Data Store]]'
aliases:
- Spreadsheet as Data Store
- Simple List
no_example_product: Every office package has one.
---

# One Shared Spreadsheet

## Problem

A few people need to keep one simple list. A database would also need screens, somebody to maintain it, and time to build.

## Context

One line per item, a few thousand lines at most, and no other system that reads it.

## Forces

- Ready today vs. nothing that stops a wrong entry.

## Solution

Use one shared file, not copies by e-mail. Put one thing in each cell and one item on each line. Write dates as 2026-12-31. Let the spreadsheet refuse wrong values where it can, for example with a list to choose from. Keep calculations on another sheet than the data. Give only the people who need it the right to change it. Make sure that you can go back to an older version.

## Architecture

```text
a few people → one shared file: one line per item → another sheet with totals
```

## Advantages

- Everybody knows how it works.
- Nothing to build.

## Disadvantages

- It hardly guards any rules, such as a member number that may exist only once.
- You cannot easily see who changed what, or give somebody the right to see only some lines.

## Risks

- Somebody sorts one column, and every line is wrong from then on.
- Mistakes in formulas are common. Let a second person look at the ones that matter.
- Codes lose their leading zeros. Store codes as text.
- The file with personal data is shared with too many people, or copied.

## When to Use

- One simple list that a few people change now and then.
- To find out what you need, before you have something built.

## When Not to Use

- You need several lists that refer to each other, such as customers and their orders → [[Relational Database]].
- Another system has to read or change it → [[Relational Database]].
- The data is sensitive, such as health data, and you must show who saw it.

## Alternatives

[[Relational Database]]; a ready-made program for the task, see [[Select Build or Buy]].

## Examples

- The volunteers of a library of things keep one list of three hundred tools, with who has borrowed which.

## Related Decisions

- [[Select Data Store]]
