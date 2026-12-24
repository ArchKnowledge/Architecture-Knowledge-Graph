---
id: DA-IDX-0000
type: index
title: Knowledge Graph Home
domain: Foundations
scope: all
description: Entry point of the Data Architecture Knowledge Base.
---

# Knowledge Graph Home

The **Data Architecture Knowledge Base (DAKB)** is a governed knowledge graph of interconnected knowledge objects — concepts, principles, patterns, decisions, governance, standards, technologies and assessments — stored as Markdown with typed relationships in YAML front matter.

> **Status of release 0.1:** every object is `proposed` / quality `draft`. Nothing here has been approved by a human architect yet. Generation is not approval — see [[Knowledge Repository Governance]].

## Start here

- The layer model: [[Architecture Layer]]
- The discipline: [[Data Architecture]]
- How it is governed: [[Architecture Governance Model]] · [[Decision Rights Model]] · [[Governance Lifecycle]]
- How knowledge quality is judged: [[Knowledge Quality Model]] · [[Knowledge Base Maturity Model]]

## Navigating the chain (spec §37)

One example path from concept to assessment, without leaving the knowledge base:

| Step | Object | Relationship to next |
|---|---|---|
| Concept | [[Temporal Data Management]] | realized-by → |
| Pattern | [[Bitemporal Data Model]] | recommended-by → |
| Decision logic | [[Database History Pattern Decision Tree]] | supports → |
| Decision | [[Select Historical Data Strategy]] | decides → |
| Architecture | [[Governed Analytical Data Platform]] | governed-by → |
| Governance | [[Architecture Governance Model]] → [[Decision Rights Model]] (the [[Data Architect]] decides) | |
| Implementation | [[SQL Server Temporal Tables]] implements [[System-Versioned History Table]] | |
| Assessment | [[History Requirements Are Specified]] assesses [[Temporal Data Management]] | |

Other entry chains: [[Master Data]] → [[Master Data Hub]] → [[Master Data Architecture Decision Tree]] → [[Select Master Data Hub Style]] → [[Master Data Management Reference Architecture]]; [[Semantic Model]] → [[Concept-to-Model Traceability]] → [[Semantic Modeling Approach Decision Tree]] → [[Select Semantic Modeling Formalism]].

## Domains

★ = release 0.1 priority domain.

<!-- BEGIN GENERATED -->
| # | Domain | Objects | Map |
|---|---|---|---|
| 01 | Foundations | 7 | [[Foundations Domain]] |
| 02 | Architecture ★ | 28 | [[Architecture Domain]] |
| 03 | Data Modeling ★ | 25 | [[Data Modeling Domain]] |
| 04 | Semantic Architecture ★ | 14 | [[Semantic Architecture Domain]] |
| 05 | Metadata Management ★ | 14 | [[Metadata Management Domain]] |
| 06 | Data Governance ★ | 37 | [[Data Governance Domain]] |
| 07 | Data Quality ★ | 11 | [[Data Quality Domain]] |
| 08 | Data Platforms ★ | 39 | [[Data Platforms Domain]] |
| 09 | Data Integration | 48 | [[Data Integration Domain]] |
| 10 | Data Lifecycle ★ | 17 | [[Data Lifecycle Domain]] |
| 11 | Data Migration ★ | 6 | [[Data Migration Domain]] |
| 12 | Master Data | 12 | [[Master Data Domain]] |
| 13 | Reference Data | 9 | [[Reference Data Domain]] |
| 14 | Analytics & BI | 8 | [[Analytics & BI Domain]] |
| 15 | Data Security & Privacy | 18 | [[Data Security & Privacy Domain]] |
| 16 | Architecture Governance ★ | 28 | [[Architecture Governance Domain]] |
| 17 | Technologies | 26 | [[Technologies Domain]] |
| 18 | Reference Architectures | 3 | [[Reference Architectures Domain]] |
| 19 | Architecture Patterns | 150 | [[Architecture Patterns Domain]] |
| 20 | Architecture Decisions | 42 | [[Architecture Decisions Domain]] |
| 21 | Assessments & Maturity | 12 | [[Assessments & Maturity Domain]] |
| 22 | Templates & Artifacts | 4 | [[Templates & Artifacts Domain]] |
| 23 | Examples & Case Studies | 6 | [[Examples & Case Studies Domain]] |
| 24 | Standards & Regulations | 10 | [[Standards & Regulations Domain]] |
| 25 | Decision Intelligence | 75 | [[Decision Intelligence Domain]] |

| Type | Count |
|---|---|
| Concepts | 46 |
| Principles | 10 |
| Patterns | 123 |
| Anti-Patterns | 27 |
| Decisions | 42 |
| Decision Trees | 31 |
| Reference Architectures | 3 |
| Technologies | 26 |
| Standards | 10 |
| Governance Models & Processes | 8 |
| Roles | 15 |
| Controls | 8 |
| Processes | 1 |
| Assessments | 3 |
| Assessment Criteria | 10 |
| Templates | 4 |
| Requirements | 1 |
| Examples | 5 |
| **Total knowledge objects** | **419** |
<!-- END GENERATED -->
