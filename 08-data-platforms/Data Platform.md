---
id: DA-CON-0028
type: concept
title: Data Platform
domain: Data Platforms
layer:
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
version: 0.1.2
created: 2026-09-29
updated: 2026-12-24
sources:
- IBM, What is a data platform?, https://www.ibm.com/think/topics/data-platform
evidence:
  - {type: source-check, ref: "IBM, What is a data platform?", date: 2026-12-24, note: "Grade C, a vendor on a wide subject. Supports the definition for the largest part: a technology solution to collect, store, transform, analyse and govern data. It names five layers, and our list of capabilities is longer. Checked by an AI assistant."}
definition: The integrated set of technical capabilities — storage, processing, integration, metadata, security and operations — on which data is stored, transformed and served.
part-of:
- '[[Data Architecture]]'
constrained-by:
- '[[Technology-Neutral Architecture First]]'
---

# Data Platform

## Definition

A Data Platform is the integrated set of technical capabilities — storage, processing, integration, metadata, security and operations — on which data is stored, transformed and served.

## Explanation

A platform is described first in terms of **capabilities** (technology-neutral), then realized by products. Typical capability groups: ingestion, storage, processing, serving, [[Metadata|metadata]] and catalog, [[Data Quality|quality]], security and access, orchestration, observability.

Platform styles include operational databases, [[Data Warehouse|data warehouses]], [[Data Lake|data lakes]], [[Data Lakehouse|lakehouses]] and streaming platforms. [[Select Data Platform Architecture]] helps to choose between them. [[Layered Data Refinement]] is a common structuring pattern; [[Governed Analytical Data Platform]] is the reference architecture in this knowledge base.

## Distinctions

- Platform vs [[Data Architecture]]: the platform is the realization substrate; architecture also covers meaning, models and governance.

## Examples

- A cloud lakehouse using [[Apache Iceberg]] tables, an orchestration service and a catalog.
