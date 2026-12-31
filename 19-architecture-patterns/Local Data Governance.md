---
id: DA-PAT-0147
type: pattern
title: Local Data Governance
domain: Data Governance
layer:
- business
- semantic
- information
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-31
updated: 2026-12-31
sources:
  - "Weber, Data Governance-Referenzmodell, dissertation, Universität St. Gallen, 2009, https://www.alexandria.unisg.ch/server/api/core/bitstreams/bb40bcd8-357f-492c-9499-58bf56ff2ffd/content"
evidence:
  - {type: source-check, ref: "Weber 2009, table 3-1", date: 2026-12-31, note: "Grade B, a dissertation in German with case studies. Supports: strong regulation, similar products, harmonised processes and a small organisation point to central decisions; a large organisation with different products and local processes points the other way. Most conditions come from research on the management of IT. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/281", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Each domain makes its own rules, and domains only agree on standards for the data that they really exchange.
aliases:
- Decentralised Data Governance
- Decentralized Data Governance
- Standards Only Where Necessary
realizes:
- '[[Data Governance]]'
no_example_product: It divides decisions between people. No product does that.
---

# Local Data Governance

## Problem

Rules for the whole organisation would cost more than they bring, because the domains hardly need each other's data.

## Context

Organisations whose parts work separately, such as a group of different companies.

## Forces

- Full freedom vs. work for each exchange of data.

## Solution

Each domain decides about its own definitions, names and quality rules. When data is exchanged, the two sides agree on that data only, in a [[Data Contract]]. When a third domain needs the same data, make it a shared standard.

What the law asks holds for everybody, also here: somebody has to watch over privacy and security for the whole organisation.

Keep a list of all exchanges, and count them once a year. A growing list is the sign to go to [[Federated Data Governance]].

## Architecture

```text
Domain A ── agreement ── Domain B        Domain C
own rules                own rules       own rules
```

## Advantages

- Every domain can work in the way that suits it, and start today.
- Little shared work.

## Disadvantages

- Figures for the whole organisation have to be repaired by hand.
- Every new exchange needs new agreements and translations.

## Risks

- Two exchanges use the same word with a different meaning.
- Agreements between pairs grow into a web → [[Point-to-Point Integration Sprawl]].
- "Only where necessary" becomes "never" → [[Data Silos by Design]].

## When to Use

- Few domains need each other's data, and no figures have to add up across them.
- For now, while nobody has the mandate to set rules for all.

## When Not to Use

- Reports or processes cross many domains → [[Federated Data Governance]].

## Alternatives

[[Federated Data Governance]], [[Central Data Governance]].

## Examples

- A holding owns a hotel, a printing firm and a farm. They only agree on how results are sent to the head office.

## Related Decisions

- [[Select Data Governance Model]]
