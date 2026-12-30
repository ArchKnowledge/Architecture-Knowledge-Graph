---
id: DA-PAT-0057
type: pattern
title: Asynchronous Request and Reply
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
  - "Microsoft, Asynchronous Request-Reply pattern, Azure Architecture Center, page dated 2026-03-30, https://learn.microsoft.com/en-us/azure/architecture/patterns/asynchronous-request-reply"
  - "IETF, RFC 9110, HTTP Semantics, 2022, https://www.rfc-editor.org/rfc/rfc9110.html"
  - "OWASP, Insecure Direct Object Reference Prevention Cheat Sheet, https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html"
evidence:
  - {type: source-check, ref: "Microsoft, Asynchronous Request-Reply pattern", date: 2026-12-24, note: "Grade C, a supplier. Supports: confirm quickly, give an address where the sender can see how far the work is, and say when to ask again. Checked by an AI assistant."}
  - {type: source-check, ref: "RFC 9110", date: 2026-12-24, note: "Grade A for HTTP. Supports: status 202 means that a request was accepted but not finished, and should point to a place that shows the progress. Checked by an AI assistant."}
  - {type: source-check, ref: "OWASP, Insecure Direct Object Reference Prevention", date: 2026-12-30, note: "Grade B, a well-known community for security. Supports: numbers that are hard to guess help, but checking the rights at each request stays essential. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Asynchronous Request-Reply pattern, on cancelling", date: 2026-12-30, note: "Grade C, a supplier. Supports: a way to cancel prevents unfinished work from using capacity without end. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/205", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: The receiver confirms at once that it has the request, and the sender gets the result later.
realizes:
- '[[Interaction Style]]'
aliases:
- Asynchronous Request-Reply
- Long-Running Operation
- Polling for the Result
no_example_product: It is an agreement between systems or teams, and works with any product.
---

# Asynchronous Request and Reply

## Problem

The sender needs the result, but the work takes longer than a connection can stay open.

## Context

Large reports, calculations, and checks that a person has to do.

## Forces

- The sender wants certainty vs. work that takes minutes or days.

## Solution

Check the request, and confirm at once with a number. Do the work in the background. The sender asks for the progress with that number, or gets a message when it is ready. Agree how long the result stays available, and what the sender sees after a failure. Offer a way to cancel, so that work that nobody wants any more stops.

## Architecture

```text
Sender ── request ──→ Receiver      "accepted, number 71, ask again in 30 seconds"
Sender ── 71? ──────→               "busy"
Sender ── 71? ──────→               "ready, here is the result"
```

## Advantages

- Long work does not block the sender.
- The receiver can spread the work over time.

## Disadvantages

- More to build: progress, results, cleaning up and errors.

## Risks

- Senders ask far too often. Say when they may ask again.
- Somebody asks with the number of another person and sees that result. Check the rights at each question; a number that is hard to guess is not enough.
- The same request comes twice and the work is done twice. See [[Idempotent Receiver]].

## When to Use

- The result is needed, but it takes longer than the sender can keep waiting.

## When Not to Use

- The answer comes within a second or so → [[Request and Response]].

## Alternatives

A [[Webhook]] that tells the sender when the work is ready.

## Examples

- An insurer asks for a medical report. The confirmation comes at once, the report after two days.

## Related Decisions

- [[Select Interaction Style Between Systems]]
