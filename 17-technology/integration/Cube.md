---
id: DA-TEC-0026
type: technology
title: Cube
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
  - "Cube documentation, Data modeling, https://cube.dev/docs/product/data-modeling/overview"
evidence:
  - {type: source-check, ref: "Cube, Data modeling", date: 2026-12-24, note: "Grade A for the product itself. Supports: each metric is defined once in a data model, and reports, applications and AI assistants get the same answer from it. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/260", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Semantic layer in which you define metrics once for several tools.
vendor: Cube (open-source core, and a cloud service)
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Metrics in a Shared Semantic Layer]]'
---

# Cube

## Purpose

Give every report the same number for the same question.

## Capabilities

- Defines metrics in a data model, which is kept as code.
- Reports, applications and AI assistants ask their questions there.

## Limitations

- Tools that skip the layer still make their own numbers.
- It is one more system between the data and the report.

## Architecture Role

Layer between the [[Data Warehouse]] and the tools that show data.

## Applicable Patterns

[[Metrics in a Shared Semantic Layer]]

## Alternatives

The semantic layer of a reporting tool or data platform.

## Integration

Tools connect through SQL or a web interface.

## Verification Notes

An example of the pattern, not a recommendation. Versions and support dates were not looked up.
