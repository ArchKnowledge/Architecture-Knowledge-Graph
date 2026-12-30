---
id: DA-PAT-0102
type: pattern
title: Data Catalogue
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
  - "Halevy et al., Goods: Organizing Google's Datasets, SIGMOD 2016, https://research.google/pubs/goods-organizing-googles-datasets/"
  - "OpenMetadata documentation, version 2.1, Data Discovery, https://docs.open-metadata.org/latest/how-to-guides/data-discovery"
  - "Microsoft, Learn about Microsoft Purview Unified Catalog, https://learn.microsoft.com/en-us/purview/unified-catalog"
  - "OpenMetadata documentation, Auto-Classification, https://docs.open-metadata.org/latest/how-to-guides/data-governance/classification/auto-classification"
evidence:
  - {type: source-check, ref: "Goods, SIGMOD 2016, abstract", date: 2026-12-24, note: "Grade B, a paper from practice by the makers; only the abstract was read. Supports: collecting metadata automatically from many systems, so that people can find, watch, describe and relate data sets. Checked by an AI assistant."}
  - {type: source-check, ref: "OpenMetadata, Data Discovery", date: 2026-12-24, note: "Grade C, the documentation of a product. Supports: one catalogue that collects metadata about all data, with search and filters. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Purview Unified Catalog", date: 2026-12-24, note: "Grade C, a supplier. Supports: a catalogue product can be stopped. This one is being retired and is in maintenance mode until 12 November 2027. Checked by an AI assistant."}
  - {type: source-check, ref: "OpenMetadata documentation, Auto-Classification", date: 2026-12-30, note: "Grade A for this product. Supports: a catalogue can suggest which columns contain personal data, from their names and from sample records. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/225", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Use a product that collects technical facts from all systems by itself, and lets people add the meaning.
realizes:
- '[[Metadata]]'
supported-by:
- '[[Metadata Harvesting]]'
aliases:
- Data Catalog
- Metadata Catalogue
---

# Data Catalogue

## Problem

There are hundreds of tables in many systems. No list by hand can keep up.

## Context

Many teams that make and use data.

## Forces

- Always current for technical facts vs. meaning that only people can add.

## Solution

Collect tables, columns and use automatically; see [[Metadata Harvesting]]. Let the people who know the data add the meaning and the owner, starting with what is used most. Offer search, and show where data comes from. Look regularly at searches that found nothing, because they show what is missing. Put it in the way of daily work, for example where people ask for access. Check beforehand that you can take your descriptions with you to another product.

## Architecture

```text
databases, pipelines, reports → collected every night ─┐
owners and experts → meaning, owner, rules            ─┴→ catalogue → search, origin, ask for access
```

## Advantages

- Technical facts are current without work by hand.
- Shows what is affected when a table changes.

## Disadvantages

- A product to pay for or maintain, with a connection to each system.
- Adding the meaning remains work for people.

## Risks

- Thousands of tables without an explanation; see [[Catalogue That Nobody Uses]].
- The supplier stops the product.
- The catalogue shows where sensitive data is. Limit who sees that.
- The product suggests which columns contain personal data, and people trust it blindly. Let a person confirm each suggestion. No suggestion does not mean that there is no personal data.

## When to Use

- Many systems that change often, and people from many teams who search.

## When Not to Use

- A few dozen data sets that do not change much → [[Shared List of Data Sets]].

## Alternatives

[[Shared List of Data Sets]]; [[Connected Catalogues]].

## Examples

- An analyst searches for "turnover", sees which of nine tables is approved, and asks for access there.

## Related Decisions

- [[Select Metadata Catalogue Approach]]
