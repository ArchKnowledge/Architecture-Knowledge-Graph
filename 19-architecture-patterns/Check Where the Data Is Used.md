---
id: DA-PAT-0152
type: pattern
title: Check Where the Data Is Used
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
evidence:
  - {type: source-check, ref: "UK Government, guidance, identify your critical data", date: 2026-12-31, note: "Grade B. Supports: not all data is critical, critical data is what success and important decisions depend on, ask what happens when its quality is low, and pick out the fields with the most impact. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/294", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Let the people or the program that use the data check it just before the use, and report what is wrong to the source.
aliases:
- Check Before Use
realizes:
- '[[Critical Data Element]]'
no_example_product: It is a way to divide care and attention. A catalogue or a program for checks can help, but is not needed.
---

# Check Where the Data Is Used

## Problem

A fault would do harm, but is easy to see at the moment of use. Guarding every step would cost more than it brings.

## Context

Data with one or two uses, where a person or a program looks at it before anything happens.

## Forces

- Little work vs. finding the fault only at the end.

## Solution

Write down one check that is always done just before the use. Name who does it, and what they do when it fails. Report each fault to the source, and count them. Many faults of the same kind are a reason to solve it at the source; see [[Quality Is Managed at the Source]].

## Architecture

```text
source → ... → check just before use → use
   ▲                  │ wrong
   └── report ────────┘
```

## Advantages

- Quick to arrange, and little work.

## Disadvantages

- It protects only this use. Others can still use the wrong value.
- A fault is found late, when there is little time to solve it.

## Risks

- People repair the value for themselves and tell nobody → [[Repair in Every Report]].
- Under pressure of time, the check is skipped.

## When to Use

- Somebody would notice the fault in time, and can put it right.

## When Not to Use

- Many uses depend on the same data, or the fault cannot be seen at the end → [[Full Care for Critical Data]].

## Alternatives

[[Full Care for Critical Data]], [[Basic Rules for All Data]].

## Examples

- A driver sees the address before leaving, and calls the customer when it cannot be right. The office corrects it in the customer system.

## Related Decisions

- [[Select Level of Care for a Data Element]]
