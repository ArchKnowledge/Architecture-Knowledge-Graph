---
id: DA-TEC-0040
type: technology
title: Archivematica
domain: Technologies
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.1
created: 2026-12-26
updated: 2026-12-31
sources:
  - "Archivematica 1.18 documentation, What is Archivematica?, https://www.archivematica.org/en/docs/archivematica-1.18/getting-started/overview/intro/"
  - "Archivematica, home page, https://www.archivematica.org/en/"
evidence:
  - {type: source-check, ref: "Archivematica, home page and What is Archivematica?", date: 2026-12-26, note: "Grade A for the product itself. Supports: processes files from intake to access as the archive standard OAIS describes, and makes packages with the files and their description that do not depend on one system, for storage in a place of your choice. Checked by an AI assistant."}
  - {type: source-check, ref: "Archivematica 1.18, What is Archivematica?", date: 2026-12-31, note: "Grade A for the product itself. Supports: open source, made for keeping digital files usable for a long time, and built on open standards. The earlier check read version 1.17. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/260", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Open-source system that prepares files for an archive, so that they can still be read and trusted after many years.
vendor: Artefactual Systems (open source)
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Separate Archive]]'
---

# Archivematica

## Purpose

Keep files for a long time, with everything that is needed to understand them.

## Capabilities

- Packs files together with their description.
- Uses open standards, so that the packages can be read without this product.
- Leaves the choice of storage to you.

## Limitations

- Made for files and documents. Records from a database must be exported first.
- It does not know your legal retention periods. Record an end date yourself.

## Architecture Role

Step between the system in use and the storage of the archive.

## Applicable Patterns

[[Separate Archive]]

## Alternatives

Cheap storage with a list of what is in it, for simple cases.

## Integration

Processes deliver files with their description; the packages go to separate storage.

## Verification Notes

An example of the pattern, not a recommendation. Versions and support dates were not looked up.
