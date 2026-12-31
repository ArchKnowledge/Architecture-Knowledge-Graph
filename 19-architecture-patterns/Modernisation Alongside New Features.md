---
id: DA-PAT-0150
type: pattern
title: Modernisation Alongside New Features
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
  - "UK Government, Managing legacy technology, page updated 2026-10-15, https://www.gov.uk/guidance/managing-legacy-technology"
  - "Fowler, Strangler Fig, https://martinfowler.com/bliki/StranglerFigApplication.html"
  - "DORA, Loosely coupled teams, https://dora.dev/capabilities/loosely-coupled-teams/"
evidence:
  - {type: source-check, ref: "UK Government 2026, principle 1", date: 2026-12-31, note: "Grade B. Supports: retiring technology gradually is generally cheaper and simpler than one large project, and needs extra time and budget with each change. It gives no figures. Checked by an AI assistant."}
  - {type: source-check, ref: "Fowler, Strangler Fig", date: 2026-12-31, note: "Grade C, experience of a consultancy. Supports: gradual work gives value earlier and lowers the risk, old systems seldom have clean places to split them, and without a change in the way of working the new systems end up in the same state. Checked by an AI assistant."}
  - {type: source-check, ref: "DORA, Loosely coupled teams", date: 2026-12-31, note: "Grade C, a yearly survey by a supplier. Supports: teams deliver better when they can change and release their part without waiting for others, also on old technology. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/291", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Give a fixed part of the time and money to renewal, start with the parts that new features need, and keep delivering.
aliases:
- Incremental Modernisation
- Selective Modernisation
- Gradual Modernisation
realizes:
- '[[Modernisation]]'
no_example_product: It is a way to divide time and money. No product does that.
---

# Modernisation Alongside New Features

## Problem

The old systems slow everything down, but the business cannot wait until all of them are replaced.

## Context

A landscape that is needed for years, with parts that can be loosened from each other.

## Forces

- New features now vs. new features quickly next year too.

## Solution

1. **Sort the parts**, not the whole landscape at once:

   | Part | What to do |
   |---|---|
   | Cannot be kept secure or running | Solve it now, before anything else |
   | Changes often, and every change hurts | Renew first |
   | Changes often, and that goes well | Keep building on it |
   | Hardly changes, and is safe | Leave it alone |
   | Hardly used | Switch it off |

2. **Loosen before you replace.** Put an interface of your own between tightly connected parts; see [[Replacement in Steps]].
3. **Let new features lead.** Begin with the parts that the next features need. A plan for AI, for example, starts with the systems that hold the data for it.
4. **Set apart a fixed part of the time and money**, and name somebody who guards it. Otherwise every urgent feature eats it.
5. **Finish each part.** Switch the old part off before you begin with the next one or two.
6. **Measure every quarter**: how long a change takes, how much time goes to repairs, and what was switched off. No progress in two quarters is a reason to choose again.

## Architecture

```text
                 ┌ new features ───────────→ used by the business
time and money ──┤        ↓ which parts do they need?
                 └ renewal: loosen → renew → switch off the old part → next part
```

## Advantages

- The business sees results all the time.
- A mistake touches one part, and you can change the plan as you learn.

## Disadvantages

- For years, old and new live side by side. That costs money and attention.
- It asks for clear rules about how parts connect, and for somebody who can say no.

## Risks

- It stops halfway → [[Modernisation That Stops Halfway]].
- Each team renews in its own way, and the new landscape becomes a new mess. Agree on a few principles for all.
- Only the easy parts are renewed, and the one that hurts stays.

## When to Use

- The landscape is needed for years, and its state slows down new work.
- Parts can be replaced one by one, or can be loosened first.
- A fixed part of the time and money is safe.

## When Not to Use

- The landscape stops within a few years → [[New Features on the Existing Landscape]].
- Everything has to stop at the same moment → [[Modernisation Before New Features]].

## Alternatives

[[New Features on the Existing Landscape]], [[Modernisation Before New Features]].

## Examples

- An insurer wants customers to report damage by app. For that, it loosens and renews the part that registers claims. The system for old pensions, which works and never changes, stays as it is.

## Open Questions

- How large must the fixed part be? We found no source with a proven number.

## Related Decisions

- [[Select Modernisation Strategy]]
