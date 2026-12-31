---
id: DA-STD-0006
type: standard
title: ISO IEC 25012 Data Quality Model
domain: Standards & Regulations
status: proposed
quality: draft
confidence: high
epistemic_status: external-standard
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-31
sources:
  - "IEC Webstore, ISO/IEC 25012:2008, Software engineering - SQuaRE - Data quality model, https://webstore.iec.ch/en/publication/11246"
  - "VDE Verlag, free preview of ISO/IEC 25012:2008, https://assets.vde-verlag.de/iec-normen/preview-pdf/info_isoiec25012%7Bed1.0%7Den.pdf"
evidence:
  - {type: source-check, ref: "IEC Webstore, ISO/IEC 25012:2008", date: 2026-12-26, note: "Grade A for title, edition and scope. Supports: edition 1 of December 2008, data kept in a structured format in a computer system, and fifteen characteristics seen from two points of view. The list of characteristics was not read. Checked by an AI assistant."}
  - {type: source-check, ref: "ISO/IEC 25012:2008 preview, sections 1 and 2", date: 2026-12-26, note: "Grade A. Supports: what is outside the scope, and what an organisation has to do to claim that it follows the standard. The preview stops after section 4. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/262", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: ISO/IEC 25012 — defines a general data quality model for data retained in a structured format within a computer system, with inherent and system-dependent characteristics.
aliases:
- ISO/IEC 25012
issuing_organization: ISO/IEC JTC 1
standard_version: '2008'
standard_date: '2008'
---

# ISO IEC 25012 Data Quality Model

## Scope

A data quality model, part of the SQuaRE family, for data that is kept in a structured format in a computer system. It has fifteen characteristics, seen from two points of view: inherent to the data, and dependent on the system. Data from sensors that is not kept, the design of schemas, and the definition of metadata are outside its scope.

## Requirements

An organisation that claims to follow it has to address each characteristic, give a reason for leaving one out, or map its own list to it. The list itself must be taken from the standard.

## Applicability

Defining [[Data Quality Dimension|quality dimensions]] and requirements in a standards-aligned way.

## Related Architecture Concepts

[[Data Quality]], [[Data Quality Dimension]].

## Related Controls

None yet.

## Verification Notes

Edition and scope were checked on 26 December 2026. The list of characteristics was not. A person still has to check in ISO's catalogue whether this edition is current.
