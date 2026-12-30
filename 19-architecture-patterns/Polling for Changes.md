---
id: DA-PAT-0133
type: pattern
title: Polling for Changes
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
  - "Nottingham, RFC 5005 Feed Paging and Archiving, 2007, https://www.rfc-editor.org/rfc/rfc5005.html"
  - "Stripe, Process undelivered events, https://docs.stripe.com/webhooks/process-undelivered-events"
  - "Microsoft, MIN_ACTIVE_ROWVERSION, https://learn.microsoft.com/en-us/sql/t-sql/functions/min-active-rowversion-transact-sql"
evidence:
  - {type: source-check, ref: "RFC 5005, section 4", date: 2026-12-30, note: "Grade A for web feeds. Supports: with an archived feed, a reader can put together all entries without losing any; with a paged feed that is not certain. Checked by an AI assistant."}
  - {type: source-check, ref: "Stripe, undelivered events", date: 2026-12-30, note: "Grade C. Supports: a list of events next to a webhook lets the receiver get what it missed. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, MIN_ACTIVE_ROWVERSION", date: 2026-12-30, note: "Grade A for SQL Server. Supports: when you collect changes by number, you can miss changes that are still being saved, and a function gives the lowest number that is not finished. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/205", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Offer a list of changes, and let each receiver collect what is new when it suits them.
aliases:
- Pull Interface
- Change Feed
realizes:
- '[[Interaction Style]]'
no_example_product: It is an agreement between systems or teams, and works with any product.
---

# Polling for Changes

## Problem

A partner has to know what changed, but has no address that you can call: a small organisation, an old system or a closed network.

## Context

Receivers outside your control, for whom some delay is fine.

## Forces

- Easy for the receiver vs. later news and many empty questions.

## Solution

Offer a list of changes, in a fixed order and each with a number. Put deletions in it as well. Show a number only when all earlier ones are finished. The receiver asks at fixed times for everything after the last number that it handled. Keep the changes long enough for a receiver that was away for a week. Agree on how often they may ask.

## Architecture

```text
Receiver → "what came after 1041?" → changes 1042 to 1057 → receiver saves 1057
```

## Advantages

- The receiver asks again after a failure, so nothing gets lost, as long as the numbers appear in order.
- The receiver only makes calls, so its network can stay closed.

## Disadvantages

- News arrives as late as the time between two questions.
- Most questions get an empty answer.

## Risks

- The receiver goes by time instead of number, and misses changes that were saved late.
- Change 1042 is saved after 1043, because its transaction took longer. A receiver that already has 1043 then never gets 1042.
- Changes are removed before everyone has collected them.

## When to Use

- The receiver cannot be called, or wants to decide itself when it gets the data.

## When Not to Use

- The receiver must hear at once and can be called → [[Webhook]].

## Alternatives

[[Webhook]]. The two go well together: a call for speed, and the list for what was missed.

## Examples

- A small care provider collects new referrals every fifteen minutes, because its system cannot be reached from outside.

## Related Decisions

- [[Select Interaction Style Between Systems]]
