---
id: DA-PAT-0143
type: pattern
title: Existing Software Improved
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
version: 0.1.1
created: 2026-12-31
updated: 2026-12-31
sources:
  - "UK Government, Managing legacy technology, page updated 2026-10-15, https://www.gov.uk/guidance/managing-legacy-technology"
  - "Budzier and Flyvbjerg, Overspend? Late? Failure? What the Data Say About IT Project Risk in the Public Sector, 2013, https://arxiv.org/abs/1304.4525"
  - "Polites and Karahanna, Shackled to the Status Quo, MIS Quarterly 36(1), 2012, https://aisel.aisnet.org/misq/vol36/iss1/5"
evidence:
  - {type: source-check, ref: "UK Government 2026, Managing legacy technology", date: 2026-12-31, note: "Grade B. Supports: improving all the time and retiring technology gradually is generally cheaper and simpler than one large project; and the reasons to move away, such as costs, support that ends and risk. Checked by an AI assistant."}
  - {type: source-check, ref: "Budzier and Flyvbjerg 2013, abstract", date: 2026-12-31, note: "Grade B, 1,355 projects of governments, on average large ones. Supports: most projects stay within budget, but 18 percent go far over it, and with standard software 24 percent. It does not compare replacing with improving. Checked by an AI assistant."}
  - {type: source-check, ref: "Polites and Karahanna 2012, abstract", date: 2026-12-31, note: "Grade B. Supports: habit and what was already spent make people hold on to the system they have. It is about users, and not about the decision to buy. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/275", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Keep the software that you have, and solve what is missing with settings, a small change or a small part beside it.
aliases:
- Improve What You Have
- Keep and Improve
realizes:
- '[[Software Sourcing]]'
no_example_product: It is a way to look after what you have, whichever product that is.
---

# Existing Software Improved

## Problem

Software that you have works, but something about it hurts. Replacing everything looks like the clean answer, and is often far more work than the problem deserves.

## Context

Software that is still maintained and secure, and that does most of the work.

## Forces

- A small step now vs. a fresh start.
- What you know, with its faults, vs. what the brochure promises.

## Solution

Write down what really hurts, and how often. Then look for the smallest change that solves it, in this order: another way of working, a setting, a newer version, a connection, a small part beside it. Try the change on one real case. Write down beforehand what would make you replace the software after all, and look again after each change and at least once a year.

## Architecture

```text
what hurts → smallest change → try on a real case → good enough?  yes → keep, look again each year
                                                                  no  → compare with replacing
```

## Advantages

- Soon in use, and easy to undo.
- No data to move, and nobody has to learn a new system.
- You find out what you really need. That also helps if you buy later.

## Disadvantages

- What is wrong at the core stays wrong.
- You stay with the same supplier, or with your own old program.

## Risks

- Patch upon patch: each change is small, but together they cost more than a new system. Add up what they cost.
- You keep it out of habit, or because so much was spent on it. Money that is gone is no reason to stay.
- The work by hand is not counted, because nobody sends a bill for it.

## When to Use

- The software has a future, and a trial shows that a small change is enough for the coming years.

## When Not to Use

- Its support has ended, or it cannot be kept secure → choose something else; see [[Select Build or Buy]].
- Keeping it costs more than replacing it, or it stops changes that you need.
- Hardly anybody is left who understands it, and nobody can be trained.

## Alternatives

[[Ready-Made Software]] or [[Custom Part Beside a Product]]; when others depend on the old software, by [[Replacement in Steps]].

## Examples

- A library lends books with a good program, but types the new members over from a web form. A small connection does that now. Replacing the program would have taken a year.

## Related Decisions

- [[Modernisation Alongside New Features]] does this for many systems at once.
- [[Select Build or Buy]]
