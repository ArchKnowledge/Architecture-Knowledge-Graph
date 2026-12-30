---
id: DA-PAT-0132
type: pattern
title: Transactional Outbox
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
created: 2026-12-30
updated: 2026-12-30
sources:
  - "Amazon, Transactional outbox pattern, AWS Prescriptive Guidance, https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html"
evidence:
  - {type: source-check, ref: "Amazon, Transactional outbox pattern, intent and issues", date: 2026-12-30, note: "Grade C. Supports: writing to a database and sending a message are two steps of which one can fail, which leaves systems that disagree; the message may be sent twice. Checked by an AI assistant."}
summary: Save the message together with the data, and send it afterwards, so that the two never disagree.
aliases:
- Outbox
- Outbox Pattern
realizes:
- '[[Interaction Style]]'
no_example_product: It is a way to design your data or software, and works with any product.
---

# Transactional Outbox

## Problem

A system saves an order and then sends a message. It fails in between: the order exists, but the warehouse never hears about it. The other way round, the warehouse packs an order that does not exist.

## Context

A system that changes its own data and has to tell others. The database and the messages are separate systems.

## Forces

- Systems that always agree vs. one more part to run.

## Solution

Save the change and the message in one transaction in the same database, with the message in a table of its own: the outbox. A separate process reads the outbox, sends the messages in order, and marks what is sent. If it fails, it sends again.

## Architecture

```text
One transaction: order + message in the outbox
Separate process: outbox → queue, events or webhook → mark as sent
```

## Advantages

- No message without a change, and no change without a message.
- The work goes on while the receiver or the queue is down.

## Disadvantages

- The message goes out a little later.
- The outbox has to be emptied and watched.

## Risks

- A message is sent twice. The receiver needs an [[Idempotent Receiver]].
- The sending process stops and nobody notices. Watch the age of the oldest message.

## When to Use

- A change and its message must both happen, or neither.

## When Not to Use

- A lost message does no harm.
- Nothing is saved when the message is sent.

## Alternatives

[[Change Data Capture]], which reads the changes from the log of the database.

## Examples

- A web shop saves an order and the message for the warehouse in one transaction.

## Related Decisions

- [[Select Interaction Style Between Systems]]
