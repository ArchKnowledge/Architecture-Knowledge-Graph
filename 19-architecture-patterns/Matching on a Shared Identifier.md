---
id: DA-PAT-0077
type: pattern
title: Matching on a Shared Identifier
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
  - "GLEIF, Introducing the Legal Entity Identifier (LEI), https://www.gleif.org/en/about-lei/introducing-the-legal-entity-identifier-lei"
  - "Doidge, Christen & Harron, Quality assessment in data linkage, UK Government Analysis Function and Office for National Statistics, 2021, https://www.gov.uk/government/publications/joined-up-data-in-government-the-future-of-data-linking-methods/quality-assessment-in-data-linkage"
evidence:
  - {type: source-check, ref: "GLEIF, Introducing the LEI", date: 2026-12-24, note: "Grade A for the LEI. Supports: a recognised code exists for legal entities in which each code stands for one entity only. Checked by an AI assistant."}
  - {type: source-check, ref: "Doidge, Christen & Harron 2021", date: 2026-12-24, note: "Grade B. Supports: a number such as the NHS number is used in matching, but numbers can contain errors too, and the records that have one may differ from the rest. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/223", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Link records that carry the same number from a recognised body, such as a company registration number.
realizes:
- '[[Record Matching]]'
depends-on:
- '[[Natural Identifier]]'
aliases:
- Exact Matching
- Identifier Matching
no_example_product: It uses a function of software that you already have.
---

# Matching on a Shared Identifier

## Problem

Names are written in many ways, while a number for the same thing may already be in both records.

## Context

Companies, products, books, vehicles and patients often have a number from a recognised body.

## Forces

- A number is clear vs. it can be missing or wrong.

## Solution

Compare the numbers after removing spaces and dots. Remove leading zeros only if they mean nothing in that number, because otherwise 0123 and 123 seem the same. Test the check digit if there is one. Compare one other field as well, such as the name, and set the pair aside when that is completely different. Records without a number need another method.

## Architecture

```text
Record A (number) ─┐
                   ├─ same number? → does the name fit too? → yes → link
Record B (number) ─┘                                       → no  → a person looks at it
```

## Advantages

- Simple, quick and easy to explain.
- Hardly any false matches, if the number is good.

## Disadvantages

- Finds nothing where the number is missing.

## Risks

- People fill in a made-up number, such as 999999999, because the field is mandatory. All those records then become one customer. Count beforehand how often each number occurs: one that occurs hundreds of times was probably made up.
- The number belongs to something else than you think, such as a whole company instead of one branch.
- For people, the law may forbid you to use a national number.

## When to Use

- Nearly every record has the number, and you have checked how often it is wrong.

## When Not to Use

- The number is your own, and each system gives out a different one.

## Alternatives

[[Matching with Fixed Rules]], also for the records without a number.

## Examples

- Two departments compare their suppliers by the number in the trade register.

## Related Decisions

- [[Select Record Matching Approach]]
