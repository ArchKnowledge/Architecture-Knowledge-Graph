---
id: DA-ADR-0024
type: decision
title: Select Interaction Style Between Systems
domain: Data Integration
layer:
- logical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-12-24
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/187", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/249", note: "Prepared by an AI assistant. Verdict: good, given on a description. The reviewer saw one small situation with the advice before and after, not the wording of the new question."}
summary: Reusable decision record for choosing how one system asks or tells another something, and whether it waits for the answer.
aliases:
- Synchronous or Asynchronous Communication
- API or Messaging
decision_status: proposed
decided-by:
- '[[Solution Architect]]'
supported-by:
- '[[Interaction Style Decision Tree]]'
decides:
- '[[Interaction Style]]'
---

# Select Interaction Style Between Systems

## Context

One system needs something from another: an answer, work to be done, or only that the other one knows about it. The choice decides what happens when one of them is down. Decision archetype.

## Problem

How should the two systems interact, so that the sender gets what it needs and a failure stays small?

## Options

1. [[Request and Response]]
2. [[Asynchronous Request and Reply]]
3. [[Message Queue]]
4. [[Event-Driven Integration]]
5. [[Webhook]]
6. [[Polling for Changes]], when the receiver cannot be called
7. [[Work List in the Database]], for little work inside one application

Goes with most of them: [[Idempotent Receiver]], and [[Transactional Outbox]] when the sender also saves something.

## Evaluation Criteria

How soon the sender knows the result; whether it can go on without the receiver; how easy it is to add receivers; how easy it is to build and to follow.

## Trade-offs

A table with work is the least to run, but only when both sides share a database. Waiting is simple and gives certainty, but it ties the systems together. Not waiting keeps failures small, but the result comes later, and errors are harder to find.

## Decision

Pending — per context. Decide per step in the process, and not once for a whole system. One process often uses several styles.

## Consequences

- With waiting: a time limit and a plan for failure on every call.
- When the sender saves its own data and sends a message, one of the two can fail. Then the systems no longer agree.
- Without waiting: someone who watches the messages that failed, and receivers that can handle repeats.
- In all cases, describe the content in a [[Data Contract]].

## Assumptions

- It is clear what the sender needs: a result, or only certainty that the message arrives.

## Constraints

- What the other system can do, and what the organisation allows between networks.

## Related Architecture

- [[Select Data Integration Style]]: bringing data together from several sources is a separate decision.
- [[Select Data Processing Style]]
