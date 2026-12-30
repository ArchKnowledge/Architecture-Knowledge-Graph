---
id: DA-PRI-0006
type: principle
title: Metadata Is Captured by Design
domain: Metadata Management
layer:
- cross-layer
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
  - "Halevy et al., Goods: Organizing Google's Datasets, SIGMOD 2016, https://research.google/pubs/goods-organizing-googles-datasets/"
evidence:
  - {type: source-check, ref: "Halevy et al. 2016, sections 1 and 2.4", date: 2026-12-30, note: "Grade B, a paper about one company. Supports: technical metadata can be collected afterwards for very many data sets, without asking the teams to change their work; some of it then stays uncertain. The system in the paper also derives owners; recording them straight away is our own advice. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/231", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Metadata is produced as part of designing and delivering data assets, preferably automatically, rather than documented afterwards.
assessed-by:
- '[[Metadata Is Captured and Maintained]]'
---

# Metadata Is Captured by Design

## Statement

Metadata shall be produced as part of designing and delivering data assets — preferably automatically — rather than documented afterwards.

## Rationale

Metadata documented afterwards is incomplete and quickly outdated. Metadata created in the delivery flow is current by construction.

## Implications

- Definition of Done for data assets includes mandatory metadata ([[Mandatory Metadata Control]]).
- Technical and lineage metadata are harvested from tools ([[Metadata Harvesting]]); business metadata is captured in the modeling workflow. Harvesting can also happen afterwards. Meaning cannot be harvested, and an owner that a tool derives can be wrong, so people record both straight away.

## Consequences

- Positive: current catalog, reliable lineage.
- Negative: tooling investment; requires metadata standards.

## Applicability

All governed data assets.

## Exceptions

Legacy assets are catalogued incrementally, prioritised by use and risk.

## Related Principles

- [[Governance Is Embedded in Delivery]]
