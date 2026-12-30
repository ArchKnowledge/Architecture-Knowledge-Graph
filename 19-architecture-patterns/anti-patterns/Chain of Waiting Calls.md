---
id: DA-APT-0012
type: anti-pattern
title: Chain of Waiting Calls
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
evidence:
  - {type: source-check, ref: "Microsoft, Interservice communication", date: 2026-12-24, note: "Grade C, a supplier. Supports: in a chain of calls that wait for each other, the waiting times add up, and each system must be available. Checked by an AI assistant."}
  - {type: source-check, ref: "AWS, Timeouts, retries, and backoff with jitter", date: 2026-12-24, note: "Grade C, a supplier. Supports: with five layers that each try three times, the load on the last one grows 243 times. Checked by an AI assistant."}
  - {type: source-check, ref: "AWS, Timeouts, retries, and backoff with jitter, on side effects", date: 2026-12-30, note: "Grade C, a supplier. Supports: a call that changes something is not safe to repeat, unless the receiver makes sure that it happens only once. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/235", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: One request goes through a row of systems that all wait for each other, so that the slowest or weakest one stops them all.
aliases:
- Synchronous Call Chain
- Cascading Failure
---

# Chain of Waiting Calls

## Problem

System A waits for B, B waits for C, and C waits for D. If D is slow, everything is slow.

## Symptoms

- One small system goes down, and the web shop stops.
- Everything is slow, and each team says that its own system is fine.

## Root Causes

- Calling another system is the only way that people know.
- Nobody has an overview of who calls whom.

## Consequences

- The chain fails more often than each of its parts. With four systems that each work 99.5% of the time, about 98% is left.
- When every layer tries again after a failure, the last system gets many times more work, exactly when it cannot handle it.

## Detection

- Follow one request through all systems, and count how many wait at the same time.

## Remediation

- Ask for each step whether the customer has to wait for it. If not, use a [[Message Queue]] or an event.
- Keep a copy of data that you need all the time.
- Set a time limit on each call, and let only one layer try again.
- Repeat a call automatically only if doing it twice does no harm; see [[Idempotent Receiver]]. Otherwise a customer may pay twice.

## Alternative Patterns

[[Message Queue]], [[Event-Driven Integration]], [[Asynchronous Request and Reply]].

## When It May Be Acceptable

A short chain where every answer is really needed, with time limits and a plan for failure.
