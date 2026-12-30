---
id: DA-PAT-0070
type: pattern
title: Ready-Made Software
domain: Architecture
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
  - "UK Government, Define your purchasing strategy (Technology Code of Practice, point 11), page updated 2026-09-03, https://www.gov.uk/guidance/define-your-purchasing-strategy"
  - "18F, De-risking Government Technology, Understanding and choosing a software solution, archived 2025-01-20, https://guides.18f.org/derisking-government-tech/software-solutions/"
  - "Basili and Boehm, COTS-Based Systems Top 10 List, IEEE Computer 34(5), 2001, pp. 91-93, https://www.cs.umd.edu/~basili/publications/journals/J82.pdf"
evidence:
  - {type: source-check, ref: "UK Government 2026, purchasing strategy", date: 2026-12-24, note: "Grade B. Supports: buy when a product meets most needs with settings and without changes; use it as it was meant, because even small changes can take away most of the benefits; try it on a small scale first. Checked by an AI assistant."}
  - {type: source-check, ref: "18F, Understanding and choosing a software solution", date: 2026-12-24, note: "Grade B, a guide that is no longer maintained. Supports: a product is the right choice for a need that many others have. Checked by an AI assistant."}
  - {type: source-check, ref: "Basili and Boehm 2001", date: 2026-12-24, note: "Grade B, called hypotheses by its authors, and from 2001. Supports: costs after the start are higher than before it, and products get new versions that you have to follow. Checked by an AI assistant."}
  - {type: source-check, ref: "UK Government, Define your purchasing strategy, on costs", date: 2026-12-30, note: "Grade B. Supports: understand as much of the full cost as possible, and the whole life of a product until it is retired. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/227", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Take a product that many others use, adjust only its settings, and adapt your way of working to it.
realizes:
- '[[Software Sourcing]]'
aliases:
- Commercial Off-the-Shelf Software
- Standard Package
- Software as a Service
no_example_product: It is a choice of place or supplier. Naming one would be advertising.
---

# Ready-Made Software

## Problem

You need something that thousands of organisations need too. Making it yourself takes years, and does not make you better than they are.

## Context

Common tasks, such as e-mail, bookkeeping, salaries and planning. Also open source products that others maintain.

## Forces

- Quickly something good vs. exactly what you had in mind.
- The supplier does the work vs. the supplier decides.

## Solution

Choose a product that does most of what is needed. Use its settings, and leave its program alone. Where it works differently from what people are used to, change the way of working first. Try the most difficult task in a short test, with your own data and your own connections. Compare the full costs, from buying to replacing, and not only the price of the licence. Before you sign, arrange how you get your data out and what leaving costs.

## Architecture

```text
Your way of working → adapted to → product, with your settings
Your other systems  ↔ the published interfaces of the product
```

## Advantages

- Soon in use.
- The supplier repairs, secures and improves it.
- New employees may already know it.

## Disadvantages

- Costs every year, and the supplier sets the price.
- You follow the versions and the plans of the supplier.
- Your competitors can have the same.

## Risks

- One change at a time, it becomes a [[Product Rebuilt to Fit]].
- Your data is hard to get out, so that you cannot leave.
- The supplier stops, or is taken over.

## When to Use

- Many others have the same need, and a product covers most of it with settings alone.

## When Not to Use

- The task is what sets you apart → [[Custom Part Beside a Product]] or [[Custom Software]].

## Alternatives

[[Reuse of Existing Software]], which should be looked at first.

## Examples

- A school buys a timetable program and changes the way in which teachers hand in their wishes, because the program asks for them differently.

## Related Decisions

- [[Select Build or Buy]]
