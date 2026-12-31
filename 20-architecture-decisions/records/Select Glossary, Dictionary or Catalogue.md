---
id: DA-ADR-0045
type: decision
title: Select Glossary, Dictionary or Catalogue
domain: Metadata Management
layer:
- semantic
- logical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-30
updated: 2026-12-31
sources:
  - "IBM, What is a data catalog?, https://www.ibm.com/think/topics/data-catalog"
  - "OpenMetadata documentation, version 2.1, Glossary, https://docs.open-metadata.org/latest/how-to-guides/data-governance/glossary"
evidence:
  - {type: source-check, ref: "IBM, What is a data catalog?, data catalog vs. data dictionary", date: 2026-12-30, note: "Grade C, a supplier. Supports the difference between a catalogue and a dictionary. The glossary is not in this comparison. Checked by an AI assistant."}
  - {type: source-check, ref: "OpenMetadata, Glossary", date: 2026-12-30, note: "Grade C, the documentation of a product. Supports: terms of a glossary are attached to data in a catalogue, so the two work together. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/239", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Reusable decision record for choosing what you need first - a business glossary, a data dictionary or a data catalogue.
aliases:
- Business Glossary or Data Dictionary or Data Catalogue
- Difference Between Data Catalogue, Data Dictionary and Business Glossary
- Data Catalog vs Data Dictionary vs Business Glossary
decision_status: proposed
decided-by:
- '[[Data Architect]]'
supported-by:
- '[[Glossary, Dictionary or Catalogue Decision Tree]]'
decides:
- '[[Metadata]]'
---

# Select Glossary, Dictionary or Catalogue

## Context

People do not understand each other, their data, or where to find it. Somebody proposes a glossary, a dictionary or a catalogue, and the three words are used for the same thing. Decision archetype.

## Problem

Which of the three do you need first, and why?

## Options

1. [[Business Glossary]]: what does this **word** mean?
2. [[Data Dictionary]]: what is in this **field**?
3. [[Data Catalogue]]: which **data** exists, and where is it? For a few dozen data sets, a [[Shared List of Data Sets]] is enough.

| | Business glossary | Data dictionary | Data catalogue |
|---|---|---|---|
| Answers | What does this word mean? | What is in this field? | Which data exists, where is it, and whom do I ask? |
| Is about | the whole business, without looking at systems | one data set | all data sets together |
| One entry is | a word with one meaning | a field | a data set |
| Made for | everybody | people who work with that data | people who search for data |
| Who writes it | the business | the team that makes the data | a tool collects the facts, and owners add the meaning |
| Changes when | the business agrees on another meaning | the data gets another structure | data sets come, change or go |
| Example | "Active customer" is somebody who bought something in the last twelve months | `cust_act` is 1 for an active customer and 0 for others | The customer data is in the sales system, belongs to the Head of Sales, and can be requested there |

What belongs in an entry is on the page of each option, under "What Belongs in It".

## Evaluation Criteria

Explains the words; explains the fields; helps to find data; stays current; little to set up.

## Trade-offs

A glossary costs little technique, but people have to agree. A dictionary can partly be filled automatically, but covers one data set. A catalogue covers everything, but takes most work, and does not explain a word or a code by itself.

## Decision

Pending — per organisation. The [[Data Architect]] decides, together with the people who have the questions.

## Consequences

- You start with one. Add another when people ask questions that the first one does not answer.
- When you have more than one, link them and explain nothing twice: the catalogue points to the dictionary of a data set, and the dictionary points to the words in the glossary.
- A catalogue product often has a place for all three. Buying it does not fill them.

## Assumptions

- When several questions come up equally often, unclear words go first, because the other two use those words. This order is our own advice.

## Constraints

- Somebody has to have the time and the right to decide what a word or a field means.

## Related Architecture

- [[Select Metadata Catalogue Approach]]: which form a catalogue gets.
- [[Select Semantic Modeling Formalism]]: when a glossary is not enough.
- [[Select Where Metrics Are Defined]]: when the question is how a figure is calculated.
- [[Metadata Management Reference Architecture]]

## Open Questions

- Suppliers use the three names in different ways, and sometimes call everything a catalogue. Ask what is in an entry, and not what the product is called.
