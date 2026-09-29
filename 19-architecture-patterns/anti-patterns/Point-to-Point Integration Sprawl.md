---
id: DA-APT-0003
type: anti-pattern
title: Point-to-Point Integration Sprawl
domain: Data Integration
layer:
- logical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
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
summary: Systems are integrated through many individually built point-to-point interfaces, each with its own mapping, semantics and quality handling.
violates:
- '[[Each Data Element Has an Authoritative Source]]'
mitigated-by:
- '[[Master Data Hub]]'
---

# Point-to-Point Integration Sprawl

## Problem

Every new need creates another direct interface; the number of interfaces grows towards n × (n−1).

## Symptoms

- Nobody has an overview of interfaces.
- The same data transformed differently in several interfaces.
- Changes in one system break unknown consumers.

## Root Causes

- Project-by-project funding; no integration architecture or authoritative sources.

## Consequences

- High change cost; inconsistent data; fragile landscape.

## Detection

- Interface inventory and [[Data Lineage|lineage]] show multiple copies of the same entity with different transformations.

## Remediation

- Designate authoritative sources; introduce hubs or shared platforms; govern interfaces with [[Data Contract|contracts]].

## Alternative Patterns

[[Master Data Hub]], [[Change Data Capture]] to a shared platform, [[Data Contract]].

## When It May Be Acceptable

Very few systems with stable interfaces.
