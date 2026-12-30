---
id: DA-PAT-0007
type: pattern
title: Data Virtualization
domain: Data Integration
layer:
- logical
- technical
status: proposed
quality: draft
confidence: high
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-09-29
updated: 2026-12-30
sources:
  - "Halevy, Rajaraman & Ordille, Data Integration: The Teenage Years, VLDB 2006, https://www.cs.ubc.ca/~rap/teaching/534P/2011/readings/halevyVldb06.pdf"
  - "EDPB, Guidelines 05/2021 on the interplay between Article 3 and Chapter V of the GDPR, version 2.0, 2023, https://www.edpb.europa.eu/system/files/documents/2023-02/edpb_guidelines_05-2021_interplay_between_the_application_of_art3-chapter_v_of_the_gdpr_v2_en_0.pdf"
evidence:
  - {type: source-check, ref: "Halevy et al. 2006, section 4", date: 2026-12-23, note: "Grade B. Supports, under the name Enterprise Information Integration: queries on a virtual schema are rewritten into queries on the sources, without first loading the data into a warehouse; performance and load on the sources are the main difficulties. Not covered: caching. No archived copy saved yet. Checked by an AI assistant."}
  - {type: source-check, ref: "EDPB, Guidelines 05/2021, on remote access", date: 2026-12-30, note: "Grade A, the joint privacy authorities of the EU. Supports: remote access from a country outside the EU, even only on a screen, is a transfer when the other conditions are met. An employee who travels does not count as another party. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/203", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Provide an integrated, queryable view over multiple sources at query time without physically copying the data.
aliases:
- Data Federation
realizes:
- '[[Data Integration]]'
---

# Data Virtualization

## Problem

Consumers need a combined view of data from several systems, but copying is undesirable (latency, duplication, privacy).

## Context

Exploratory analytics, low-volume operational lookups, regulated data that must stay in place.

## Forces

- Freshness and no duplication vs. performance and source load.

## Solution

A virtualization layer exposes logical views that are translated at query time into queries on the underlying sources, with optional caching.

## Architecture

```text
Consumer → virtual view layer (semantic mapping, security) → source A / source B / source C
```

## Advantages

- Current data, and no copies to govern, as long as no cache is used. A cache is a copy too: it can be out of date, and it needs the same access rules.
- Fast to set up for prototypes.

## Disadvantages

- Performance depends on sources; complex joins across sources are slow.
- No history unless sources keep it.

## Risks

- Operational sources overloaded by analytical queries.
- "The data stays in place" does not settle privacy. Looking at personal data is also using it. When another company does that from outside the EU, it can count as a transfer under the [[GDPR]]. Ask a [[Privacy Specialist]].

## When to Use

- Low volume, high freshness, data must not be copied.

## When Not to Use

- Heavy analytics or history requirements → [[Batch Extract-Transform-Load]] into a platform.

## Alternatives

[[Batch Extract-Transform-Load]], [[Change Data Capture]]. A [[Data Warehouse]] when people analyse much data or need history.

## Examples

- A combined customer view for a service desk over CRM and billing.

## Related Decisions

- [[Select Data Integration Style]]
