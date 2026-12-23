---
id: DA-CON-0027
type: concept
title: Reference Data
domain: Reference Data
layer:
- semantic
- information
- logical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
maturity: 2
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-23
review_cycle: semiannual
review_date: 2027-03-29
sources:
  - "IBM, What is master data management (MDM)?, https://www.ibm.com/think/topics/master-data-management"
evidence:
  - {type: source-check, ref: "IBM, What is master data management", date: 2026-12-23, note: "Grade B. Supports: data used to classify or categorise other data, such as country and currency codes. Treats it as a kind of data next to master data. Does not cover versions of codes. Checked by an AI assistant."}
definition: Sets of permissible values — codes and their meanings — used to classify or categorise other data, often defined by external bodies and shared across systems.
aliases:
- Code List
- Code Table
represents:
- '[[Controlled Vocabulary]]'
distinct-from:
- '[[Metadata]]'
governed-by:
- '[[Data Steward]]'
---

# Reference Data

## Definition

Reference Data are sets of permissible values — codes and their meanings — used to classify or categorise other data. They are often defined by external bodies (e.g. country and currency codes) and shared across systems.

## Explanation

Reference data typically realizes a [[Controlled Vocabulary]] or [[Taxonomy]] at the data level. Architectural concerns: authoritative source per code list, versioning and validity periods of codes, mappings between code lists, and distribution ([[Reference Data Hub]]).

Codes change over time: a code can be retired while historical data still uses it. Code lists therefore need their own [[Temporal Data Management|temporal management]].

## Distinctions

- vs [[Master Data]]: see there.
- vs [[Metadata]]: reference data values appear *in* business data.

## Examples

- Country codes, currency codes, claim status codes, product categories.
