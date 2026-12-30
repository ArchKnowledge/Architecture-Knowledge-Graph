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
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-09-29
updated: 2026-12-30
sources:
  - "European Commission, Guidelines for the Use of Code Lists v1.00, 2018, https://interoperable-europe.ec.europa.eu/sites/default/files/document/2018-05/Guidelines%20for%20the%20Use%20of%20Code%20Lists%20v1.00.pdf"
  - "HL7, FHIR R4, Terminology Service, https://hl7.org/fhir/R4/terminology-service.html"
evidence:
  - {type: source-check, ref: "Guidelines for the Use of Code Lists, sections 3.3, 3.4 and 3.6", date: 2026-12-23, note: "Grade B. Supports in part: numbered versions, passing new versions to consumers, validity periods for terms, keeping retired codes so that old data stays valid, mappings between lists. Not covered: one central hub inside an organisation. No archived copy saved yet. Checked by an AI assistant."}
  - {type: source-check, ref: "HL7, FHIR R4, Terminology Service", date: 2026-12-30, note: "Grade A for FHIR, grade C in general. Supports: one service for codes, so that applications do not have to know the details of each list. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/219", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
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

One governed store per code list with: code, label(s), definition, validity period, version, mapping to other lists and to [[Controlled Vocabulary|vocabulary]] concepts. Distribution via API, files or events; consumers validate against it. Publish a new code before its start date, so that every system has it in time.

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

[[Master Data Hub]] (if the tool covers reference data), static published files ([[Published Code List]]).

## Examples

- Claim status codes with mapping to a regulator's reporting codes.
- In healthcare, the FHIR standard describes a central service that checks and translates codes for other systems.

## Related Decisions

- [[Select Master Data Hub Style]]
- [[Select Reference Data Management Style]]
