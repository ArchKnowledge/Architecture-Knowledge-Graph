---
id: DA-TEC-0034
type: technology
title: CKAN
domain: Technologies
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-26
updated: 2026-12-31
sources:
  - "CKAN, home page, https://ckan.org/"
  - "CKAN documentation, ckanext-dcat, https://docs.ckan.org/projects/ckanext-dcat/en/latest/"
  - "CKAN documentation, ckanext-dcat, RDF DCAT harvester, https://docs.ckan.org/projects/ckanext-dcat/en/latest/harvester/"
evidence:
  - {type: source-check, ref: "CKAN, home page", date: 2026-12-26, note: "Grade A for the product itself. Supports: open-source software for data hubs and data portals, in use at governments. Checked by an AI assistant."}
  - {type: source-check, ref: "ckanext-dcat, overview and harvester", date: 2026-12-26, note: "Grade A for the product itself. Supports: an extension publishes and reads descriptions of data sets in DCAT, imports them from other places, updates them, and removes what is gone there. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/260", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Open-source software for data portals, which can take over descriptions from other catalogues.
vendor: CKAN project (open source)
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Connected Catalogues]]'
---

# CKAN

## Purpose

Let people find data sets of several organisations in one place.

## Capabilities

- Publishes and searches descriptions of data sets.
- Imports descriptions from other catalogues in the common form DCAT.
- Follows changes: what disappears at the source disappears here too.

## Limitations

- The import from other catalogues needs extra extensions.
- It copies the descriptions, so they are as old as the last import.
- Made for publishing data sets. It does not look inside your databases by itself.

## Architecture Role

Shared catalogue above the catalogues of each organisation.

## Applicable Patterns

[[Connected Catalogues]]

## Alternatives

One [[Data Catalogue]] for everybody.

## Integration

Each organisation publishes a file or address with its descriptions in DCAT.

## Verification Notes

An example of the pattern, not a recommendation. Versions and support dates were not looked up.
