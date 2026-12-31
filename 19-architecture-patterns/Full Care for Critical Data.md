---
id: DA-PAT-0151
type: pattern
title: Full Care for Critical Data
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
  - "European Central Bank, Guide on effective risk data aggregation and risk reporting, 2024, https://www.bankingsupervision.europa.eu/ecb/pub/pdf/ssm.supervisory_guides240503_riskreporting.en.pdf"
  - "UK Government, The Government Data Quality Framework: guidance, https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance"
evidence:
  - {type: source-check, ref: "ECB 2024, sections 3.3 to 3.5", date: 2026-12-31, note: "Grade A for what this supervisor expects of large banks. Supports: owners for critical data elements from beginning to end, uniform definitions, the origin of data down to the field, checks from the first system to the report, tolerances, and control over work by hand. Checked by an AI assistant."}
  - {type: source-check, ref: "UK Government, guidance, identify your critical data", date: 2026-12-31, note: "Grade B. Supports: not all data is critical, critical data is what success and important decisions depend on, ask what happens when its quality is low, and pick out the fields with the most impact. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/294", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Give a critical data element an owner, a limit, a known origin and checks from the source to its use.
aliases:
- Critical Data Element Management
- CDE Controls
realizes:
- '[[Critical Data Element]]'
no_example_product: It is a way to divide care and attention. A catalogue or a program for checks can help, but is not needed.
---

# Full Care for Critical Data

## Problem

A fault in this piece of data does serious harm, and nobody would notice it in time.

## Context

A few elements on which payments, legal reports, safety or large decisions depend.

## Forces

- Being sure that it is right vs. the work that this asks, every month.

## Solution

Put the element in the [[Critical Data Element Register]], and arrange six things:

1. **One owner**, with time, who decides what is right.
2. **One meaning**, for all systems in which it is stored.
3. **A known origin**: each step from the first entry to the use, also the steps by hand.
4. **A limit**: when is it good enough?
5. **Two checks**: where it is entered, and just before its use. Agree what happens when it fails.
6. **Notice of changes** to everybody who uses it.

For a calculated element, do the same for the elements from which it is made.

## Architecture

```text
entry → check → system → ... each step known ... → check → use
          └───────── faults → owner ─────────────────┘
```

## Advantages

- Faults are found before they do harm.
- You can show others how a figure came about.

## Disadvantages

- It is work that never ends.

## Risks

- The list gets too long → [[Everything Is Critical]].
- The owner has no time → [[Ownership in Name Only]].

## When to Use

- A fault does serious harm, and is not noticed in time by itself.

## When Not to Use

- Somebody always notices and repairs it before it does harm → [[Check Where the Data Is Used]].

## Alternatives

[[Check Where the Data Is Used]], [[Basic Rules for All Data]].

## Examples

- A hospital guards the weight of children, because the dose of a medicine depends on it. The value is checked at entry, and again when a medicine is ordered.

## Related Decisions

- [[Select Level of Care for a Data Element]]
- [[Select Where Data Quality Is Checked]]
