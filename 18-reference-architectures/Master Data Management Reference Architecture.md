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
publication_tier: architect
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-09-29
updated: 2026-09-29
review_cycle: semiannual
review_date: 2027-03-29
sources: []
evidence: []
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
