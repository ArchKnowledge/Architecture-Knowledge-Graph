---
id: DA-CON-0038
type: concept
title: Interaction Style
domain: Data Integration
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
created: 2026-12-24
updated: 2026-12-24
review_cycle: annual
review_date: 2027-10-04
sources:
  - "Microsoft, Interservice communication in microservices, Azure Architecture Center, page dated 2022-07-26, https://learn.microsoft.com/en-us/azure/architecture/microservices/design/interservice-communication"
evidence:
  - {type: source-check, ref: "Microsoft, Interservice communication", date: 2026-12-24, note: "Grade C, a supplier. Supports: a caller either waits for the answer, or sends a message without waiting; both have advantages and costs. Checked by an AI assistant."}
aliases:
- Communication Style
- Synchronous or Asynchronous
definition: The way in which one system asks or tells another something, in particular whether it waits for the answer.
maturity: 1
related-to:
- '[[Data Integration]]'
---

# Interaction Style

## Definition

An Interaction Style is the way in which one system asks or tells another something, in particular whether it waits for the answer.

## Explanation

If the sender waits, it knows the result at once, but it stops working when the other system is down. If the sender does not wait, both can work at their own pace. The price is that the result comes later, and that messages can arrive twice.

## Distinctions

- An interaction style ≠ a data integration style. [[Select Data Integration Style]] is about bringing data together from several sources. An interaction style is about one system that needs something from another, such as a check, an order or a warning.
- Not waiting ≠ a technique inside the program. A program can do other work during a call and still depend on the answer.

## Examples

- A web shop waits for the payment check, but not for the warehouse.
