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
version: 0.2.0
created: 2026-09-29
updated: 2026-12-23
review_cycle: semiannual
review_date: 2027-01-25
sources:
  - "DataHub, Metadata Ingestion, https://docs.datahub.com/docs/metadata-ingestion"
  - "Open Archives Initiative, Protocol for Metadata Harvesting (OAI-PMH) 2.0, https://www.openarchives.org/OAI/openarchivesprotocol.html"
evidence:
  - {type: source-check, ref: "DataHub, Metadata Ingestion", date: 2026-12-23, note: "Grade B, documentation of one product. Supports: connectors read metadata from databases, pipelines and reporting tools on a schedule, or receive it when something happens. Checked by an AI assistant."}
  - {type: source-check, ref: "OAI-PMH, section 2.1", date: 2026-12-23, note: "Grade A for the term. Supports: a harvester collects metadata from repositories. Made for libraries and archives, not for data platforms. Checked by an AI assistant."}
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

Connectors read schemas, job definitions, query logs and run events; normalise into the repository's metamodel; link harvested technical assets to curated business metadata (concepts, owners).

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

## When to Use

- More than a handful of systems; lineage required.

## When Not to Use

- Very small landscapes where curated documentation suffices.

## Alternatives

Manual curation; metadata-driven development (generate pipelines from metadata).

## Examples

- Nightly harvest of warehouse schemas plus runtime lineage events from orchestration.

## Related Decisions

- None yet; candidate decision "Metadata Architecture" (see recommended next batch).
