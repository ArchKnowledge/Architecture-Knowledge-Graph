---
id: DA-PAT-0060
type: pattern
title: Idempotent Receiver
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
  - "Hohpe & Woolf, Enterprise Integration Patterns, Idempotent Receiver, https://www.enterpriseintegrationpatterns.com/patterns/messaging/IdempotentReceiver.html"
  - "IETF, RFC 9110, HTTP Semantics, 2022, https://www.rfc-editor.org/rfc/rfc9110.html"
  - "AWS, Making retries safe with idempotent APIs, Amazon Builders' Library, https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/"
evidence:
  - {type: source-check, ref: "Hohpe & Woolf, Idempotent Receiver, summary page", date: 2026-12-24, note: "Grade B, the authors about their published book. Supports: a receiver that can safely get the same message more than once. Checked by an AI assistant."}
  - {type: source-check, ref: "RFC 9110", date: 2026-12-24, note: "Grade A for HTTP. Supports: which methods may be repeated without a different effect, and that other requests should not be repeated automatically. Checked by an AI assistant."}
  - {type: source-check, ref: "AWS, Making retries safe with idempotent APIs", date: 2026-12-24, note: "Grade C, a supplier. Supports: let the sender give each request its own number, so that the receiver recognises a repeat and gives the same answer. Checked by an AI assistant."}
  - {type: source-check, ref: "AWS, Making retries safe, on the same request ID with a different intent", date: 2026-12-30, note: "Grade C, a company about its own services. Supports: a known number with other parameters is best seen as a different intention, and not as a repeat. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/203", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: The receiver recognises a message that it already handled, so that sending it again does no harm.
realizes:
- '[[Data Integration]]'
supports:
- '[[Message Queue]]'
- '[[Webhook]]'
- '[[Asynchronous Request and Reply]]'
- '[[Event-Driven Integration]]'
aliases:
- Idempotency
- Idempotency Key
- Duplicate Detection
no_example_product: It is a way to design your data or software, and works with any product.
---

# Idempotent Receiver

## Problem

A message or request arrives twice, and the customer pays twice.

## Context

Every connection over a network. When a confirmation gets lost, the sender does not know whether the work was done, and tries again.

## Forces

- Never losing anything vs. never doing anything twice.

## Solution

Give each message or request its own number, made by the sender, and keep that number when sending it again. The receiver saves the number together with the result, in the same transaction as the work. If the number comes again, it does nothing and gives the same answer. If the number is known but the content is different, it refuses the request and reports it.

Often a different message is enough: "the address is now X" may arrive twice, "add 10 euros" may not.

## Architecture

```text
payment 551 → seen before? no  → pay, save 551 → "done"
payment 551 → seen before? yes →                 "done"
```

## Advantages

- The sender may try again without fear.
- Mistakes after a failure do not need repair by hand.

## Disadvantages

- The receiver has to save numbers, and to decide how long. Keep them longer than a sender can keep trying, and count the messages that were put aside and are sent again later.

## Risks

- The sender makes a new number for each attempt, and the check does not work.
- The work is done, but the number is not saved.

## When to Use

- Whenever a message or request can be sent again. That is nearly always.

## When Not to Use

- Questions that change nothing. Those can be repeated anyway.

## Alternatives

Compare both systems afterwards and repair the differences.

## Examples

- A bank app sends the same transfer again after a lost connection. The bank recognises the number and pays once.

## Related Decisions

- [[Select Interaction Style Between Systems]]
