---
id: DA-ADR-0047
type: decision
title: Select Data Governance Model
domain: Data Governance
layer:
- business
- semantic
- information
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.1
created: 2026-12-31
updated: 2026-12-31
sources:
  - "Weber, Data Governance-Referenzmodell, dissertation, Universität St. Gallen, 2009, https://www.alexandria.unisg.ch/server/api/core/bitstreams/bb40bcd8-357f-492c-9499-58bf56ff2ffd/content"
  - "Bode et al., Towards Avoiding the Data Mess: Industry Insights from Data Mesh Implementations, 2024 version, https://arxiv.org/abs/2302.01713"
  - "Kernstock et al., Data Mesh - A Case Study Perspective on Building Industrial Data Platforms, ECIS 2024, https://www.alexandria.unisg.ch/server/api/core/bitstreams/87edaae9-7dcd-4c9b-9574-188853d9f848/content"
evidence:
  - {type: source-check, ref: "Weber 2009, table 3-1", date: 2026-12-31, note: "Grade B, a dissertation in German with case studies. Supports: strong regulation, similar products, harmonised processes and a small organisation point to central decisions; a large organisation with different products and local processes points the other way. Most conditions come from research on the management of IT. Checked by an AI assistant."}
  - {type: source-check, ref: "Bode et al. 2024, C1 and IS1", date: 2026-12-31, note: "Grade B, 15 interviews. Supports: the move to federated governance is named as the main challenge, privacy and security rules are not always known in the domains, and a unit across domains helps to keep the rules. Checked by an AI assistant."}
  - {type: source-check, ref: "Kernstock et al. 2024, sections 2 and 4", date: 2026-12-31, note: "Grade B, one company with independent business lines. Supports: governance lies on a scale from central to decentral, there is little research on the right balance, and this company needed central work first to make federation possible. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/281", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Reusable decision record for choosing who makes the rules for data - one central group, the domains together with a short list for all, or each domain with agreements only where data is exchanged.
aliases:
- Centralised or Federated or Decentralised Data Governance
- Data Governance Operating Model
- Who Makes the Rules for Data
- Domains with Different Definitions and Quality Rules
decision_status: proposed
decided-by:
- '[[Enterprise Architect]]'
supported-by:
- '[[Data Governance Model Decision Tree]]'
depends-on:
- '[[Data Has an Accountable Owner]]'
decides:
- '[[Data Governance]]'
---

# Select Data Governance Model

## Context

Several domains manage their own data, with their own definitions, names and quality rules. The organisation wants data that fits together, and the domains want to keep their freedom. Decision archetype.

This is about **who makes the rules**. Who builds and maintains the data is another choice: [[Select Data Ownership Model]].

## Problem

Which rules for data hold for everybody, and which does each domain make itself?

## Options

1. [[Central Data Governance]], with mandatory standards
2. [[Federated Data Governance]], with a short list of rules for all
3. [[Local Data Governance]], with standards only where data is exchanged

## Evaluation Criteria

Freedom for the domains; data that fits together; ease of introduction; amount of governance work; growth to more domains; showing that you comply with rules.

## Trade-offs

Central rules give the most agreement on paper, and the least freedom. Local rules are the easiest to start with, and every exchange has to be repaired separately. Federated rules lie between them, but are the hardest to introduce: they need people in every domain and somebody who can decide.

## Decision

Pending — per context. **The choice is made per subject, not once for everything.** Rules for privacy can be central while each domain names its own fields. So first settle for each subject who decides, and only then give the whole a name.

What points in which direction:

| Points to central rules | Points to rules by the domains |
|---|---|
| Strong regulation | Little regulation |
| Domains do similar work | Domains differ much |
| Processes are the same everywhere | Processes are local |
| Small organisation | Large organisation |

Federated governance only works under two conditions: each domain has somebody with time to decide, and somebody can settle a disagreement. Without those, arrange them first.

## Consequences

- Each shared data set gets one owner; see [[Data Has an Accountable Owner]].
- Keep the split in a [[Decision Rights Model]].
- Agree in advance how a disagreement is settled, and by when; see [[Settling a Disagreement about Shared Data]].
- Look at the split again after a year. Rules that nobody missed can go.

## Assumptions

- The domains are known, and it is clear which data belongs to which domain.

## Constraints

- Laws and supervisors, and who has the mandate to decide for all domains.

## Related Architecture

- [[Select Data Ownership Model]]: who does the work.
- [[Select Where Data Quality Is Checked]]: how the rules for quality are kept.
- [[Select Glossary, Dictionary or Catalogue]]: where the shared words are kept.
- [[Select Canonical Model or Direct Mappings]]: how systems translate between domains.
