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
version: 1.0.1
created: 2026-09-29
updated: 2026-12-31
sources:
  - "Harrer & Wider, Data Contracts, martinfowler.com, 2026-11-18, https://martinfowler.com/articles/data-contracts.html"
  - "Bitol, Open Data Contract Standard v3.2.0, https://bitol-io.github.io/open-data-contract-standard/latest/"
evidence:
  - {type: source-check, ref: "Harrer & Wider 2026, What's in a Data Contract and Automate All The Things", date: 2026-12-23, note: "Grade C; one author helps to steer the standard below. Supports: schema, semantics, quality guarantees and terms of use in a versioned document that tools check automatically and that the provider owns. No archived copy saved yet. Checked by an AI assistant."}
  - {type: source-check, ref: "Open Data Contract Standard v3.2.0, sections Fundamentals, Schema, Data Quality, Team, Service-Level Agreement", date: 2026-12-23, note: "Grade A for the standard, C for the pattern. Supports: a contract has a version, schema, quality rules, team and service levels. No archived copy saved yet. Checked by an AI assistant."}
  - {type: source-check, ref: "Harrer & Wider 2026, Is a contract not a bilateral agreement? and on access agreements", date: 2026-12-30, note: "Grade C; one author helps to steer a standard for this. Supports: the provider publishes the contract one-sidedly for all consumers, and an access agreement covers the relation with one consumer. That consumers should be asked first is our own advice. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 1.0.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/203", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked. The reviewer settled what a data contract means here."}
summary: What the provider of data promises to everyone who uses it, in one published and versioned document about structure, meaning, quality and service levels, which tools check automatically.
realizes:
- '[[Quality Is Managed at the Source]]'
mitigates:
- '[[Point-to-Point Integration Sprawl]]'
- '[[Implicit Semantics]]'
---

# Data Contract

## Problem

Consumers depend on data, and the producer changes the structure or meaning of a table without telling them.

## Context

Multiple teams producing and consuming data (data mesh, microservices, platforms).

## Forces

- Producer autonomy vs. consumer stability.
- Formality vs. speed.

## Solution

The provider writes and publishes one contract per data interface, for all consumers together. What one consumer may do with the data is not in it. That goes in a separate access agreement for that consumer; with another organisation, that is a [[Data Sharing Agreement]].

Put in the contract: schema, semantics (links to [[Business Concept|concepts]]), quality rules, freshness/SLA, owner, version and change policy. Validate it in the producer's pipeline and at ingestion ([[Data Quality Gate]]).

## Architecture

```text
Producer ─publishes→ dataset + contract(vN) ─validated by→ CI & ingestion gate ─consumed by→ consumers
```

## Advantages

- Breaking changes become visible before they happen, and consumers can respond.
- Quality ownership sits with the producer.

## Disadvantages

- Governance overhead; contract sprawl.

## Risks

- Contracts that cover schema only, not meaning, give false assurance.
- The provider promises what is easy, and not what consumers need. Ask them before publishing.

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
