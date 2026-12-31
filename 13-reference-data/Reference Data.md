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
version: 0.3.0
created: 2026-09-29
updated: 2026-12-31
sources:
  - "IBM, What is master data management (MDM)?, https://www.ibm.com/think/topics/master-data-management"
evidence:
  - {type: source-check, ref: "IBM, What is master data management", date: 2026-12-23, note: "Grade B. Supports: data used to classify or categorise other data, such as country and currency codes. Treats it as a kind of data next to master data. Does not cover versions of codes. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/252", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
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

Reference data typically realizes a [[Controlled Vocabulary]] or [[Taxonomy]] at the data level. Architectural concerns: authoritative source per code list, versioning and validity periods of codes, mappings between code lists, and distribution; see [[Select Reference Data Management Style]].

Codes change over time: a code can be retired while historical data still uses it ([[Retired Code]]). Code lists therefore need their own [[Temporal Data Management|temporal management]].

## Distinctions

- vs [[Master Data]]: reference data sorts things into kinds, such as the country or the status of a customer. Master data describes the things themselves, such as the customer. Lists of reference data are usually smaller, change less often, and often come from outside.
- vs [[Metadata]]: reference data values appear *in* business data.

## Examples

- Country codes, currency codes, claim status codes, product categories.
