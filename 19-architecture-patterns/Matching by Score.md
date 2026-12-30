---
id: DA-PAT-0079
type: pattern
title: Matching by Score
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
  - "Splink documentation, Probabilistic vs Deterministic linkage, https://moj-analytical-services.github.io/splink/topic_guides/theory/probabilistic_vs_deterministic.html"
  - "Doidge, Christen & Harron, Quality assessment in data linkage, UK Government Analysis Function and Office for National Statistics, 2021, https://www.gov.uk/government/publications/joined-up-data-in-government-the-future-of-data-linking-methods/quality-assessment-in-data-linkage"
  - "Winkler, Overview of Record Linkage and Current Research Directions, U.S. Census Bureau, Research Report Series, Statistics 2006-2, https://www.census.gov/content/dam/Census/library/working-papers/2006/adrm/rrs2006-02.pdf"
  - "Splink documentation, What are Blocking Rules?, https://moj-analytical-services.github.io/splink/topic_guides/blocking/blocking_rules.html"
evidence:
  - {type: source-check, ref: "Splink, Probabilistic vs Deterministic linkage", date: 2026-12-24, note: "Grade A for Splink, grade C in general. Supports: all fields together give a probability, and you choose the limit yourself: a high limit for few false matches, a low limit for few missed matches. Checked by an AI assistant."}
  - {type: source-check, ref: "Doidge, Christen & Harron 2021", date: 2026-12-24, note: "Grade B. Supports: score-based methods and machine learning; good examples for learning are rare and may not represent the rest; the quality of the data matters more than the method. Checked by an AI assistant."}
  - {type: source-check, ref: "Winkler 2006", date: 2026-12-24, note: "Grade B. Supports: two limits divide pairs into matches, no matches, and a middle group for people to judge. Checked by an AI assistant."}
  - {type: source-check, ref: "Splink, What are Blocking Rules?", date: 2026-12-24, note: "Grade A for Splink, grade C in general. Supports: a million records give about 500 billion pairs, so you compare only pairs that already have something in common. Checked by an AI assistant."}
  - {type: source-check, ref: "Splink documentation, What are Blocking Rules?, on several rules", date: 2026-12-30, note: "Grade A for Splink, grade C in general. Supports: with one way to choose pairs, a typing mistake in that field hides a match; a second way still finds it. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/223", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Give each pair of records points for what agrees and what differs, and link them above a limit that you choose.
realizes:
- '[[Record Matching]]'
aliases:
- Probabilistic Matching
- Fuzzy Matching
- Machine-Learned Matching
---

# Matching by Score

## Problem

The records are full of typing mistakes, old addresses and empty fields. No simple rule finds them all.

## Context

Large lists of people or companies from different sources, without a shared number.

## Forces

- Finding more matches vs. explaining each one.

## Solution

Compare several fields. Agreement on something rare, such as an unusual last name, counts for more than agreement on something common, such as the city. Add up the points. Choose two limits: above the high one is a match, below the low one is not, and in between a person decides. The points can be set by statistics, or learned from pairs that people have judged. Compare only pairs that share something, such as the postcode or the first letters of the name. Otherwise there are far too many pairs. Choose the pairs in several ways, for example by name and also by postcode, or a typing mistake in the name hides a match. Save the score and the version of the model with each link, so that you can explain it later.

## Architecture

```text
Pairs that share something → compare each field → add up points
   above the high limit → link
   in between           → a person decides
   below the low limit  → no link
```

## Advantages

- Still finds a match when one field is wrong or empty.
- You can move the limit when the use changes.

## Disadvantages

- Harder to explain than a rule.
- Needs somebody who understands it, and regular tests.

## Risks

- Nobody knows how many matches are missed, because nobody sees them. Test with pairs of which you know the answer.
- A chain grows: A looks like B, and B looks like C, so A and C become one person. Look at the largest groups by hand.
- Names from some languages are matched less well than others. Measure this per group.

## When to Use

- Rules miss too many matches in a test with real records.

## When Not to Use

- The list is small enough for people to go through.
- Every link must be explained by one simple rule.

## Alternatives

[[Matching with Fixed Rules]].

## Examples

- A statistics office links two surveys without a shared number.

## Related Decisions

- [[Select Record Matching Approach]]
