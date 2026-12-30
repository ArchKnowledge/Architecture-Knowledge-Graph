---
id: DA-PAT-0011
type: pattern
title: Metadata Harvesting
domain: Metadata Management
layer:
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-09-29
updated: 2026-12-30
sources:
  - "DataHub, Metadata Ingestion, https://docs.datahub.com/docs/metadata-ingestion"
  - "Open Archives Initiative, Protocol for Metadata Harvesting (OAI-PMH) 2.0, https://www.openarchives.org/OAI/openarchivesprotocol.html"
  - "DataHub, Stateful Ingestion, https://docs.datahub.com/docs/metadata-ingestion/docs/dev_guides/stateful"
  - "OpenMetadata documentation, Auto-Classification, https://docs.open-metadata.org/latest/how-to-guides/data-governance/classification/auto-classification"
evidence:
  - {type: source-check, ref: "DataHub, Metadata Ingestion", date: 2026-12-23, note: "Grade B, documentation of one product. Supports: connectors read metadata from databases, pipelines and reporting tools on a schedule, or receive it when something happens. Checked by an AI assistant."}
  - {type: source-check, ref: "OAI-PMH, section 2.1", date: 2026-12-23, note: "Grade A for the term. Supports: a harvester collects metadata from repositories. Made for libraries and archives, not for data platforms. Checked by an AI assistant."}
  - {type: source-check, ref: "DataHub, Stateful Ingestion", date: 2026-12-30, note: "Grade A for this product. Supports: tables that are gone since the last run are marked as removed, except when more than a set share is missing. Checked by an AI assistant."}
  - {type: source-check, ref: "OpenMetadata documentation, Auto-Classification", date: 2026-12-30, note: "Grade A for this product. Supports: a catalogue can read sample records and store them. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/225", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Automatically extract technical, operational and lineage metadata from source systems, pipelines and tools into a central metadata repository on a schedule or event basis.
realizes:
- '[[Metadata Is Captured by Design]]'
produces:
- '[[Data Lineage]]'
- '[[Metadata]]'
part-of:
- '[[Metadata Management Reference Architecture]]'
---

# Metadata Harvesting

## Problem

Manually maintained catalogs are incomplete and outdated.

## Context

Heterogeneous landscapes with databases, pipelines and BI tools.

## Forces

- Automation breadth vs. metadata depth (business meaning cannot be harvested).

## Solution

Connectors read schemas, job definitions, query logs and run events; normalise into the repository's metamodel; link harvested technical assets to curated business metadata (concepts, owners). Mark tables that have disappeared as removed, but stop if very many seem gone at once, because then the connection is probably broken.

## Architecture

```text
DBs / pipelines / BI → connectors → normalise (metamodel) → metadata repository → catalog UI / API
                                                          ↖ curated business metadata
```

## Advantages

- Current technical metadata and lineage at low marginal cost.

## Disadvantages

- Connector coverage gaps; lineage through custom code is hard.

## Risks

- A catalog full of harvested but unexplained assets ("metadata swamp").
- The tool also copies sample records, so that personal data ends up in the catalogue. Check this before you connect a system.

## When to Use

- More than a handful of systems; lineage required.

## When Not to Use

- Very small landscapes where curated documentation suffices.

## Alternatives

Manual curation; metadata-driven development (generate pipelines from metadata).

## Examples

- Nightly harvest of warehouse schemas plus runtime lineage events from orchestration.

## Related Decisions

- [[Select Metadata Catalogue Approach]]
