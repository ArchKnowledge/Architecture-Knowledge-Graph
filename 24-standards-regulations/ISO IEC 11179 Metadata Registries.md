---
id: DA-STD-0004
type: standard
title: ISO IEC 11179 Metadata Registries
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
  - "IEC Webstore, ISO/IEC 11179-1:2023, Framework, https://webstore.iec.ch/en/publication/81976"
  - "IEC Webstore, ISO/IEC 11179-3:2023, Metamodel for registry common facilities, https://webstore.iec.ch/en/publication/81977"
  - "IEC Webstore, ISO/IEC 11179-6:2023, Registration, https://webstore.iec.ch/en/publication/81978"
  - "IEC Webstore, ISO/IEC 11179-31:2023, Metamodel for data specification registration, https://webstore.iec.ch/en/publication/81980"
evidence:
  - {type: source-check, ref: "IEC Webstore, parts 1, 3, 6 and 31", date: 2026-12-26, note: "Grade A for title, edition and scope. Supports: the 2023 editions, what each part is about, and that data elements and value domains are now in part 31. Only the catalogue pages were read, not the standard. Checked by an AI assistant."}
  - {type: source-check, ref: "IEC Webstore, parts 30, 33 and 35", date: 2026-12-26, note: "Grade A for title, edition and scope. Supports: further parts from January 2023 on basic attributes, data sets and models. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/262", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: ISO/IEC 11179 — a multi-part international standard for metadata registries, describing how to register, define, name and identify data elements and related concepts.
aliases:
- ISO/IEC 11179
- MDR
issuing_organization: ISO/IEC JTC 1
standard_version: 'multi-part series; parts 1, 3 and 6: edition 4'
standard_date: '2023'
applies-to:
- '[[Business Concept]]'
---

# ISO IEC 11179 Metadata Registries

## Scope

Metadata registries. In this series, metadata means descriptions of data; it is not about metadata in general. The parts whose catalogue page was read:

| Part | Edition | About |
|---|---|---|
| 1 | 4, January 2023 | how the parts fit together |
| 3 | 4, January 2023 | what every registry records: identification, names and definitions, registration, classification, mapping |
| 6 | 4, January 2023 | what to record, and which steps to follow, to register an item |
| 30 | 1, January 2023 | basic attributes for places without a full registry |
| 31 | 1, January 2023 | data elements, data element concepts, conceptual domains and value domains |
| 33 | 1, January 2023 | data sets |
| 35 | 1, January 2023 | models |

## Requirements

To be taken from the standard text, which has not been read. The series also has parts on writing definitions and on naming; those were not checked.

## Applicability

Metadata repository design ([[Metadata Management Reference Architecture]]), definition quality, naming standards.

## Related Architecture Concepts

[[Metadata]], [[Business Concept]], [[Reference Data]].

## Related Controls

[[Naming Standard Control]], [[Mandatory Metadata Control]].

## Verification Notes

Checked on 26 December 2026 in the webstore of the IEC, which publishes this series together with ISO. ISO's own catalogue does not allow automatic access. A person still has to check there whether these editions are current.
