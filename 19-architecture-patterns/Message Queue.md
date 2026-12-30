---
id: DA-PAT-0058
type: pattern
title: Message Queue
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
created: 2026-12-24
updated: 2026-12-30
sources:
  - "Hohpe & Woolf, Enterprise Integration Patterns, Point-to-Point Channel, https://www.enterpriseintegrationpatterns.com/patterns/messaging/PointToPointChannel.html"
  - "Microsoft, Queue-Based Load Leveling pattern, Azure Architecture Center, page dated 2026-06-09, https://learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling"
  - "Amazon, SetQueueAttributes, Amazon SQS API Reference, https://docs.aws.amazon.com/AWSSimpleQueueService/latest/APIReference/API_SetQueueAttributes.html"
evidence:
  - {type: source-check, ref: "Hohpe & Woolf, Point-to-Point Channel, summary page", date: 2026-12-24, note: "Grade B, the authors about their published book. Supports: only one receiver handles each message, also when several receivers read from the same channel. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Queue-Based Load Leveling pattern", date: 2026-12-24, note: "Grade C, a supplier. Supports: the queue takes up peaks, senders go on when the receiver is down, most queues can deliver a message twice, and order is not certain with several receivers. Checked by an AI assistant."}
  - {type: source-check, ref: "Amazon SQS, SetQueueAttributes", date: 2026-12-30, note: "Grade A for Amazon SQS. Supports: messages are kept for 4 days by default, and for 14 days at most. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/203", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: The sender puts work in a queue and goes on, and one receiver handles each message at its own pace.
realizes:
- '[[Interaction Style]]'
mitigates:
- '[[Chain of Waiting Calls]]'
aliases:
- Point-to-Point Channel
- Work Queue
- Queue-Based Load Leveling
---

# Message Queue

## Problem

A system hands over work to another system that is sometimes busy or down. The sender does not need the result.

## Context

Work with peaks, inside one organisation, for one receiver.

## Forces

- Going on at once vs. knowing that the work is done.

## Solution

The sender puts a message in a queue that saves it safely. The receiver takes messages out when it has time, and removes each one only after the work is done. Put messages that keep failing aside, and warn somebody. Watch how long the queue is.

## Architecture

```text
Sender → [ message | message | message ] → Receiver
                                        ↘ put aside after five failures → a person looks
```

## Advantages

- The sender goes on, also when the receiver is down.
- Peaks are spread over time.

## Disadvantages

- The sender does not know when the work is done.
- One more system that must always run.

## Risks

- A message arrives twice. See [[Idempotent Receiver]].
- With several receivers, the order changes.
- Nobody looks at the messages that were put aside.
- Messages can expire, also the ones that were put aside. Amazon SQS removes them after 4 days unless you change that, and after 14 days at most. Set the time so that a long weekend or a holiday does no harm.

## When to Use

- One system must do work for another, and the sender does not need the result.

## When Not to Use

- Several systems must react → [[Event-Driven Integration]].
- The sender needs the result → [[Request and Response]] or [[Asynchronous Request and Reply]].

## Alternatives

A table with work to do in a shared database, for one application with little work.

## Examples

- A web shop puts "send confirmation" in a queue. When the mail system is down, the e-mails go out later.

## Related Decisions

- [[Select Interaction Style Between Systems]]
