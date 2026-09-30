---
id: DA-PAT-0013
type: pattern
title: Reference Data Hub
domain: Reference Data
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
summary: Maintain code lists centrally with versions, validity periods and cross-list mappings, and distribute them to consuming systems.
realizes:
- '[[Reference Data]]'
- '[[Each Data Element Has an Authoritative Source]]'
alternative-to:
- '[[Master Data Hub]]'
---

# Reference Data Hub

## Problem

Code lists are copied into every application and drift apart.

## Context

Many systems using the same classifications (status codes, product types, external code lists).

## Forces

- Local extensions vs. central consistency.

## Solution

One governed store per code list with: code, label(s), definition, validity period, version, mapping to other lists and to [[Controlled Vocabulary|vocabulary]] concepts. Distribution via API, files or events; consumers validate against it.

## Architecture

```text
Steward → Reference Data Hub (versions, mappings) → publish → systems / platform / catalog
```

## Advantages

- Consistent classification; controlled change.

## Disadvantages

- Additional component; synchronisation latency.

## Risks

- Retiring a code without validity periods breaks historical data.

## When to Use

- Code lists shared by several systems or used in regulatory reporting.

## When Not to Use

- Truly local, application-internal enumerations.

## Alternatives

[[Master Data Hub]] (if the tool covers reference data), static published files.

## Examples

- Claim status codes with mapping to a regulator's reporting codes.

## Related Decisions

- [[Select Master Data Hub Style]]
