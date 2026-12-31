---
id: DA-CON-0029
type: concept
title: Data Integration
domain: Data Integration
layer:
- logical
- physical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
maturity: 2
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-09-29
updated: 2026-12-31
sources:
- IBM, What is data integration?, https://www.ibm.com/think/topics/data-integration
- AWS, What is data integration?, https://aws.amazon.com/what-is/data-integration/
evidence:
  - {type: source-check, ref: "IBM, What is data integration?", date: 2026-12-24, note: "Grade C, a vendor on a wide subject. Supports the definition: combining data from several sources into one coherent form for a purpose. The table of styles is not from this source. Checked by an AI assistant."}
  - {type: source-check, ref: "AWS, What is data integration?", date: 2026-12-24, note: "Grade C, a vendor on a wide subject. Supports: data can be moved to one place, or combined virtually without moving it. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/252", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
definition: The combination of data from different sources, and its movement between systems, so that it can be used consistently for a shared purpose.
part-of:
- '[[Data Architecture]]'
governed-by:
- '[[Data Contract]]'
decided-by:
- '[[Select Data Integration Style]]'
---

# Data Integration

## Definition

Data Integration is the combination of data from different sources, and its movement between systems, so that it can be used consistently for a shared purpose.

## Explanation

Integration styles differ in latency, coupling, and where transformation happens:

| Style | Latency | Coupling | Pattern |
|---|---|---|---|
| Batch | hours–days | low runtime coupling | [[Batch Extract-Transform-Load]] |
| Small batches | minutes | low runtime coupling | [[Micro-Batch Processing]] |
| Change-based | seconds–minutes | medium | [[Change Data Capture]] |
| Event-based | seconds | domain events as contract | [[Event-Driven Integration]] |
| Virtual | query-time | high runtime coupling | [[Data Virtualization]] |
| By hand | as old as the last time somebody did it | none | [[Small Job by Hand]], for a few figures a few times a year |

The semantic side of integration (do these fields mean the same?) is often the harder part; see [[Meaning Before Representation]]. Interfaces should be governed by explicit [[Data Contract|data contracts]]. Anti-pattern: [[Point-to-Point Integration Sprawl]].

## Distinctions

- Integration vs [[Interaction Style]]: bringing data together, or one system that needs something from another.
- Integration vs [[Data Migration]]: permanent vs transitional.

## Examples

- Replicating customer changes from CRM to the data warehouse via CDC every minute.
