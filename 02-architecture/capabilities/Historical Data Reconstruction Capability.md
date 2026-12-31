---
id: DA-CAP-0001
type: capability
title: Historical Data Reconstruction Capability
domain: Architecture
status: proposed
quality: draft
confidence: medium
epistemic_status: expert-interpretation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.1
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/262", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: The ability of an organisation to reconstruct past states of its data - as they were true and as they were known - for operations, audit and regulation.
requires:
- '[[Temporal Data Management]]'
realized-by:
- '[[Bitemporal Data Model]]'
- '[[System-Versioned History Table]]'
---

# Historical Data Reconstruction Capability

## Description

Reconstructing past states on demand, with the time dimensions the business actually requires.

## Outcomes

Reproducible reports and decisions; defensible audits; correct handling of backdated corrections.

## Enablers

[[Historical Requirements Are Explicit]], [[Database History Pattern Decision Tree]], history patterns, and a database that keeps old versions itself, for example [[SQL Server Temporal Tables]].

## Maturity Indicators

| Level | Indicator |
|---|---|
| 1 Fragmented | History reconstructed ad hoc from backups and logs |
| 2 Documented | History requirements described per system |
| 3 Structured | History requirements in information models; patterns chosen with the decision tree |
| 4 Governed | History decisions recorded and approved; retention governed |
| 5 Executable | History requirements validated automatically against physical models |
