---
id: DA-RAR-0002
type: reference-architecture
title: Master Data Management Reference Architecture
domain: Master Data
layer:
- logical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-09-29
updated: 2026-12-31
sources:
  - "Microsoft, Data governance with Semarchy, https://learn.microsoft.com/en-us/purview/data-governance-master-data-management-semarchy"
  - "Microsoft, Data governance with Profisee, https://learn.microsoft.com/en-us/purview/data-governance-master-data-management-profisee"
  - "Vaughan and Stedman, What is master data management (MDM)?, TechTarget, https://www.techtarget.com/searchdatamanagement/tutorial/The-evolution-of-MDM-architecture"
evidence:
  - {type: source-check, ref: "Semarchy with Microsoft Purview, data flow", date: 2026-12-26, note: "Grade C, about one product. Supports: load from sources, check, match and merge with survivorship rules into golden records, let people correct them, and pass them on to other systems, also as events. Checked by an AI assistant."}
  - {type: source-check, ref: "Profisee with Microsoft Purview, dataflow", date: 2026-12-26, note: "Grade C, about another product. Supports the same flow, and sends records that fail a check to data stewards. Neither covers a reference data hub, the four styles or approval of survivorship rules by owners. Checked by an AI assistant."}
  - {type: source-check, ref: "Vaughan and Stedman, What is master data management (MDM)?", date: 2026-12-30, note: "Grade C, a trade magazine, not tied to one product. Supports the four styles: registry, consolidation, coexistence and centralized; with consolidation, the operational systems keep using their own data. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/229", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/273", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Reference architecture for managing shared master data with a hub, stewardship workflow, reference data management and distribution.
realizes:
- '[[Master Data]]'
has-part:
- '[[Reference Data Hub]]'
governed-by:
- '[[Data Owner]]'
---

# Master Data Management Reference Architecture

## Purpose

Reusable structure for consistent, governed master and reference data.

## Scope

Master data entities (party, product, location) and reference data code lists.

## Context

Entities maintained in several systems with inconsistent identifiers and values.

## Architecture

```text
Source systems ⇄ integration ⇄ MDM hub (match · merge · survivorship · cross-reference · golden record)
                                   │            ▲
                                   ▼            │ stewardship workflow (Data Steward)
                           distribution (API / events / batch) → consumers & analytical platform
Reference Data Hub (code lists, mappings, validity) ─▶ hub, sources, consumers
```

## Components

[[Master Data Hub]] (style per [[Select Master Data Hub Style]]); [[Reference Data Hub]]; stewardship workflow; data quality services; distribution services.

## Interfaces

Inbound from sources (CDC/batch/API); outbound APIs and events; steward UI.

## Data Flows

Source records → match/merge → [[Golden Record]] → distribution; steward decisions → hub → sources (coexistence/centralized styles).

## Governance

Owners per entity; stewards resolve match exceptions; survivorship rules approved by owners.

## Security

Party data is typically personal data ([[GDPR]]): minimisation, purpose limitation, access control.

## Operational Considerations

Match tuning and the backlog of steward tasks. When the hub is down, other systems work on with their own copy. People may then see old data for a while, so decide for each system whether that is acceptable. Make sure that a merge can be undone; see [[Merging Without a Way Back]].

## Variants

Without a hub: [[One Existing System Leads]], and the others take a copy. With a hub: registry, consolidation, coexistence or centralized. [[Master Data Architecture Decision Tree]] helps to choose.

## Trade-offs

Control and consistency vs. invasiveness and organisational change.

## Implementation Considerations

Start with one entity, and evolve when ownership is established. Let the decision tree choose the style. Consolidation suits reports, but not systems that need the right data all day.
