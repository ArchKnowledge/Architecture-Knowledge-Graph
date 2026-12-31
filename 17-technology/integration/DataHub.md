---
id: DA-TEC-0018
type: technology
title: DataHub
domain: Technologies
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-24
updated: 2026-12-31
sources:
  - "DataHub documentation, What is DataHub?, https://docs.datahub.com/docs/features"
evidence:
  - {type: source-check, ref: "DataHub, What is DataHub?", date: 2026-12-24, note: "Grade A for the product itself. Supports: search over data sets and reports, origin of data, owners, collecting metadata from systems, and interfaces for other software. It is also offered as a cloud service. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/260", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Open-source data catalogue that collects metadata from many systems and makes it searchable.
vendor: DataHub project (open source, and a cloud service)
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Data Catalogue]]'
- '[[Metadata Harvesting]]'
---

# DataHub

## Purpose

Let people find data, see where it comes from, and know who is responsible.

## Capabilities

- Searches data sets, reports and other data in one place.
- Shows the origin of data and its owner.
- Collects metadata from systems, and has interfaces for other software.

## Limitations

- Does not write the explanations; people still have to do that.
- You run and update it yourself, unless you use the cloud service.

## Architecture Role

Catalogue in the [[Metadata Management Reference Architecture]].

## Applicable Patterns

[[Data Catalogue]], [[Metadata Harvesting]]

## Alternatives

OpenMetadata, which is also open source; catalogues of cloud suppliers.

## Integration

Collects from databases, pipelines and report tools with connectors.

## Verification Notes

An example of the pattern, not a recommendation. Versions and support dates were not looked up.
