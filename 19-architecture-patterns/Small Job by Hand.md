---
id: DA-PAT-0139
type: pattern
title: Small Job by Hand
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
version: 0.1.0
created: 2026-12-31
updated: 2026-12-31
sources:
  - "Google, Site Reliability Engineering, chapter 5, Eliminating Toil, https://sre.google/sre-book/eliminating-toil/"
  - "Paulsen, Overgaard and Lauritsen, Quality of Data Entry Using Single Entry, Double Entry and Automated Forms Processing, 2012, https://doi.org/10.1371/journal.pone.0035087"
  - "Gibson et al., Is double data entry necessary? The CHART trials, 1994, https://doi.org/10.1016/0197-2456(94)90005-1"
evidence:
  - {type: source-check, ref: "Google, Site Reliability Engineering, chapter 5, definition of toil", date: 2026-12-31, note: "Grade C, the experience of one large company. Supports: work that you do for the first or second time is not the repeated work that is worth automating. Checked by an AI assistant."}
  - {type: source-check, ref: "Paulsen et al. 2012, abstract", date: 2026-12-31, note: "Grade B; only the abstract was read. Supports: single entry gave 0.37 wrong fields per 1,000, and entry by two people 0.046. About forms of patients. Checked by an AI assistant."}
  - {type: source-check, ref: "Gibson et al. 1994, abstract", date: 2026-12-31, note: "Grade B; only the abstract was read. Contradicts in part: a second entry found hardly more mistakes, 15 against 14 per 10,000 fields. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/247", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Do a small job that comes up once or rarely with your own hands, with a written list of steps and a second person who checks.
realizes:
- '[[Data Integration]]'
- '[[Data Migration]]'
- '[[Record Matching]]'
aliases:
- Manual Export
- Type It Over
- One-Time Job
no_example_product: It is work for people, with the programs that they already have.
---

# Small Job by Hand

## Problem

Some data has to be moved, copied or compared. Building something for it would take longer than the work itself.

## Context

It is needed once, or a few times a year. One or two people can finish it in hours or a few days.

## Forces

- Ready this week vs. mistakes that people make.

## Solution

Write down the steps, so that somebody else can do it next time. Keep a copy of the data as it was. Let one person do the work and another check it. For figures and codes that matter, let the second person type them again without looking, and compare the two. Count the records and add up an amount before and after. Write down who did it, when, and what was strange.

## Architecture

```text
copy of the old data → person 1 does the steps → person 2 checks → counts and totals agree → done
```

## Advantages

- Nothing to build or to maintain.
- People notice strange records that a program would pass on.

## Disadvantages

- It takes the same time again each time.
- It depends on people who know the data.

## Risks

- A small mistake slips in and nobody sees it. That is why the counts and the second person are part of the job.
- It is needed more and more often. When it comes back each month, build something.
- Loose files with personal data stay behind. Use a protected place, and delete them afterwards.

## When to Use

- Two hundred members go to another program.
- A figure is needed twice a year for a report.
- Two short lists have to become one.

## When Not to Use

- It comes back every week or month → [[Batch Extract-Transform-Load]].
- Another organisation needs it regularly → [[File Exchange]].
- There are more records than two people can check in a few days.

## Alternatives

[[Batch Extract-Transform-Load]] for copying; [[Matching with Fixed Rules]] for comparing; [[Big Bang Data Migration]] for moving.

## Examples

- Two choirs merge. The secretaries go through both lists of members together in one evening, and mark who is on both.

## Related Decisions

- [[Select Data Integration Style]]
- [[Select Data Migration Approach]]
- [[Select Record Matching Approach]]
