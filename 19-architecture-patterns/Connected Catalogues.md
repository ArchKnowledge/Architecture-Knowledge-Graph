---
id: DA-PAT-0103
type: pattern
title: Connected Catalogues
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
version: 0.1.0
created: 2026-12-24
updated: 2026-12-24
sources:
  - "W3C, Data Catalog Vocabulary (DCAT) Version 3, https://www.w3.org/TR/vocab-dcat-3/"
evidence:
  - {type: source-check, ref: "W3C, DCAT 3, abstract and overview", date: 2026-12-24, note: "Grade A. Supports: a common way to describe data sets, so that separate catalogues can be searched and combined together, while each publishes its own. Checked by an AI assistant."}
summary: Let each organisation or part keep its own catalogue, and make them searchable together with one common description.
realizes:
- '[[Metadata]]'
aliases:
- Federated Catalogues
- Catalogue of Catalogues
---

# Connected Catalogues

## Problem

Several parts already have a catalogue, and none of them wants to give it up. People still have to search everywhere.

## Context

A group of companies, a government, or departments with their own platform.

## Forces

- Everybody keeps their own tool vs. agreements about what an entry contains.

## Solution

Agree on a small set of facts that every entry has, and on the words for it. Use a standard, such as DCAT. Each catalogue publishes its entries in that form. One search page collects them, and sends people on to the catalogue where the data belongs. Give each data set one fixed number, so that it does not appear twice.

## Architecture

```text
catalogue A ─┐
catalogue B ─┼→ common form (such as DCAT) → one search page → back to A, B or C
catalogue C ─┘
```

## Advantages

- No large move to one product.
- Descriptions are maintained by the people who know the data.

## Disadvantages

- Only the common facts can be searched together.
- Somebody has to maintain the agreements.

## Risks

- One catalogue is well filled and another is empty, so the search gives a wrong picture.

## When to Use

- Several catalogues that will remain.

## When Not to Use

- One organisation that still has to begin → [[Shared List of Data Sets]] or [[Data Catalogue]].

## Alternatives

Move everything to one [[Data Catalogue]].

## Examples

- A country shows the open data of all its cities on one page.

## Related Decisions

- [[Select Metadata Catalogue Approach]]
