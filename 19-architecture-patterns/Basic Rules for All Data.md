---
id: DA-PAT-0153
type: pattern
title: Basic Rules for All Data
domain: Data Governance
layer:
- business
- logical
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
  - "UK Government, The Government Data Quality Framework: guidance, https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance"
  - "Microsoft, Critical data elements in Unified Catalog, https://learn.microsoft.com/en-us/purview/unified-catalog-critical-data-elements"
evidence:
  - {type: source-check, ref: "UK Government, guidance, identify your critical data", date: 2026-12-31, note: "Grade B. Supports: not all data is critical, critical data is what success and important decisions depend on, ask what happens when its quality is low, and pick out the fields with the most impact. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Critical data elements", date: 2026-12-31, note: "Grade C, a supplier about its own product, which it is ending. Supports: one critical data element stands for columns with different names in several tables, and guarding the quality of all data alike is impractical and costly. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/294", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Give all data the same few simple rules, and keep extra care for the data that can do harm.
aliases:
- Basic Data Care
- Minimum Data Quality
realizes:
- '[[Data Quality]]'
no_example_product: It is a way to divide care and attention. A catalogue or a program for checks can help, but is not needed.
---

# Basic Rules for All Data

## Problem

Most data does no serious harm when something is wrong with it. Without any rules it still becomes a mess.

## Context

All data that is not critical. That is nearly everything.

## Forces

- Order for everybody vs. no more work than it is worth.

## Solution

A few rules that hold for everything, and that ask hardly any work:

- every set of data has an owner and a short description;
- programs refuse values that cannot exist, such as a date in month 13;
- it is known how confidential the data is, and how long it is kept;
- somebody who sees a fault knows where to report it.

## Architecture

```text
all data: owner, description, simple checks at entry, confidentiality, period
   └ a few elements: extra care
```

## Advantages

- Cheap, and the same everywhere.
- Leaves time for what matters most.

## Disadvantages

- Faults stay in the data until somebody stumbles over them.

## Risks

- The use changes, and the data has become critical without anybody noticing. Ask again with each new use.

## When to Use

- Nothing important depends on it, or a fault does little harm.

## When Not to Use

- A fault does serious harm → [[Full Care for Critical Data]] or [[Check Where the Data Is Used]].

## Alternatives

[[Check Where the Data Is Used]], [[Full Care for Critical Data]].

## Examples

- The preferred language for a newsletter. When it is wrong, the reader changes it.

## Related Decisions

- [[Select Level of Care for a Data Element]]
