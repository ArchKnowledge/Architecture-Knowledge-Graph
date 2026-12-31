---
id: DA-PAT-0145
type: pattern
title: Central Data Governance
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
summary: One central group makes the rules for definitions, names and quality, and every domain must follow them.
aliases:
- Centralised Data Governance
- Centralized Data Governance
- Mandatory Data Standards
realizes:
- '[[Data Governance]]'
no_example_product: It divides decisions between people. No product does that.
---

# Central Data Governance

## Problem

Every domain makes its own rules, while the organisation must show one answer and one way of working.

## Context

Organisations in which the domains do similar work, or in which a law or supervisor demands the same rules everywhere.

## Forces

- The same rules everywhere vs. knowledge that sits in the domains.

## Solution

One group decides about definitions, names and quality rules, with a mandate from the board. The domains apply the rules and can propose changes.

- Ask the domains before a rule is made. They know when it cannot work.
- Give each rule a reason and an owner, and remove rules that nobody needs.
- Offer a quick way to ask for an exception, with an end date.
- Check rules automatically where possible; see [[Governance Is Embedded in Delivery]].

## Architecture

```text
Central group → rules for definitions, names and quality
                      ↓ mandatory
        Domain A    Domain B    Domain C
```

## Advantages

- One place that decides, and one answer to a supervisor.
- Data from different domains fits together, if the rules are kept.

## Disadvantages

- The domains lose freedom, and wait for decisions.
- The central group cannot know all data well.

## Risks

- Domains work around rules that do not fit their work, and nobody sees it.
- The group tries to describe everything → [[One Model for the Whole Enterprise]].
- The rules are checked only afterwards → [[Governance as Afterthought]].

## When to Use

- A law or supervisor demands the same rules in detail for all domains.
- The domains do nearly the same work.
- The domains have nobody who can decide about data. Begin with a short list then.

## When Not to Use

- The domains really differ, and need their own meanings → [[Federated Data Governance]].

## Alternatives

[[Federated Data Governance]], [[Local Data Governance]].

## Examples

- All branches of a pharmacy chain record medicines in the same way. Head office decides how.

## Related Decisions

- [[Select Data Governance Model]]
