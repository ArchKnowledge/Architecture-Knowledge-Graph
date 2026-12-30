---
id: DA-PAT-0056
type: pattern
title: Request and Response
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
  - "Microsoft, Interservice communication in microservices, Azure Architecture Center, page dated 2022-07-26, https://learn.microsoft.com/en-us/azure/architecture/microservices/design/interservice-communication"
  - "AWS, Timeouts, retries, and backoff with jitter, AWS Builder Center, https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter"
  - "Microsoft, Circuit Breaker pattern, Azure Architecture Center, https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker"
evidence:
  - {type: source-check, ref: "Microsoft, Interservice communication", date: 2026-12-24, note: "Grade C, a supplier. Supports: well known and natural to design; the receiver must be available, and in a chain the waiting times add up. Checked by an AI assistant."}
  - {type: source-check, ref: "AWS, Timeouts, retries, and backoff with jitter", date: 2026-12-24, note: "Grade C, a supplier. Supports: set a time limit on every call, and wait longer and at random between repeated attempts. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Circuit Breaker pattern", date: 2026-12-30, note: "Grade C, a supplier. Supports: blocking calls for a while after a number of failures lets the other system recover. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Interservice communication, on chains", date: 2026-12-30, note: "Grade C, a supplier. Supports: in a chain of calls that wait for each other, the delay can become unacceptable. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/203", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: The sender calls another system and waits for the answer before it goes on.
realizes:
- '[[Interaction Style]]'
aliases:
- Synchronous Call
- API Call
- REST Call
no_example_product: It is an agreement between systems or teams, and works with any product.
---

# Request and Response

## Problem

A system cannot go on without a short answer from another system.

## Context

Checks and look-ups that take a moment, such as "is this customer known?".

## Forces

- An answer at once vs. depending on the other system.

## Solution

The sender calls the other system and waits, with a time limit. Decide beforehand what happens when no answer comes: stop, use an older answer, or go on without it. Repeat only calls that are safe to repeat, a few times, with more waiting between the attempts. After several failures in a row, stop calling for a while, so that the other system can recover. This is known as a circuit breaker.

## Architecture

```text
Sender ──── question ───→ Receiver
       ←─── answer ─────            (at most 2 seconds, otherwise plan B)
```

## Advantages

- Simple to build, to follow and to test.
- The sender knows at once whether it worked.

## Disadvantages

- If the receiver is down, the sender cannot go on either.
- The sender is as slow as the receiver.

## Risks

- There is no time limit, and waiting calls block the whole sender.
- One system calls the next, and that one calls another. The waiting times add up, and one failure stops them all. Keep such chains short.
- After a time limit, nobody knows whether the work was done. See [[Idempotent Receiver]].

## When to Use

- The sender needs the result, and it is ready within the time that people or systems can wait.

## When Not to Use

- The work takes long → [[Asynchronous Request and Reply]].
- The sender does not need a result → [[Message Queue]] or [[Event-Driven Integration]].

## Alternatives

A copy of the data in the sender's own system, kept up to date with events.

## Examples

- A form asks the address register for the street that belongs to a postcode.

## Related Decisions

- [[Select Interaction Style Between Systems]]
