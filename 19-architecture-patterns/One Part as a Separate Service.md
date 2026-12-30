---
id: DA-PAT-0113
type: pattern
title: One Part as a Separate Service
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
  - "Martin Fowler, Monolith First, https://martinfowler.com/bliki/MonolithFirst.html"
  - "Microsoft, Microservices architecture style, https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/microservices"
  - "Microsoft, Circuit Breaker pattern, Azure Architecture Center, https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker"
  - "Microsoft, Strangler Fig pattern, Azure Architecture Center, https://learn.microsoft.com/en-us/azure/architecture/patterns/strangler-fig"
evidence:
  - {type: source-check, ref: "Martin Fowler, Monolith First", date: 2026-12-24, note: "Grade C, an expert's opinion. Supports: it is common to begin with one application and to take off services at the edges step by step. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Microservices architecture style, benefits and challenges", date: 2026-12-24, note: "Grade A for this platform. Supports: a service can be scaled and released on its own, and brings more moving parts. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Circuit Breaker pattern", date: 2026-12-30, note: "Grade C, a supplier. Supports: stop calling a service that will probably fail, because waiting for it can use up what other parts need. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Strangler Fig pattern", date: 2026-12-30, note: "Grade C, a supplier. Supports: requests move from the old to the new system step by step. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/225", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Keep one application, and move only the part that has very different needs to a service of its own.
realizes:
- '[[Bounded Context]]'
aliases:
- Extracted Service
no_example_product: It is a way to design your data or software, and works with any product.
---

# One Part as a Separate Service

## Problem

One part of the application needs something that the rest does not need, and the rest suffers from it.

## Context

An application that works well, except for one part: much busier, more sensitive, or in need of another technique.

## Forces

- Solve the real problem vs. keep the number of systems small.

## Solution

Choose the part with the clearest border. Give it its own data and its own release. Let the application use it through an agreed interface. Decide what the application does when the service does not answer. If it keeps failing, stop calling it for a while, or the application gets stuck too. Move the work over step by step. Remove the old code and tables when you are sure that you do not need to go back. See after half a year whether it helped, before you split off another part.

## Architecture

```text
[ application: orders | customers | invoices ] ── agreed interface ──► [ image processing ]
```

## Advantages

- Solves the problem without dividing everything.
- The team learns to run a service, with little at stake.

## Disadvantages

- From now on, a call can fail or be slow.
- Two things to release and watch.

## Risks

- The service still reads the tables of the application, so nothing is really apart.

## When to Use

- One part clearly differs in load, security or technique.
- As a first step for an organisation that wants more services, once releases are automated.

## When Not to Use

- The part changes together with the rest nearly every time → [[One Application with Modules]].

## Alternatives

Run a second copy of the whole application, only for the busy part.

## Examples

- A photo site moves making small pictures to a service, because that work takes most of the computing power.

## Related Decisions

- [[Select One Application or Separate Services]]
