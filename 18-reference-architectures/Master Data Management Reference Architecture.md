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
version: 0.1.1
created: 2026-09-29
updated: 2026-12-26
sources:
  - "Microsoft, Data governance with Semarchy, https://learn.microsoft.com/en-us/purview/data-governance-master-data-management-semarchy"
  - "Microsoft, Data governance with Profisee, https://learn.microsoft.com/en-us/purview/data-governance-master-data-management-profisee"
evidence:
  - {type: source-check, ref: "Semarchy with Microsoft Purview, data flow", date: 2026-12-26, note: "Grade C, about one product. Supports: load from sources, check, match and merge with survivorship rules into golden records, let people correct them, and pass them on to other systems, also as events. Checked by an AI assistant."}
  - {type: source-check, ref: "Profisee with Microsoft Purview, dataflow", date: 2026-12-26, note: "Grade C, about another product. Supports the same flow, and sends records that fail a check to data stewards. Neither covers a reference data hub, the four styles or approval of survivorship rules by owners. Checked by an AI assistant."}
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

Match tuning, backlog of steward tasks, hub availability as critical service.

## Variants

Registry, consolidation, coexistence, centralized (see [[Master Data Architecture Decision Tree]]).

## Trade-offs

Control and consistency vs. invasiveness and organisational change.

## Implementation Considerations

Start with one entity and a consolidation style; evolve when ownership is established.
