---
id: DA-DTR-0003
type: decision-tree
title: Master Data Architecture Decision Tree
domain: Architecture Decisions
layer:
- logical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
publication_tier: professional
owner: unassigned
reviewer: unassigned
version: 0.1.0
created: 2026-09-29
updated: 2026-09-29
review_date: 2027-03-29
sources: []
summary: Guides the choice between no MDM, reference data hub and the four master data hub styles.
recommends:
- '[[Master Data Hub]]'
- '[[Reference Data Hub]]'
---

# Master Data Architecture Decision Tree

## Purpose

Select a master/reference data architecture; input to [[Select Master Data Hub Style]].

## Entry Question

**Q1. Is the entity shared by more than one system or process with material cost of inconsistency?**

## Decision Logic

- **Q1 = NO** → no MDM; ensure an authoritative source ([[Each Data Element Has an Authoritative Source]]).
- **Q1 = YES** → **Q2. Is it a code list / classification rather than a business entity?** (see [[Reference Data]] vs [[Master Data]])
  - **YES** → evaluate [[Reference Data Hub]].
  - **NO** → **Q3. Is consistency needed operationally (in source systems), or only for analytics?**
    - **Analytics only** → [[Master Data Hub]] — consolidation style.
    - **Operationally** → **Q4. Can authoring be moved to one place?**
      - **YES** → [[Master Data Hub]] — centralized style.
      - **NO** → **Q5. Can sources accept updates back from the hub?**
        - **YES** → [[Master Data Hub]] — coexistence style.
        - **NO** → [[Master Data Hub]] — registry style.

## Outcomes

| Path | Evaluate |
|---|---|
| not shared | authoritative source only |
| code list | [[Reference Data Hub]] |
| analytics only | consolidation hub |
| single authoring point | centralized hub |
| bidirectional sync possible | coexistence hub |
| otherwise | registry hub |

## Assumptions

- Ownership for the entity exists ([[Data Has an Accountable Owner]]).

## Limitations

- Styles are commonly combined and evolve over time (e.g. consolidation → coexistence).
