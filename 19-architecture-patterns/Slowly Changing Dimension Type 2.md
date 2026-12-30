---
id: DA-PAT-0003
type: pattern
title: Slowly Changing Dimension Type 2
domain: Analytics & BI
layer:
- logical
status: proposed
quality: draft
confidence: high
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.5.0
created: 2026-09-29
updated: 2026-12-30
sources:
  - "Kimball Group, Type 2: Add New Row, Dimensional Modeling Techniques, https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/type-2/"
evidence:
  - {type: source-check, ref: "Kimball Group, Type 2", date: 2026-12-23, note: "Grade A: the makers of the method. Supports: a new row per change with a new surrogate key, facts that use the key valid at that time, effective and expiration dates and a current-row indicator. No archived copy saved yet. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.5.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/197", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: In a dimensional model, preserve history of dimension attributes by inserting a new dimension row with its own surrogate key and effective period for each change.
aliases:
- SCD2
- SCD Type 2
realizes:
- '[[Temporal Data Management]]'
part-of:
- '[[Layered Data Refinement]]'
no_example_product: It is a way to design your data or software, and works with any product.
---

# Slowly Changing Dimension Type 2

## Problem

Analytical facts must be reported against the dimension attributes that were valid when the fact occurred (e.g. customer segment at sale time).

## Context

Data warehouses and marts that use a [[Dimensional Model]].

## Forces

- Reports need both "as was" and sometimes "as is" views.
- Fact tables should join simply to dimensions.

## Solution

On change of a tracked attribute, expire the current dimension row (`effective_to`, `is_current = false`) and insert a new row with a new surrogate key. Facts reference the surrogate key valid at the fact's time.

## Architecture

```text
dim_customer(sk, customer_bk, segment, effective_from, effective_to, is_current)
fact_sales(customer_sk → dim_customer.sk, date_sk, amount)
```

## Advantages

- Simple, well-known, tool-supported.
- Fast "as was" reporting.

## Disadvantages

- Typically single time dimension; backdated corrections are awkward.
- Dimension growth with volatile attributes.

## Risks

- Tracking too many attributes explodes dimension size.
- Late-arriving facts can bind to the wrong version.
- A corrected typing error looks like a real change, and becomes history. Overwrite corrections, and add a new row only when something really changed. Let the source say which of the two it is.
- Old versions keep personal data. A request for erasure (article 17 of the [[GDPR]]) can also concern them, so plan how to delete or change old versions.

## When to Use

- Analytical history of descriptive attributes.

## When Not to Use

- Operational reconstruction, or reports that must be reproducible exactly → [[System-Versioned History Table]], or [[Bitemporal Data Model]] when corrections are backdated.

## Alternatives

SCD Type 1 (overwrite), SCD Type 4 (history table), [[Bitemporal Data Model]].

## Examples

- Sales by customer segment as the segment was at sale time.

## Related Decisions

- [[Select Historical Data Strategy]]
