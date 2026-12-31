---
id: DA-TEC-0030
type: technology
title: Eclipse Dataspace Components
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
  - "Eclipse Dataspace Components documentation, https://eclipse-edc.github.io/documentation/"
evidence:
  - {type: source-check, ref: "Eclipse Dataspace Components, Documentation", date: 2026-12-24, note: "Grade A for the product itself. Supports: a framework for sharing data between organisations, built on the concept of data spaces. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/260", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Open-source building blocks for sharing data between many organisations.
vendor: Eclipse Foundation project (open source)
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Data Space]]'
---

# Eclipse Dataspace Components

## Purpose

Take part in a data space, or set one up.

## Capabilities

- Gives each participant the software to offer data and to ask for it.

## Limitations

- It is a framework for developers, and not a finished product.
- The agreements between the participants are the larger part of the work.

## Architecture Role

Connection of each participant to the others in a [[Data Space]].

## Applicable Patterns

[[Data Space]]

## Alternatives

[[Partner Interface]] or [[File Exchange]] when there are only a few partners.

## Integration

Each participant runs it beside its own systems.

## Verification Notes

An example of the pattern, not a recommendation. Versions and support dates were not looked up.
