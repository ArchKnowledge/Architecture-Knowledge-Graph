---
id: DA-PAT-0114
type: pattern
title: Separate Services per Domain
domain: Architecture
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
  - "Microsoft, Microservices architecture style, https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/microservices"
  - "Amazon Web Services, Database-per-service pattern, https://docs.aws.amazon.com/prescriptive-guidance/latest/modernization-data-persistence/database-per-service.html"
  - "Martin Fowler, Microservice Prerequisites, https://martinfowler.com/bliki/MicroservicePrerequisites.html"
  - "Microsoft, Saga design pattern, Azure Architecture Center, https://learn.microsoft.com/en-us/azure/architecture/patterns/saga"
evidence:
  - {type: source-check, ref: "Microsoft, Microservices architecture style, benefits and challenges", date: 2026-12-24, note: "Grade A for this platform. Supports: small teams release on their own and parts can grow apart; in return the whole gets more complex, and data in several services is hard to keep equal. Checked by an AI assistant."}
  - {type: source-check, ref: "AWS, Database-per-service pattern", date: 2026-12-24, note: "Grade A for this platform. Supports: each service has its own data store, which others reach only through its interface. Questions and changes over several services become harder. Checked by an AI assistant."}
  - {type: source-check, ref: "Martin Fowler, Microservice Prerequisites", date: 2026-12-24, note: "Grade C, an expert's opinion. Supports: do not begin without quick set-up of servers, basic monitoring and quick releases. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Saga design pattern", date: 2026-12-30, note: "Grade C, a supplier. Supports: a process over several services is a row of separate steps, and earlier steps are undone when a later one fails. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/225", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Give each part of the business its own service, with its own data, team and release.
realizes:
- '[[Bounded Context]]'
aliases:
- Microservices
- Microservices Architecture
no_example_product: It is a way to design your data or software, and works with any product.
---

# Separate Services per Domain

## Problem

Many teams work on the same application. Each release waits for the slowest one.

## Context

Clear and stable borders between parts of the business, and teams that can run their own software.

## Forces

- Teams that move on their own vs. a whole that is harder to follow, test and run.

## Solution

Give each service one part of the business, one team and its own data. Other services only use its interface; see [[Data Contract]]. Keep old and new versions of the interface beside each other for a while; see [[Select Schema Change Policy]]. Follow one request through all services with one number. Agree for each step how to undo it if a later step fails, for example by cancelling the order when the payment is refused. Save a change and the message about it together, so that neither gets lost; see [[Transactional Outbox]]. Start with a few large services, and divide them further only when needed.

## Architecture

```text
team A: [ orders + data ] ──interface / events──► team B: [ invoices + data ]
```

## Advantages

- Each team releases when it is ready.
- A busy part can grow alone, and a failure can stay within one service.

## Disadvantages

- A process over several services has no single transaction.
- Much more to set up, watch and secure.

## Risks

- Wrong borders are expensive to move.
- The services depend on each other so much that you get only the disadvantages; see [[Services That Must Be Released Together]].

## When to Use

- Several teams really wait for each other, the borders are stable, and releases are automatic.

## When Not to Use

- One team, or a new product → [[One Application with Modules]].

## Alternatives

[[One Application with Modules]]; [[One Part as a Separate Service]].

## Examples

- A bank has separate teams for payments, savings and mortgages, each with its own service and data.

## Related Decisions

- [[Select One Application or Separate Services]]
