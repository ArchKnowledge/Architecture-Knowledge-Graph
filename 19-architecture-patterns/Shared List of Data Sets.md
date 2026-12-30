---
id: DA-PAT-0101
type: pattern
title: Shared List of Data Sets
domain: Metadata Management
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
  - "UK Government Data Quality Hub, The Government Data Quality Framework: guidance, https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance"
  - "Gebru et al., Datasheets for Datasets, Communications of the ACM, 2021, https://arxiv.org/abs/1803.09010"
evidence:
  - {type: source-check, ref: "GOV.UK, Data Quality Framework guidance, metadata section", date: 2026-12-24, note: "Grade B. Supports: a small set of facts per data set, such as name, content, period and frequency, helps people to find and understand it, and saves searching. Checked by an AI assistant."}
  - {type: source-check, ref: "Gebru et al., Datasheets for Datasets", date: 2026-12-30, note: "Grade B, written for machine learning. Supports: one of the questions for describing a data set is for which tasks it should not be used. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/225", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Keep one simple list with a few facts about each important data set, and a person who answers questions.
realizes:
- '[[Metadata]]'
aliases:
- Data Set Register
- Data Inventory
no_example_product: It uses a function of software that you already have.
---

# Shared List of Data Sets

## Problem

People ask around for weeks before they find data that already exists.

## Context

A limited number of data sets that do not change every week.

## Forces

- Ready this month vs. maintained by hand.

## Solution

Make a list that everybody may read. Start with the data sets that people ask for most. Write down for each: the name, what it is about, which period, how often it is updated, what it is not suitable for, who may use it, and whom to ask. Let the [[Data Owner]] confirm the entry each year, and show the date of the last confirmation. Clearly mark an entry that nobody has confirmed for a year.

## Architecture

```text
name | about | period | updated | who may use it | whom to ask | confirmed on
```

## Advantages

- Starts at once, without a product.
- Shows what people really search for, before you buy something.

## Disadvantages

- Maintained by hand, so it stays small.
- Shows no columns, and no origin of data.

## Risks

- After a year, nobody knows whether it is still right.

## When to Use

- Up to some dozens of data sets that do not change much.

## When Not to Use

- Tables change every week, or there are hundreds → [[Data Catalogue]].

## Alternatives

[[Descriptions Beside the Data]]; [[Data Catalogue]].

## Examples

- A municipality lists its forty most used data sets, each with a contact person.

## Related Decisions

- [[Select Metadata Catalogue Approach]]
