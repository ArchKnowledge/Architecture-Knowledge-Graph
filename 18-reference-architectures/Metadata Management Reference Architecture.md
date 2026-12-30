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
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-30
sources:
  - "Hellerstein et al., Ground: A Data Context Service, CIDR 2017, https://www.cidrdb.org/cidr2017/papers/p111-hellerstein-cidr17.pdf"
  - "Halevy et al., Goods: Organizing Google's Datasets, SIGMOD 2016, https://doi.org/10.1145/2882903.2903730"
  - "OpenLineage, About OpenLineage, https://openlineage.io/docs/"
evidence:
  - {type: source-check, ref: "Hellerstein et al. 2017, figure 1 and sections 3 and 4", date: 2026-12-26, note: "Grade B. Supports: one shared metamodel in the centre, with an API for applications, and services for crawling, versioned storage, search and access rights around it; applications can subscribe to changes. Checked by an AI assistant."}
  - {type: source-check, ref: "Halevy et al. 2016, sections 1 to 3", date: 2026-12-26, note: "Grade B. Supports: a central catalogue filled by crawling storage systems and logs, with owners, schemas and provenance, which users can add to. Neither covers approval of metadata, mandatory metadata or a vocabulary store. Checked by an AI assistant."}
  - {type: source-check, ref: "OpenLineage, About OpenLineage", date: 2026-12-30, note: "Grade A for the standard. Supports: an open standard with which different systems record which job made which data set. The starting advice is our own. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/229", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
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

Harvest connectors; metadata API (read/write); events for metadata changes. Use an open standard for the origin of data, such as [[OpenLineage]], so that you are not tied to one product.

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

Start with the data that people ask for most, and record its meaning, its owner and its origin. Add the rest when somebody needs it. A simple list is sometimes enough; [[Select Metadata Catalogue Approach]] helps to choose.
