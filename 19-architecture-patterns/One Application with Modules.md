---
id: DA-PAT-0112
type: pattern
title: One Application with Modules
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
  - "Martin Fowler, Microservice Premium, https://martinfowler.com/bliki/MicroservicePremium.html"
  - "Martin Fowler, Monolith First, https://martinfowler.com/bliki/MonolithFirst.html"
  - "Shopify Engineering, Deconstructing the Monolith, https://shopify.engineering/deconstructing-monolith-designing-software-maximizes-developer-productivity"
  - "Spring Modulith documentation, Verifying Application Module Structure, https://docs.spring.io/spring-modulith/reference/verification.html"
evidence:
  - {type: source-check, ref: "Martin Fowler, Microservice Premium", date: 2026-12-24, note: "Grade C, the same expert. Supports: services bring costs of their own, which only pay off when the system is too complex for one application; most systems should be one application. Checked by an AI assistant."}
  - {type: source-check, ref: "Martin Fowler, Monolith First", date: 2026-12-24, note: "Grade C, an expert's opinion, who calls the evidence thin. Supports: start with one application, because the right borders are hard to find at the start and easier to move inside one application. Checked by an AI assistant."}
  - {type: source-check, ref: "Shopify Engineering, Deconstructing the Monolith", date: 2026-12-24, note: "Grade B, experience described by the company itself. Supports: a large company kept one code base, and made the borders between the parts firm. Checked by an AI assistant."}
  - {type: source-check, ref: "Spring Modulith documentation, Verifying Application Module Structure", date: 2026-12-30, note: "Grade A for this product. Supports: a check that modules do not depend on each other in a circle, and only use what another module offers. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/225", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Build and release one application, with firm borders between the parts inside it.
realizes:
- '[[Bounded Context]]'
aliases:
- Modular Monolith
- Monolith
no_example_product: It is a way to design your data or software, and works with any product.
---

# One Application with Modules

## Problem

An application has to grow without becoming a tangle, and a set of services is more than the team can handle.

## Context

One or a few teams, a new product, or borders that still move.

## Forces

- Simple to run and change vs. everybody releases together.

## Solution

Divide the application into modules that follow the parts of the business; see [[Bounded Context]]. Each module has its own tables, and a small set of functions that others may use. Nobody reads the tables of another module directly. Let a check in the build stop code that crosses a border, and modules that need each other in a circle. Otherwise you can never take one out. Release everything as one.

## Architecture

```text
one release: [ orders | customers | invoices ]  each with its own tables
                 └── only through agreed functions ──┘
```

## Advantages

- One thing to test, release and watch.
- One change can cover several modules at once, in one transaction.
- A border in the wrong place can still be moved cheaply.

## Disadvantages

- One mistake can stop everything.
- All parts grow together, also when only one part is busy.

## Risks

- Without a check, the borders disappear within a year.

## When to Use

- As the start, and for as long as teams do not get in each other's way.

## When Not to Use

- Several teams keep waiting for each other's release, and the borders between the parts are clear and stable → [[Separate Services per Domain]].

## Alternatives

[[One Part as a Separate Service]].

## Examples

- A start-up builds its web shop as one application with four modules, and releases it every day.

## Related Decisions

- [[Select One Application or Separate Services]]
