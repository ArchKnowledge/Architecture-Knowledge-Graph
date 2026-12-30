---
id: DA-PAT-0080
type: pattern
title: Human Review of Doubtful Matches
domain: Master Data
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
  - "Doidge, Christen & Harron, Quality assessment in data linkage, UK Government Analysis Function and Office for National Statistics, 2021, https://www.gov.uk/government/publications/joined-up-data-in-government-the-future-of-data-linking-methods/quality-assessment-in-data-linkage"
  - "Winkler, Overview of Record Linkage and Current Research Directions, U.S. Census Bureau, Research Report Series, Statistics 2006-2, https://www.census.gov/content/dam/Census/library/working-papers/2006/adrm/rrs2006-02.pdf"
evidence:
  - {type: source-check, ref: "Doidge, Christen & Harron 2021", date: 2026-12-24, note: "Grade B. Supports: people judge the difficult pairs; it costs a lot of time, and people only do better than a program if they get to see more information; it finds false links better than missed ones. Checked by an AI assistant."}
  - {type: source-check, ref: "Winkler 2006", date: 2026-12-24, note: "Grade B. Supports: pairs between two limits go to a person, and good software makes that work much smaller. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/223", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Let a person decide about the pairs that a program is not sure of, with enough information to do it well.
realizes:
- '[[Record Matching]]'
supported-by:
- '[[Data Steward]]'
aliases:
- Clerical Review
- Match Review
- Manual Matching
no_example_product: It divides work between people. No product does that.
---

# Human Review of Doubtful Matches

## Problem

Some pairs could go either way, and a wrong choice does harm.

## Context

An addition to matching by number, rules or score. Often the work of a [[Data Steward]].

## Forces

- Care vs. time.

## Solution

Send only the doubtful pairs to a person, those with the most effect first. Show both records side by side, with the fields that differ, and give access to more information, such as the original letter. Do not show the score of the program until the person has chosen, because people tend to follow it. Offer three answers: the same, not the same, and cannot tell. "Cannot tell" means that the records stay apart. Remember the answer, so that the same pair does not come back, and use the answers to improve the rules.

## Architecture

```text
Program not sure → list for a person → the same / not the same / cannot tell → remembered → rules improved
```

## Advantages

- Fewer mistakes where they do the most harm.
- The answers show what the rules do wrong.

## Disadvantages

- Costs time every week.
- Shows false matches, but hardly ever the missed ones.

## Risks

- The list grows faster than people can work, and is then approved without looking. Agree beforehand that the records stay apart in that case.
- Two people judge the same pair differently. Let some pairs be judged twice.

## When to Use

- A wrong match does real harm, such as showing data to the wrong person.

## When Not to Use

- A mistake is easily noticed and put right, such as in an estimate of the number of customers.

## Alternatives

Ask the person concerned, for example when a customer calls anyway.

## Examples

- A hospital lets two employees judge each doubtful pair before files are linked.

## Related Decisions

- [[Select Record Matching Approach]]
