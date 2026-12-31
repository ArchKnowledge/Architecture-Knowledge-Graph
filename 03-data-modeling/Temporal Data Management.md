---
id: DA-CON-0010
type: concept
title: Temporal Data Management
domain: Data Modeling
layer:
- information
- logical
- physical
status: proposed
quality: draft
confidence: high
epistemic_status: common-practice
maturity: 3
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-09-29
updated: 2026-12-31
sources:
  - "Kulkarni & Michels, Temporal features in SQL:2011, SIGMOD Record 41(3), 2012, pp. 34-43, https://doi.org/10.1145/2380776.2380786"
evidence:
  - {type: source-check, ref: "Kulkarni & Michels 2012, section 2", date: 2026-12-23, note: "Grade B. Supports the definitions of valid time and transaction time, and their other names in SQL:2011 (application time, system time). Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/252", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
definition: The capture, storage and querying of how data and knowledge about data change over time, including valid time (when a fact is true in reality) and transaction time (when the fact was recorded).
aliases:
- Data History
- Historization
constrained-by:
- '[[Historical Requirements Are Explicit]]'
- '[[SQL Standard Temporal Support]]'
part-of:
- '[[Data Lifecycle]]'
---

# Temporal Data Management

## Definition

Temporal Data Management is the capture, storage and querying of how data — and knowledge about data — changes over time.

## Explanation

Two time dimensions are commonly distinguished:

- **Valid time** (application time, business time): when a fact is true in the modeled reality.
- **Transaction time** (system time): when the fact was recorded in, and removed from, the database.

A model supporting both is *bitemporal*. The concept is technology-neutral; it is realized by patterns such as [[Bitemporal Data Model]], [[System-Versioned History Table]], [[Slowly Changing Dimension Type 2]] and [[Event Sourcing]], or simply a [[Dated Copy]] at a few fixed moments, and implemented by technologies such as [[SQL Server Temporal Tables]].

The requirement must be stated before the mechanism is chosen ([[Historical Requirements Are Explicit]]). The choice is supported by [[Database History Pattern Decision Tree]].

## Distinctions

- History versus **audit**: an audit trail records who changed what and when for accountability; history supports reconstruction and temporal querying. They overlap but are not identical.
- History versus **backup**: backups restore a whole state; they are not a queryable history.

## Examples

- "What was the customer's address on 1 March, as we knew it on 15 March?" requires both valid and transaction time.
