---
id: DA-APT-0015
type: anti-pattern
title: Product Rebuilt to Fit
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
updated: 2026-12-31
sources:
  - "18F, De-risking Government Technology, Understanding and choosing a software solution, archived 2025-01-20, https://guides.18f.org/derisking-government-tech/software-solutions/"
  - "UK Government, Define your purchasing strategy (Technology Code of Practice, point 11), page updated 2026-09-03, https://www.gov.uk/guidance/define-your-purchasing-strategy"
  - "Fowler, Utility Vs Strategic Dichotomy, 2010, https://martinfowler.com/bliki/UtilityVsStrategicDichotomy.html"
evidence:
  - {type: source-check, ref: "18F, Understanding and choosing a software solution", date: 2026-12-24, note: "Grade B, a guide that is no longer maintained. Supports: a product that is changed until updates no longer fit is hard and expensive to maintain, ties you to one supplier and makes a project more likely to fail; the test questions. Checked by an AI assistant."}
  - {type: source-check, ref: "UK Government 2026, purchasing strategy", date: 2026-12-24, note: "Grade B. Supports: changes raise the costs, make maintenance harder and can prevent later updates. Checked by an AI assistant."}
  - {type: source-check, ref: "Fowler 2010", date: 2026-12-24, note: "Grade C. Supports: buying a package for a common task and then spending much on changing it is wasteful. Checked by an AI assistant."}
  - {type: source-check, ref: "UK Government 2026, purchasing strategy, on settings", date: 2026-12-31, note: "Grade B. Supports: use a product as it was intended, and consider its settings instead of changes, because even small changes can remove most of its benefits. The full order is our own advice. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/239", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: A ready-made product is changed so much that it can no longer be updated, and has the disadvantages of buying and of building.
aliases:
- Over-Customised Package
- Unrecognizably Modified Off-the-Shelf Software
violates:
- '[[Technology-Neutral Architecture First]]'
---

# Product Rebuilt to Fit

## Problem

An organisation buys a product, and then has its program changed until it works exactly like the old system.

## Symptoms

- New versions of the supplier are skipped, because the changes would be lost.
- The changes cost more than the product.
- Only one company can still work on it.

## Root Causes

- Requirements were a description of the old system, not of what people need.
- Changing software seemed easier than changing the way of working.
- Each change was small, and nobody counted them.

## Consequences

- You pay for the product and for custom software, and have the certainty of neither.
- Security updates come late or not at all.
- Leaving the supplier becomes nearly impossible.

## Detection

- Ask how many versions you are behind, and why.
- Ask whether the supplier has to write code to meet your requirements. If so, count what that costs.

## Remediation

- Stop with new changes in the product.
- When something does not fit, keep to this order: change the way of working, use the settings, build a separate part, and only then change the product itself. Even a small change can take away most of the benefits of a product.
- For each change, ask who still needs it. Remove what nobody misses.
- Move what is really special to a separate program; see [[Custom Part Beside a Product]].
- Go back to the standard version, step by step.

## Alternative Patterns

[[Ready-Made Software]], [[Custom Part Beside a Product]], [[Custom Software]].

## When It May Be Acceptable

A small change for a legal duty, which the supplier promises to add to the standard product.
