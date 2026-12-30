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
version: 0.2.0
created: 2026-12-30
updated: 2026-12-30
sources:
  - "Amazon, Transactional outbox pattern, AWS Prescriptive Guidance, https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html"
  - "Debezium, Outbox Event Router, https://debezium.io/documentation/reference/stable/transformations/outbox-event-router.html"
evidence:
  - {type: source-check, ref: "Amazon, Transactional outbox pattern, intent and issues", date: 2026-12-30, note: "Grade C. Supports: writing to a database and sending a message are two steps of which one can fail, which leaves systems that disagree; the message may be sent twice. Checked by an AI assistant."}
  - {type: source-check, ref: "Debezium, Outbox Event Router", date: 2026-12-30, note: "Grade A for Debezium. Supports: it captures the changes in an outbox table and sends them to the channels that consumers read. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/203", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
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
- The outbox has to be emptied and watched. Delete sent messages after a while, because they can contain personal data.

## Risks

- A message is sent twice. The receiver needs an [[Idempotent Receiver]].
- The sending process stops and nobody notices. Watch the age of the oldest message.

## When to Use

- A change and its message must both happen, or neither.

## When Not to Use

- A lost message does no harm.
- Nothing is saved when the message is sent.

## Alternatives

[[Change Data Capture]] on the tables themselves. It can also be combined with this pattern: it then reads the outbox, so that you do not have to build the sending process.

## Examples

- A web shop saves an order and the message for the warehouse in one transaction.

## Related Decisions

- [[Select Interaction Style Between Systems]]
