---
id: DA-RAR-0003
type: reference-architecture
title: Metadata Management Reference Architecture
domain: Metadata Management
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
summary: Reference architecture for managing business, technical, operational, semantic, governance, quality, security and lineage metadata in a governed repository with APIs and automation.
realizes:
- '[[Metadata]]'
- '[[Metadata Is Captured by Design]]'
constrained-by:
- '[[ISO IEC 11179 Metadata Registries]]'
supports:
- '[[Data Lineage]]'
- '[[Concept-to-Model Traceability]]'
---

# Metadata Management Reference Architecture

## Purpose

Reusable structure for metadata repositories, catalogs and metadata automation.

## Scope

All nine metadata categories listed in [[Metadata]].

## Context

Growing landscapes where manual documentation cannot keep up.

## Architecture

```text
Harvesters (DBs, pipelines, BI) ─▶ ┐
Modeling tools (models, concepts) ─▶├─▶ Metadata repository (metamodel, versioning, lifecycle) ─▶ Catalog UI
Stewardship (definitions, owners) ─▶┘            │                                               ─▶ Metadata API
Semantic layer (SKOS/OWL vocabularies) ◀────────┘                                                ─▶ Automation (validation, generation)
```

## Components

Metamodel; repository; harvesters ([[Metadata Harvesting]]); curation workflow; semantic vocabulary store ([[SKOS]]); lineage graph; API; policy/quality/security metadata stores.

## Interfaces

Harvest connectors; metadata API (read/write); events for metadata changes.

## Data Flows

Harvested technical metadata linked to curated business metadata and concepts; lineage assembled from design and runtime sources.

## Governance

Metadata has owners and a lifecycle (draft → approved → deprecated); mandatory metadata per asset type ([[Mandatory Metadata Control]]).

## Security

Metadata can itself be sensitive (e.g. revealing personal data locations); role-based access.

## Operational Considerations

Connector maintenance; metamodel evolution; metadata quality monitoring.

## Variants

Single enterprise catalog; federated catalogs with a shared metamodel; knowledge-graph-based metadata (RDF).

## Trade-offs

Automation breadth vs. curation depth; central vs. federated ownership.

## Implementation Considerations

This knowledge base is itself a small metadata repository: schemas = metamodel, validator = controls, export = API precursor.
