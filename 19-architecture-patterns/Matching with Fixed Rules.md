---
id: DA-PAT-0078
type: pattern
title: Matching with Fixed Rules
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
  - "Microsoft, Dynamics 365 Customer Insights, Match conditions for data unification, https://learn.microsoft.com/en-us/dynamics365/customer-insights/data/data-unification-match-tables"
evidence:
  - {type: source-check, ref: "Splink, Probabilistic vs Deterministic linkage", date: 2026-12-24, note: "Grade A for Splink, grade C in general. Supports: rules are cheap to run and can give few false matches, but easily miss matches, and even a small list needs complex rules. Checked by an AI assistant."}
  - {type: source-check, ref: "Doidge, Christen & Harron 2021", date: 2026-12-24, note: "Grade B. Supports: rules are the most straightforward method; hospital data in England was linked in three steps with date of birth, postcode, sex and numbers. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Customer Insights, matching rules", date: 2026-12-24, note: "Grade A for this product, grade C in general. Supports: a rule combines conditions on fields; fields are first written in the same way; values such as a dummy phone number can be left out. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Match conditions for data unification, on precision", date: 2026-12-30, note: "Grade A for this product. Supports: you can set per field how much two values must resemble each other. Checked by an AI assistant."}
  - {type: source-check, ref: "Doidge, Christen & Harron 2021, on measures of accuracy", date: 2026-12-30, note: "Grade B. Supports: fewer missed matches usually means more wrong links, and the other way round. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/223", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Link records when they meet one of a few written rules, such as the same date of birth, postcode and last name.
realizes:
- '[[Record Matching]]'
aliases:
- Deterministic Matching
- Rule-Based Matching
no_example_product: It uses a function of software that you already have.
---

# Matching with Fixed Rules

## Problem

There is no shared number, but a person could say in one sentence when two records are the same.

## Context

Lists of fair quality, with a few fields that nearly always are filled in.

## Forces

- Easy to explain vs. blind to typing mistakes.

## Solution

Write the fields in the same way first: small letters, no dots, "street" and "st" alike. Then write a few rules, from strict to less strict. Each rule combines several fields. A rule can allow a small difference, such as one typing mistake in a name. Leave out values that mean nothing, such as a general phone number. Keep with each link which rule made it. Test the rules on a few hundred pairs that a person has judged. Measure how many links are wrong and how many matches you miss, because improving one usually makes the other worse.

## Architecture

```text
Clean the fields → rule 1: e-mail + last name
                 → rule 2: date of birth + postcode + last name
                 → no rule fits → not the same
```

## Advantages

- Anyone can read why two records were linked.
- Quick, and needs no special software.

## Disadvantages

- One typing mistake is enough to miss a match, unless the rule allows small differences.
- Each rule that is added makes the whole harder to understand.

## Risks

- A family shares an e-mail address, and becomes one person.
- Rules grow over the years, until nobody dares to change them.

## When to Use

- A test shows that a few rules find enough of the matches.

## When Not to Use

- Fields are often empty or spelled differently → [[Matching by Score]].

## Alternatives

[[Matching on a Shared Identifier]], if there is a good number.

## Examples

- A library links members of two branches by date of birth, postcode and last name.

## Related Decisions

- [[Select Record Matching Approach]]
