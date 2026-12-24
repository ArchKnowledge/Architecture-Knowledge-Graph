---
id: DA-PAT-0008
type: pattern
title: Data Contract
domain: Data Integration
layer:
- information
- logical
status: proposed
quality: draft
confidence: high
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.4
created: 2026-09-29
updated: 2026-12-24
sources:
  - "Harrer & Wider, Data Contracts, martinfowler.com, 2026-11-18, https://martinfowler.com/articles/data-contracts.html"
  - "Bitol, Open Data Contract Standard v3.2.0, https://bitol-io.github.io/open-data-contract-standard/latest/"
evidence:
  - {type: source-check, ref: "Harrer & Wider 2026, What's in a Data Contract and Automate All The Things", date: 2026-12-23, note: "Grade C; one author helps to steer the standard below. Supports: schema, semantics, quality guarantees and terms of use in a versioned document that tools check automatically and that the provider owns. No archived copy saved yet. Checked by an AI assistant."}
  - {type: source-check, ref: "Open Data Contract Standard v3.2.0, sections Fundamentals, Schema, Data Quality, Team, Service-Level Agreement", date: 2026-12-23, note: "Grade A for the standard, C for the pattern. Supports: a contract has a version, schema, quality rules, team and service levels. No archived copy saved yet. Checked by an AI assistant."}
summary: Make the interface between a data producer and its consumers an explicit, versioned, owned agreement covering schema, semantics, quality and service levels, and enforce it automatically.
realizes:
- '[[Quality Is Managed at the Source]]'
mitigates:
- '[[Point-to-Point Integration Sprawl]]'
- '[[Implicit Semantics]]'
no_example_product: It is an agreement between systems or teams, and works with any product.
---

# Data Contract

## Problem

Consumers depend on data whose structure and meaning the producer changes without notice.

## Context

Multiple teams producing and consuming data (data mesh, microservices, platforms).

## Forces

- Producer autonomy vs. consumer stability.
- Formality vs. speed.

## Solution

Define per data interface a contract: schema, semantics (links to [[Business Concept|concepts]]), quality rules, freshness/SLA, owner, version and change policy. Validate it in the producer's pipeline and at ingestion ([[Data Quality Gate]]).

## Architecture

```text
Producer ─publishes→ dataset + contract(vN) ─validated by→ CI & ingestion gate ─consumed by→ consumers
```

## Advantages

- Breaking changes become visible and negotiated.
- Quality ownership sits with the producer.

## Disadvantages

- Governance overhead; contract sprawl.

## Risks

- Contracts that cover schema only, not meaning, give false assurance.

## When to Use

- Cross-team data interfaces with several consumers.

## When Not to Use

- Single-team, single-consumer pipelines.

## Alternatives

Schema registry only (weaker). A [[Shared Exchange Model]] answers another question: what the format looks like, not what the parties promise.

## Examples

- A "Policy Issued" dataset contract with fields, definitions, completeness ≥ 99.9% and 1-hour freshness.

## Related Decisions

- [[Select Schema Change Policy]]: what the contract says about changes.
- [[Select Data Integration Style]]
- [[Select Data Sharing Between Organisations]]: with another organisation, a [[Data Sharing Agreement]] is needed too.
- [[Select Canonical Model or Direct Mappings]]

## Open Questions

- The definition here calls a contract an agreement between producer and consumers. Harrer & Wider (2026) describe it as published one-sidedly by the provider, and use a separate access agreement for each consumer. Which of the two this knowledge base means is undecided.
