---
id: DA-RAR-0001
type: reference-architecture
title: Governed Analytical Data Platform
domain: Data Platforms
layer:
- logical
- physical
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
updated: 2026-12-30
sources:
  - "Microsoft, What is the medallion lakehouse architecture?, https://learn.microsoft.com/en-us/azure/databricks/lakehouse/medallion"
  - "Giebler et al., A Zone Reference Model for Enterprise-Grade Data Lake Management, EDOC 2020, https://doi.org/10.1109/EDOC49727.2020.00017"
  - "Microsoft, Delete records from Delta Lake tables, https://learn.microsoft.com/en-us/azure/databricks/security/privacy/gdpr-delta"
evidence:
  - {type: source-check, ref: "Microsoft, medallion architecture", date: 2026-12-26, note: "Grade C, a vendor on a subject wider than its product. Supports in part: raw data without checks, then a layer with validation and cleaning, then a layer for business users. Not covered: a gate between layers, the catalogue, contracts and ownership. A second independent source is still missing. Checked by an AI assistant."}
  - {type: source-check, ref: "Giebler et al. 2020, sections V and VI, read in the preprint", date: 2026-12-30, note: "Grade B, researchers from a university and a company, independent of the first source. Supports: layers in which data is refined, of which any but the raw one can be left out; a protected part for personal data in each layer; deletion from the raw layer where the law asks for it. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Delete records from Delta Lake tables", date: 2026-12-30, note: "Grade C, a vendor. Supports: delete in the raw layer first, and then in the later layers. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/229", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Reference architecture for an analytical data platform with layered refinement, embedded quality gates, metadata and lineage, and governance built in.
realizes:
- '[[Data Platform]]'
has-part:
- '[[Data Quality Gate]]'
- '[[Metadata Harvesting]]'
depends-on:
- '[[Change Data Capture]]'
- '[[Batch Extract-Transform-Load]]'
governed-by:
- '[[Architecture Governance Model]]'
---

# Governed Analytical Data Platform

## Purpose

Provide a reusable structure for analytical platforms that serve trusted, governed data to BI, analytics and data science.

## Scope

Ingestion to consumption for analytical use. Excludes operational (OLTP) systems and ML model serving.

## Context

Multiple sources, multiple consumers, regulatory reporting, need for history.

## Architecture

```text
Sources ─(CDC / batch / events)─▶ RAW ─[DQ gate]─▶ CONFORMED ─[DQ gate]─▶ CONSUMPTION ─▶ BI / analytics / APIs
                                   │                  │                      │
                                   └──── metadata & lineage harvesting ──────┴──▶ Catalog
                                                  governance: contracts, ownership, classification
```

## Components

| Component | Responsibility | Pattern |
|---|---|---|
| Ingestion | acquire data with lineage | [[Change Data Capture]], [[Batch Extract-Transform-Load]] |
| Raw layer | data as received, for replay; nothing changes, except that personal data can be deleted | [[Layered Data Refinement]] |
| Conformed layer | cleansed, integrated, historized, concept-linked | [[Bitemporal Data Model]] or [[Slowly Changing Dimension Type 2]], [[Concept-to-Model Traceability]] |
| Consumption layer | purpose-built models | dimensional marts |
| Quality | rule evaluation at promotion | [[Data Quality Gate]] |
| Metadata & catalog | technical, business, lineage metadata | [[Metadata Harvesting]], [[Metadata Management Reference Architecture]] |
| Security | classification-driven access | [[Security Classification Control]] |

## Interfaces

- Producer interfaces governed by [[Data Contract|data contracts]].
- Consumer interfaces: SQL, semantic/BI layer, APIs.
- Metadata API to the catalog.

## Data Flows

Source → raw (as received) → conformed (integrated + history) → consumption (fit for use). Issues flow back to source owners.

## Governance

Owners per data product/layer; contracts at ingestion; quality rules owned by producers ([[Quality Is Managed at the Source]]); decisions recorded as ADRs.

## Security

Classification per data set; least-privilege access. Protect personal data from the raw layer on: keep it in a separate, secured part that few people can read, and mask or pseudonymise it before it goes further. When a person's data has to be deleted, delete it in the raw layer first, and then in the later layers. [[Select Data Access Model]] and [[Select Personal Data Protection Technique]] help to choose.

## Operational Considerations

Orchestration, observability (freshness, volume, quality), cost management, reprocessing from raw.

## Variants
Three layers are not mandatory. Only the raw layer is always needed, and every other layer has to earn its place.


[[Data Warehouse]]; [[Data Lakehouse]] (e.g. [[Apache Iceberg]] tables); [[Data Lake]] in front of a warehouse; virtualized consumption ([[Data Virtualization]]). [[Select Data Platform Architecture]] helps to choose.

## Trade-offs

Trust and replayability vs. latency, duplication and cost.

## Implementation Considerations

Start with one domain end-to-end including metadata and quality, rather than all sources raw-only.
