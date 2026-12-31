---
id: DA-RAR-0005
type: reference-architecture
title: Critical Data Element Reference Architecture
domain: Data Governance
layer:
- business
- logical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-31
updated: 2026-12-31
sources:
  - "European Central Bank, Guide on effective risk data aggregation and risk reporting, 2024, https://www.bankingsupervision.europa.eu/ecb/pub/pdf/ssm.supervisory_guides240503_riskreporting.en.pdf"
  - "UK Government, The Government Data Quality Framework: guidance, https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance"
  - "Microsoft, Critical data elements in Unified Catalog, https://learn.microsoft.com/en-us/purview/unified-catalog-critical-data-elements"
evidence:
  - {type: source-check, ref: "ECB 2024, sections 3.3 to 3.5", date: 2026-12-31, note: "Grade A for what this supervisor expects of large banks. Supports: owners for critical data elements from beginning to end, uniform definitions, the origin of data down to the field, checks from the first system to the report, tolerances, and control over work by hand. Checked by an AI assistant."}
  - {type: source-check, ref: "UK Government, guidance, identify your critical data", date: 2026-12-31, note: "Grade B. Supports: not all data is critical, critical data is what success and important decisions depend on, ask what happens when its quality is low, and pick out the fields with the most impact. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Critical data elements", date: 2026-12-31, note: "Grade C, a supplier about its own product, which it is ending. Supports: one critical data element stands for columns with different names in several tables, and guarding the quality of all data alike is impractical and costly. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/294", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Reference architecture for detecting, recognising, registering and managing the few data elements that may not be wrong.
aliases:
- CDE Management Architecture
- Architecture for Critical Data
supports:
- '[[Data Quality]]'
- '[[Data Governance]]'
---

# Critical Data Element Reference Architecture

## Purpose

A structure to detect, recognise, register and manage critical data elements, so that the most care goes to the data that can do the most harm.

## Scope

From the question "which data may really not be wrong?" up to the daily checks and the yearly look back. It does not replace the rules for all other data: that gets [[Basic Rules for All Data]].

## Context

An organisation in which important decisions, reports or payments depend on data from several systems. Nobody can say quickly where a figure comes from, or who solves a fault in it.

## Architecture

```text
 1 DETECT            2 RECOGNISE          3 REGISTER           4 MANAGE
 important uses ──▶  test per element ──▶ one register    ──▶  checks at the source
 work back to        used for something   meaning, use,        and before the use
 the fields          important? harm?     owner, places,       faults to the owner
      ▲              noticed in time?     origin, checks       changes announced
      │                   │                    │                    │
      │                   ▼ no                 ▼                    ▼
      │              basic rules          catalogue, contracts   figures per element
      └──────────────── look back every year, and after each large change ◀──┘
```

## Components

| Step | Component | What it does |
|---|---|---|
| Detect | List of important uses | Decisions, reports, payments and duties, with somebody who answers for each |
| Detect | Map of origin; see [[Data Lineage]] | Shows from which fields a figure is made |
| Recognise | Test for each element | [[Select Level of Care for a Data Element]] |
| Register | [[Critical Data Element Register]] | One line for each element, with everything needed to guard it |
| Manage | [[Data Quality Gate]] | Checks at the source and before the use |
| Manage | List of faults | Each fault goes to the owner, with a time in which it must be solved |
| Manage | Notice of changes | Nobody changes a critical field without telling its users; see [[Select Schema Change Policy]] |

## Interfaces

- **With the systems**: the register names each place where the element is stored. Checks read from there.
- **With the catalogue**: if there is one, the register is a mark and some extra fields in it, not a second list.
- **With suppliers of data**: a [[Data Contract]] states the minimum quality, also for data from outside.

## Data Flows

1. An important use gives a list of fields.
2. Fields that pass the test go to the register, with their owner.
3. The checks send their results to the owner, and to the people who use the data.
4. When data does not pass, the user gets a warning, or the use stops. That is agreed beforehand for each element.

## Governance

- The one who answers for the use says **that** an element is critical. The [[Data Owner]] says **what** correct means, and solves faults.
- The [[Data Steward]] keeps the register up to date.
- An element leaves the list in the same way as it came on it: with a reason and a name.
- When two departments disagree, see [[Settling a Disagreement about Shared Data]].

## Security

- The register shows where the most important data is. Give access only to people who need it, and never put real values in it.
- Critical and confidential are two separate marks. An element can have both.

## Operational Considerations

- Look every month at a few figures: how many elements passed their checks, how many faults were open too long, and how many elements have no owner.
- Look again at the whole list once a year, and after a new system, a new law or a serious fault.
- Work by hand and spreadsheets on the way from source to report need a check too. The European Central Bank asks large banks for that explicitly.

## Variants

| Size | How to do it |
|---|---|
| Small | One sheet with five to ten elements. One person looks at it every month |
| Medium | The register in the catalogue or in a shared list, an owner for each element, and automatic checks in the source systems |
| Large | A register for each domain with the same fields, one small shared list for what crosses domains, and the origin recorded automatically |

## Trade-offs

- A short list that is really guarded, or a long list on paper. Choose short; see [[Everything Is Critical]].
- Checking at the source is best for everybody. Checking before the use is quicker to arrange, but only protects that one use.
- Stopping the use when data is wrong prevents harm, but can also stop the work.

## Implementation Considerations

1. Choose **one** important report, decision or payment.
2. Use the questions in [[Finding Critical Data Elements]], and end with at most ten elements.
3. Fill in the register, and give each element an owner with time for it.
4. Make one check for each element. More can follow.
5. After three months: which faults did you find, and did it prevent harm? Only then do the next use.

The numbers, the order and the division by size are our own advice. The sources describe what has to be arranged, mostly for governments and large banks.
