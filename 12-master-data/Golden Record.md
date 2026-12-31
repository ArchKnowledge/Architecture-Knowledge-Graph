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
  - {type: source-check, ref: "IBM, What is master data management", date: 2026-12-23, note: "Grade B. Supports: one record that integrates data from various sources. Calls it a single source of truth, where this object says best-known version, and does not mention survivorship rules. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/256", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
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

Creating a golden record requires: identity resolution (see [[Record Matching]]), linking source records (cross-reference), survivorship rules per attribute (which source wins, recency, completeness), and lineage back to contributing records. It is *best-known*, not *true*: its quality depends on sources and rules.

You do not need one when one system already holds the best data, and the others follow it; see [[One Existing System Leads]].

## Distinctions

- A golden record is not necessarily physically stored: in a registry-style hub it can be virtual.

## Examples

- One customer record combining the address from the CRM (most recent) and the birth date from the policy system (most trusted).
