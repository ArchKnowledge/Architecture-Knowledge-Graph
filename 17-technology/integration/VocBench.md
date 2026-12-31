---
id: DA-TEC-0039
type: technology
title: VocBench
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
  - "VocBench, home page, https://vocbench.uniroma2.it/"
  - "VocBench documentation, Versioning, https://vocbench.uniroma2.it/doc/user/versioning.jsf"
  - "VocBench documentation, History and validation, https://vocbench.uniroma2.it/doc/user/history_and_validation.jsf"
evidence:
  - {type: source-check, ref: "VocBench, home page", date: 2026-12-26, note: "Grade A for the product itself. Supports: a free web application in which people maintain vocabularies and code lists together, managed by the Publications Office of the EU. Checked by an AI assistant."}
  - {type: source-check, ref: "VocBench, Versioning, and History and validation", date: 2026-12-26, note: "Grade A for the product itself. Supports: a version can be sealed so that it no longer changes, and every change is recorded. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/260", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Open-source web application in which a group maintains code lists and vocabularies together.
vendor: Publications Office of the EU and University of Rome Tor Vergata (open source)
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Reference Data Hub]]'
---

# VocBench

## Purpose

Maintain code lists in one place, with several people.

## Capabilities

- Keeps lists with labels in several languages.
- Seals a version, so that everybody can refer to the same one.
- Records every change.

## Limitations

- Stores lists as RDF, such as [[SKOS]]. Systems that expect a simple table need a conversion.
- Made for maintaining lists. Passing them on to all systems is work of your own.

## Architecture Role

Place where the owners of code lists do their work.

## Applicable Patterns

[[Reference Data Hub]]

## Alternatives

A product for master data that also manages code lists, such as [[Semarchy xDM]]; a table with an owner, for a few lists.

## Integration

Publish a sealed version as a file, and let systems load it.

## Verification Notes

An example of the pattern, not a recommendation. Versions and support dates were not looked up.
