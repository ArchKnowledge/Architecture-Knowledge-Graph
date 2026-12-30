---
id: DA-PAT-0028
type: pattern
title: Event-Driven Integration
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
created: 2026-12-23
updated: 2026-12-30
sources:
  - "Microsoft, Event-driven architecture style, Azure Architecture Center, page dated 2026-03-06, https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/event-driven"
  - "Kreps, Narkhede & Rao, Kafka: a Distributed Messaging System for Log Processing, NetDB 2011, https://www.microsoft.com/en-us/research/wp-content/uploads/2017/09/Kafka.pdf"
  - "CloudEvents, https://cloudevents.io/"
evidence:
  - {type: source-check, ref: "Microsoft, Event-driven architecture style", date: 2026-12-23, note: "Grade A for Azure services, grade C for the style in general. Supports: producers do not know the consumers, new consumers can be added without changes, a log lets consumers read again, and the costs in consistency, debugging and skills. Checked by an AI assistant."}
  - {type: source-check, ref: "Kreps et al. 2011", date: 2026-12-23, note: "Grade B. Supports: consumers read at their own pace and can read again, order is guaranteed only within a partition, and a message can arrive more than once. Describes the product in 2011; later versions can do more. Checked by an AI assistant."}
  - {type: source-check, ref: "CloudEvents", date: 2026-12-30, note: "Grade A for the specification. Supports: one common way to describe events, because publishers otherwise each do it differently. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/203", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Let a system publish what happened, so that any number of other systems can react without the publisher knowing them.
aliases:
- Publish-Subscribe
- Published Domain Events
- Event Backbone
realizes:
- '[[Data Integration]]'
mitigates:
- '[[Point-to-Point Integration Sprawl]]'
depends-on:
- '[[Data Contract]]'
---

# Event-Driven Integration

## Problem

Several systems need to know when something happens. Direct connections to each of them make every change slow and risky.

## Context

Business events such as an order, a cancellation or a move, which matter to several teams.

## Forces

- Independent teams vs. an overview of what happens in total.
- Quick reactions vs. the same data everywhere at the same moment.

## Solution

The system where something happens publishes an event, for example `OrderCancelled`, to a shared channel. Other systems subscribe. If the channel keeps the events in a log, new consumers can start with old events, and a consumer can read again after a mistake. Describe the content of each event in a [[Data Contract]]. Use a standard envelope for what all events share, such as number, type, source and time, for example CloudEvents.

## Architecture

```text
Publisher → event channel or log → consumer A
                                 → consumer B
                                 → consumer added later, reads from the start
```

## Advantages

- New consumers need no change in the publisher.
- A consumer that is down does not stop the others.
- With a log, events can be read again.

## Disadvantages

- Systems do not have the same data at the same moment.
- It is harder to see what happened when something goes wrong.

## Risks

- An event can arrive twice, or in another order. Consumers have to cope with both; see [[Idempotent Receiver]].
- Without agreements on content, every change breaks an unknown consumer.
- Personal data in a log that keeps everything is hard to delete. Send a key instead where you can. The consumer then has to fetch the details, which makes it depend on the publisher again, so choose this per event.

## When to Use

- Several systems must react to the same events, now or later.

## When Not to Use

- One system asks another a question and waits for the answer → [[Request and Response]].
- All systems must show the same data at the same moment.
- One receiver that has to do some work → [[Message Queue]].
- One consumer and one simple transfer.

## Alternatives

[[Change Data Capture]] when row changes are enough. [[Event Sourcing]] when the publisher itself must keep all events as its own record. Publishing events does not require event sourcing.

## Examples

- After `OrderCancelled`, the warehouse, the finance system and the customer service each do their own work.

## Related Decisions

- [[Select Interaction Style Between Systems]]
- [[Select Data Processing Style]]
- [[Select Data Integration Style]]
