---
id: DA-PAT-0059
type: pattern
title: Webhook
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
version: 0.2.1
created: 2026-12-24
updated: 2026-12-31
sources:
  - "Standard Webhooks specification, version 1.0.0, https://github.com/standard-webhooks/standard-webhooks/blob/main/spec/standard-webhooks.md"
  - "GitHub documentation, Best practices for using webhooks, https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks"
evidence:
  - {type: source-check, ref: "Standard Webhooks 1.0.0", date: 2026-12-24, note: "Grade C, a specification by a group of suppliers. Supports: sign each message with its number and time, keep the number the same when sending again, and spread new attempts over several days. Checked by an AI assistant."}
  - {type: source-check, ref: "GitHub, Best practices for using webhooks", date: 2026-12-24, note: "Grade A for GitHub, grade C in general. Supports: use a secret and HTTPS, answer within ten seconds, do the work afterwards, and use the number of the delivery to recognise repeats. Checked by an AI assistant."}
  - {type: source-check, ref: "Standard Webhooks specification, on replay and on server side request forgery", date: 2026-12-30, note: "Grade C, a specification by a group of suppliers. Supports: the time of the attempt protects against sending a message again, and calls to internal networks must be blocked. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/205", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Tell a partner over the internet that something has happened, by calling an address that the partner gave you.
realizes:
- '[[Interaction Style]]'
aliases:
- HTTP Callback
- Callback URL
- Reverse API
no_example_product: It is an agreement between systems or teams, and works with any product.
---

# Webhook

## Problem

Another organisation wants to know when something happens. It cannot reach your internal queue, and asking every minute is a waste.

## Context

Suppliers, customers and partners that are connected over the internet.

## Forces

- Fast news vs. an open address that anyone can call.

## Solution

The receiver gives an address. The sender calls it for each event, with a number, a time and a signature. The receiver checks the signature and the time, refuses messages that are too old, saves the message, confirms at once and does the work afterwards. Without a confirmation, the sender tries again, with more and more time between the attempts.

## Architecture

```text
Sender ── event 551, signed ──→ address of the receiver ──→ save, confirm, work later
       ←──── "received" ───────
```

## Advantages

- News arrives within seconds, without asking all the time.
- Needs only ordinary web techniques.

## Disadvantages

- The sender must keep a list of addresses, attempts and failures.
- The receiver must always be reachable.

## Risks

- Somebody sends false messages, or sends a captured message again. Check the signature and the time each time.
- A customer enters an address that lies inside the network of the sender, and so reaches internal systems. The sender has to block such addresses.
- Messages arrive twice, late or never. Offer a way to ask for what was missed.

## When to Use

- The receiver is another organisation, and must hear quickly that something happened.

## When Not to Use

- Both systems are inside the same organisation → [[Message Queue]] or [[Event-Driven Integration]].

## Alternatives

[[Polling for Changes]]: let the receiver ask at fixed times for everything that is new. That is slower, but simpler to secure.

## Examples

- A payment provider tells a web shop that a payment has arrived.

## Related Decisions

- [[Select Interaction Style Between Systems]]
