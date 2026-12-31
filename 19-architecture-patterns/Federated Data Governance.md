---
id: DA-PAT-0146
type: pattern
title: Federated Data Governance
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
version: 0.1.1
created: 2026-12-31
updated: 2026-12-31
sources:
  - "Dehghani, Data Mesh Principles and Logical Architecture, 2020, https://martinfowler.com/articles/data-mesh-principles.html"
  - "Bode et al., Towards Avoiding the Data Mess: Industry Insights from Data Mesh Implementations, 2024 version, https://arxiv.org/abs/2302.01713"
  - "Kernstock et al., Data Mesh - A Case Study Perspective on Building Industrial Data Platforms, ECIS 2024, https://www.alexandria.unisg.ch/server/api/core/bitstreams/87edaae9-7dcd-4c9b-9574-188853d9f848/content"
evidence:
  - {type: source-check, ref: "Dehghani 2020, federated computational governance", date: 2026-12-31, note: "Grade C, by the author of the idea. Supports: representatives of the domains agree on a few rules for all, the rest is decided in the domain, and the platform applies the rules. Checked by an AI assistant."}
  - {type: source-check, ref: "Bode et al. 2024, C1 and IS1", date: 2026-12-31, note: "Grade B, 15 interviews. Supports: the move to federated governance is named as the main challenge, privacy and security rules are not always known in the domains, and a unit across domains helps to keep the rules. Checked by an AI assistant."}
  - {type: source-check, ref: "Kernstock et al. 2024, sections 2 and 4", date: 2026-12-31, note: "Grade B, one company with independent business lines. Supports: governance lies on a scale from central to decentral, there is little research on the right balance, and this company needed central work first to make federation possible. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/281", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: The domains decide about their own data, and together they set a short list of rules that all must follow.
aliases:
- Federated Governance
- Hybrid Data Governance
- Central Guardrails with Domain Ownership
- Federated Computational Governance
realizes:
- '[[Data Governance]]'
no_example_product: It divides decisions between people. No product does that.
---

# Federated Data Governance

## Problem

Domains use different definitions, names and quality rules. The data must fit together, but one set of rules for everything would not suit anybody.

## Context

Organisations with several independent domains that need each other's data.

## Forces

- Data that fits together vs. freedom for the domains.

## Solution

Agree which rules are the same for all domains, and which a domain can decide itself. A domain decides, unless a subject is on the short list for all.

| Subject | Decided for all | Decided by the domain |
|---|---|---|
| Definitions | Words that cross domains, such as customer | All other words. A different meaning gets its own name; see [[Bounded Context]] |
| Names | How shared data and its fields are named | Names inside its own systems |
| Quality | The minimum for shared data, and how it is measured | Rules for its own work, and stricter rules |
| Identifiers | Numbers for things that cross domains | Numbers for its own things |
| Access and privacy | The rules and classes | Who gets access, within those rules |
| Description | What must be known about shared data | How the domain works that out |

The domains decide on the short list together, in a group with one representative for each domain. Somebody with a mandate, such as a board member, decides when they do not agree; see [[Settling a Disagreement about Shared Data]].

**Start small:**

1. Choose one question that crosses domains and goes wrong today.
2. Agree on the few definitions, numbers and quality rules that this question needs. Put them in a [[Business Glossary]] and a [[Data Contract]].
3. Name an owner for each shared data set, with time for it.
4. Check the rules automatically where possible.
5. Make a new rule only when a real problem asks for it. Look once a year which rules can go.

## Architecture

```text
Group with one representative per domain → short list of rules for all
        ↓ mandatory for shared data
Domain A         Domain B         Domain C
own rules        own rules        own rules
```

## Advantages

- The people who know the data decide about it.
- Shared data fits together, without one model for everything.

## Disadvantages

- It costs time in every domain, and in the shared group.
- It is harder to introduce than either a central group or no shared rules.

## Risks

- The domains get tasks without people or time → [[Ownership in Name Only]].
- Nobody can decide when domains disagree, so the rules stay a wish → [[Data Silos by Design]].
- The short list grows until it is central governance with more meetings.
- Domains do not know which privacy rules hold. Keep that knowledge in one place.

## When to Use

- Several domains need each other's data, and their work really differs.
- Each domain has somebody with time to decide about its data.
- Somebody can settle a disagreement.

## When Not to Use

- The domains have nobody for this task → start with a short list from [[Central Data Governance]].
- Domains hardly need each other's data → [[Local Data Governance]].

## Alternatives

[[Central Data Governance]], [[Local Data Governance]]. Who builds and maintains the data is another question: [[Federated Data Ownership]] goes further, and also gives the domains that work. You can have federated rules and a [[Central Data Team]].

## Examples

- In a hospital group, each hospital decides how it plans its rooms. Together they agree on how a patient is identified and when an address counts as correct.

## Open Questions

- We found no study that measures which form of governance gives better data. The studies are interviews and cases.

## Related Decisions

- [[Select Data Governance Model]]
- [[Select Data Ownership Model]]
