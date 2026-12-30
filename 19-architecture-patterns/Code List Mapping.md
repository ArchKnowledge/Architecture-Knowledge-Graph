---
id: DA-PAT-0084
type: pattern
title: Code List Mapping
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
version: 0.2.0
created: 2026-12-24
updated: 2026-12-30
sources:
  - "W3C, SKOS Simple Knowledge Organization System Reference, https://www.w3.org/TR/skos-reference/"
  - "HL7, FHIR R4, ConceptMap, https://hl7.org/fhir/R4/conceptmap.html"
  - "European Commission, Guidelines for the Use of Code Lists v1.00, 2018, https://interoperable-europe.ec.europa.eu/sites/default/files/document/2018-05/Guidelines%20for%20the%20Use%20of%20Code%20Lists%20v1.00.pdf"
  - "Matentzoglu et al., A Simple Standard for Sharing Ontological Mappings (SSSOM), 2021, https://arxiv.org/abs/2112.07051"
evidence:
  - {type: source-check, ref: "SKOS Reference, section 10", date: 2026-12-24, note: "Grade A for SKOS. Supports: five kinds of links between lists: exact, close, broader, narrower and related; a chain of close matches is not a match. Checked by an AI assistant."}
  - {type: source-check, ref: "FHIR R4, ConceptMap", date: 2026-12-24, note: "Grade A for FHIR, grade C in general. Supports: a translation goes one way, is made for one use, and says how well the codes match, or that there is no match. Checked by an AI assistant."}
  - {type: source-check, ref: "Guidelines for the Use of Code Lists", date: 2026-12-24, note: "Grade B. Supports: translations between lists are needed when data is combined, and should be published for people and machines. Section 3.6. Checked by an AI assistant."}
  - {type: source-check, ref: "SSSOM, abstract", date: 2026-12-30, note: "Grade C, read as a preprint, abstract only. Supports: matches between lists are hard to reuse when nobody knows how they were made; the format is a table that records this. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/219", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Keep a table that says which code in one list stands for which code in the other, and how well they match.
realizes:
- '[[Reference Data]]'
supported-by:
- '[[SKOS]]'
aliases:
- Code Translation
- Crosswalk
- Code Conversion Table
no_example_product: It is an agreement between systems or teams, and works with any product.
---

# Code List Mapping

## Problem

Two systems use different codes for the same thing, and at least one of them cannot change.

## Context

Bought software, old systems, reports to an authority, and data from partners.

## Forces

- Leaving systems as they are vs. losing detail in the translation.

## Solution

Make one table per direction, with the code on both sides, how well they match, and from when until when it counts. Say it openly when there is no match, or when several codes become one. Let somebody who knows the subject make the choices, not the programmer. Keep the table with the lists, in one place, instead of in the code of each interface. Record how each match was made; there is an open format for that. Set a code that is not in the table aside, and do not guess. Count how many are set aside, so that you notice when the table falls behind. Keep the original code next to the translated one.

## Architecture

```text
System A: "01" ─→ table (01 = NL, exact, since 2020) ─→ system B: "NL"
System A: "99" ─→ not in the table ─→ set aside, ask the steward
```

## Advantages

- Systems that cannot change can still work together.
- The choices are visible, and can be discussed.

## Disadvantages

- Each new code asks for work in the table too.
- Detail is lost when several codes become one.

## Risks

- A table is used the other way round, where it is not correct.
- A table that was made for reports is used for payments.
- With five lists and no common list in the middle, you need twenty tables.

## When to Use

- A system or partner cannot take over the shared codes.

## When Not to Use

- Every system can change to the shared list. That solves the problem for good.

## Alternatives

Change the codes in the system itself, during its next large change.

## Examples

- Claim codes of an insurer are translated to those of the regulator.

## Related Decisions

- [[Select Reference Data Management Style]]
