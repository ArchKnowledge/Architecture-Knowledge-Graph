---
id: DA-PAT-0072
type: pattern
title: Custom Part Beside a Product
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
  - "18F, De-risking Government Technology, Understanding and choosing a software solution, archived 2025-01-20, https://guides.18f.org/derisking-government-tech/software-solutions/"
  - "UK Government, Define your purchasing strategy (Technology Code of Practice, point 11), page updated 2026-09-03, https://www.gov.uk/guidance/define-your-purchasing-strategy"
  - "Basili and Boehm, COTS-Based Systems Top 10 List, IEEE Computer 34(5), 2001, pp. 91-93, https://www.cs.umd.edu/~basili/publications/journals/J82.pdf"
  - "Microsoft, Versioning, support, and breaking change policies for Microsoft Graph, https://learn.microsoft.com/en-us/graph/versioning-and-support"
evidence:
  - {type: source-check, ref: "18F, Understanding and choosing a software solution", date: 2026-12-24, note: "Grade B, a guide that is no longer maintained. Supports: a system is almost always a mix of commercial and custom parts; ask for each part whether it can be bought without changing it. Checked by an AI assistant."}
  - {type: source-check, ref: "UK Government 2026, purchasing strategy", date: 2026-12-24, note: "Grade B. Supports: build or buy all or part, or combine them. Checked by an AI assistant."}
  - {type: source-check, ref: "Basili and Boehm 2001", date: 2026-12-24, note: "Grade B, called hypotheses by its authors, and from 2001. Supports: a line of connecting code costs about three times as much effort as other code, and work grows quickly with the number of products to connect; standard interfaces limit this. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Versioning and support for Microsoft Graph", date: 2026-12-30, note: "Grade A for this product. Supports: a supplier can promise a period, here at least 24 months, with exceptions for security. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/227", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Buy a product for the common part, leave it unchanged, and build only what sets you apart next to it.
realizes:
- '[[Software Sourcing]]'
aliases:
- Extension Beside the Core
- Buy the Common Part
- Hybrid Build and Buy
no_example_product: It is a choice of place or supplier. Naming one would be advertising.
---

# Custom Part Beside a Product

## Problem

A product does most of the work well, but exactly the part that matters most to you is missing.

## Context

Products with interfaces that the supplier publishes and keeps working.

## Forces

- Profit from the product vs. being special.
- Two parts that each do their work well vs. a connection that needs care.

## Solution

Leave the product as it is. Build the special part as a separate program that talks to the product only through its published interfaces. Decide for each kind of data which of the two is the source. Ask how long beforehand the supplier announces that an interface will end. Test the connection before each new version of the product goes live.

## Architecture

```text
Product (unchanged, updated by the supplier) ← published interface → your own part (built and updated by you)
```

## Advantages

- New versions of the product can still be installed.
- You build a small part instead of everything.
- You can replace the product or your own part separately.

## Disadvantages

- The connection has to be built, watched and tested.
- Users may see two screens.

## Risks

- The supplier changes or ends the interface.
- The part grows, until it does the work of the product again.
- Many products with a separate connection each become [[Point-to-Point Integration Sprawl]].

## When to Use

- A product covers the common part, and one part sets you apart or is only yours.

## When Not to Use

- The product has no good interfaces. Then choose another product, or [[Custom Software]].

## Alternatives

Change your way of working so that the special part is not needed → [[Ready-Made Software]].

## Examples

- A travel company buys a booking system and builds its own program that puts trips together. That program sends finished bookings through the interface.

## Related Decisions

- [[Select Build or Buy]]
