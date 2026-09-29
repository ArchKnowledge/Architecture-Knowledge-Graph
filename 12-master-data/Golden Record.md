---
id: DA-CON-0026
type: concept
title: Golden Record
domain: Master Data
layer:
- information
- logical
status: proposed
quality: draft
confidence: high
epistemic_status: common-practice
maturity: 2
publication_tier: community
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-09-29
updated: 2026-09-29
review_cycle: semiannual
review_date: 2027-03-29
sources: []
evidence: []
definition: The consolidated, best-known version of a master data entity, assembled from one or more source records according to survivorship rules.
aliases:
- Best Version of the Truth
part-of:
- '[[Master Data]]'
---

# Golden Record

## Definition

A Golden Record is the consolidated, best-known version of a master data entity, assembled from one or more source records according to matching and survivorship rules.

## Explanation

Creating a golden record requires: identity resolution (match), linking source records (cross-reference), survivorship rules per attribute (which source wins, recency, completeness), and lineage back to contributing records. It is *best-known*, not *true*: its quality depends on sources and rules.

## Distinctions

- A golden record is not necessarily physically stored: in a registry-style hub it can be virtual.

## Examples

- One customer record combining the address from the CRM (most recent) and the birth date from the policy system (most trusted).
