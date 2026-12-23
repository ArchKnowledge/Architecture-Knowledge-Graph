---
id: DA-CON-0008
type: concept
title: Logical Data Model
domain: Data Modeling
layer:
- logical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
maturity: 3
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.2
created: 2026-09-29
updated: 2026-12-23
review_cycle: semiannual
review_date: 2027-03-29
sources: []
evidence: []
definition: A data model that structures information in a chosen data paradigm (e.g. relational, dimensional, graph, document) with keys, relationships and constraints, independent of a specific product.
aliases:
- LDM
specializes:
- '[[Data Model]]'
realizes:
- '[[Information Model]]'
---

# Logical Data Model

## Definition

A Logical Data Model structures information in a chosen data paradigm — relational, dimensional, graph, document — with keys, relationships and constraints, independent of a specific database product.

## Explanation

Decisions at this layer include normalization level, identifier strategy, the temporal modeling approach (e.g. [[Bitemporal Data Model]] versus [[Slowly Changing Dimension Type 2]]) and paradigm-specific structures. It [[Information Model|realizes the information model]] and is realized by the [[Physical Data Model]].

## Distinctions

- Not product-specific: data types are logical (e.g. "date", "amount"), not `DATETIME2(7)`.
- Not paradigm-independent: that is the [[Information Model]]. [[Select Data Modeling Paradigm]] helps to choose one.

## Examples

- A third-normal-form relational model of orders with surrogate and natural keys.
- A dimensional model with a Sales fact and conformed Customer dimension.
