---
id: DA-PAT-0148
type: pattern
title: New Features on the Existing Landscape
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
version: 0.1.0
created: 2026-12-31
updated: 2026-12-31
sources:
  - "Fowler, Technical Debt, 2019, https://martinfowler.com/bliki/TechnicalDebt.html"
  - "Tornhill and Borg, Code Red: The Business Impact of Code Quality, 2022, https://arxiv.org/abs/2203.04374"
evidence:
  - {type: source-check, ref: "Fowler 2019, Technical Debt", date: 2026-12-31, note: "Grade C, experience. Supports: the extra work for each new feature is the interest, and cleaning up only pays where more changes will follow. Checked by an AI assistant."}
  - {type: source-check, ref: "Tornhill and Borg 2022, abstract", date: 2026-12-31, note: "Grade B, 39 codebases, measured with a tool that one of the authors helped to make. Supports: solving an issue in code of low quality takes 124 percent more time on average, and such code has 15 times more defects. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/291", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Keep the systems that you have, and spend nearly all time and money on new features.
aliases:
- Maintain and Extend
- Keep and Extend the Landscape
realizes:
- '[[Modernisation]]'
no_example_product: It is a way to divide time and money. No product does that.
---

# New Features on the Existing Landscape

## Problem

The business needs new features now, and renewing the old systems would take time and money that is not there, or that is not worth it.

## Context

Old systems that are safe, and that do not stand in the way much, or that will not be needed for long.

## Forces

- Soon a new feature vs. every next feature a little slower.

## Solution

Build the new features, and keep the old systems running. Do it on purpose:

1. Keep everything secure. That is never optional.
2. Build new features beside the old systems and connect them through an interface. Do not build them inside.
3. Clean up only the part that you change anyway.
4. Measure how long a change takes and how much time goes to repairs. Agree on a limit, and look at it every quarter.

## Architecture

```text
time and money → mostly new features
                 old systems: keep them safe, tidy what you touch
                 above the limit → choose again
```

## Advantages

- The first new features are there soon.
- No large project, and little risk of a move that fails.

## Disadvantages

- The old systems get more expensive to change, and more so with everything that you add.
- Fewer and fewer people know the old technology.

## Risks

- "For now" becomes for ever, because nobody watches the limit.
- The new features depend on the old systems, and make them harder to replace.

## When to Use

- The landscape will be sold, merged or switched off within a few years.
- The old systems are safe, and hardly slow down new work.
- For a short time, while money or people for renewal are being arranged.

## When Not to Use

- Repairs already take more time than new features → [[Modernisation Alongside New Features]].
- A part can no longer be kept secure. Solve that first, whatever you choose for the rest.

## Alternatives

[[Modernisation Alongside New Features]], [[Modernisation Before New Features]].

## Examples

- A shop will move to the systems of its new parent company in two years. Until then it adds only a web page for returns.

## Related Decisions

- [[Select Modernisation Strategy]]
- [[Existing Software Improved]] is about one piece of software.
