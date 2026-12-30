---
id: DA-PAT-0071
type: pattern
title: Custom Software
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
  - "Fowler, Utility Vs Strategic Dichotomy, 2010, https://martinfowler.com/bliki/UtilityVsStrategicDichotomy.html"
  - "OWASP, Vulnerable Dependency Management Cheat Sheet, https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html"
evidence:
  - {type: source-check, ref: "UK Government 2026, purchasing strategy", date: 2026-12-24, note: "Grade B. Supports: build when the need is unique or rare, when products cannot be adapted or connected, and when you have the people and means; if not, have it built, and plan who looks after it afterwards. Checked by an AI assistant."}
  - {type: source-check, ref: "18F, Understanding and choosing a software solution", date: 2026-12-24, note: "Grade B, a guide that is no longer maintained. Supports: custom software for a unique need that no large market serves; it can be made by your own people or by a supplier. Checked by an AI assistant."}
  - {type: source-check, ref: "Fowler 2010", date: 2026-12-24, note: "Grade C. Supports: do not use the same software as your competitors for what makes you better than they are. Checked by an AI assistant."}
  - {type: source-check, ref: "OWASP, Vulnerable Dependency Management Cheat Sheet", date: 2026-12-30, note: "Grade B. Supports: check the parts of others automatically from the start, because starting later means a lot of repair work. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/227", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Have software made for your own need, by your own people or by a supplier, and look after it for as long as it is used.
realizes:
- '[[Software Sourcing]]'
aliases:
- Bespoke Software
- Tailor-Made Software
- In-House Development
no_example_product: It is a choice of place or supplier. Naming one would be advertising.
---

# Custom Software

## Problem

No product does what you need, because nobody else needs it, or because it is what makes you better than others.

## Context

A small number of tasks that are special to the organisation.

## Forces

- Exactly right and free to change vs. all the work is yours.

## Solution

Build only the part that is special, and use ready-made parts for the rest, such as the database and signing in. From the first day, check those parts automatically for known security problems. Begin small, let real users try it, and add to it. Give it an owner and a fixed team, also after the start. When a supplier builds it, agree that the program and the data are yours, and that others can take over.

## Architecture

```text
Users → your own software (the special part) → bought or open source parts (database, sign-in, sending mail)
```

## Advantages

- Fits the task, and can change when you want.
- No fee per user, and no supplier who decides on its future.
- Can do what competitors cannot.

## Disadvantages

- It takes longer before it can be used.
- You need people who know it, for as long as it is used.
- Security and updates are your own work.

## Risks

- It takes longer and costs more than expected.
- The two people who understand it leave.
- After the start there is no money for maintenance, and in ten years nobody dares to touch it.

## When to Use

- The task is special to you, no product fits, and maintenance is arranged for years.

## When Not to Use

- The need is common. Then others have solved it better → [[Ready-Made Software]].

## Alternatives

[[Custom Part Beside a Product]], when a product does the common part.

## Examples

- An insurer builds its own program for calculating the price of a rare risk. Sending the invoices is left to a product.

## Related Decisions

- [[Select Build or Buy]]
