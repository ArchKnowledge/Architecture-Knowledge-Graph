---
id: DA-PAT-0094
type: pattern
title: Data Space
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
  - "Eclipse Foundation, Dataspace Protocol 2025-1, https://eclipse-dataspace-protocol-base.github.io/DataspaceProtocol/2025-1/"
  - "Regulation (EU) 2023/2854 (Data Act), https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:L_202302854"
  - "European Commission, Data Governance Act explained, https://digital-strategy.ec.europa.eu/en/policies/data-governance-act-explained"
evidence:
  - {type: source-check, ref: "Dataspace Protocol 2025-1, abstract", date: 2026-12-24, note: "Grade A for this protocol; only the abstract was read. Supports: organisations publish what data they offer, agree on the conditions, and get access, all in the same technical way. Checked by an AI assistant."}
  - {type: source-check, ref: "Data Act, Article 33", date: 2026-12-24, note: "Grade A for the EU. Supports: who offers data in a data space describes its content, conditions of use, quality, structure and access, so that others can find and use it. Checked by an AI assistant."}
  - {type: source-check, ref: "European Commission, Data Governance Act explained", date: 2026-12-30, note: "Grade A for the EU. Supports: providers of data intermediation services must notify the authority before they start. The rules are being revised; on 30 December 2026 no final text was found. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/207", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Let a group of organisations share data under common rules, while each keeps its own data and decides who gets it.
realizes:
- '[[Data Integration]]'
governed-by:
- '[[Data Sharing Agreement]]'
aliases:
- Dataspace
- Data Sharing Network
---

# Data Space

## Problem

Many organisations need data of each other. With separate agreements and connections for each pair, nobody gets around to sharing.

## Context

An industry or region in which parties trust each other only partly, and nobody should own the data of all.

## Forces

- One way of working for all vs. the time it takes to set up together.

## Solution

Set up common rules first: who may join, which conditions exist, who checks, and who pays. Then choose the technology. Each member keeps its data, describes what it offers and under which conditions, and decides on each request. Members use the same steps to find data, to agree and to get access. Begin with one useful case and a few members.

## Architecture

```text
           common rules + list of members and offers
              │              │              │
member A (own data) ⇄ member B (own data) ⇄ member C (own data)
```

## Advantages

- A new member joins once, instead of making an agreement with everyone.
- No central party has all data.

## Disadvantages

- Takes a long time to set up, and needs an organisation that keeps it going.
- The technology is young, and few people know it.

## Risks

- Much is discussed and built, but nobody uses it.
- In the EU, a party that brings others together to share data may have to register with an authority before it starts. These rules are being revised, so check the current state, and ask a lawyer.
- The conditions are written down, but nobody can check what a receiver really does.

## When to Use

- Many organisations share with many others, for a longer time.

## When Not to Use

- Two or three partners. An agreement and one of the other patterns is enough.

## Alternatives

A trusted party that collects and hands out the data for all.

## Examples

- Car makers and their suppliers share data on the origin of parts.

## Related Decisions

- [[Select Data Sharing Between Organisations]]
