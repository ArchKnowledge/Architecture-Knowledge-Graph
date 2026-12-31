---
id: DA-PAT-0135
type: pattern
title: Business Glossary
domain: Metadata Management
layer:
- semantic
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-12-30
updated: 2026-12-31
sources:
  - "Geonovum, NL-SBB: Standaard voor het beschrijven van begrippen, version 1.0.1, consultation version of 25 November 2026, https://docs.geostandaarden.nl/nl-sbb/nl-sbb/"
  - "OpenMetadata documentation, version 2.1, Glossary, https://docs.open-metadata.org/latest/how-to-guides/data-governance/glossary"
evidence:
  - {type: source-check, ref: "Geonovum, NL-SBB, chapters 1 and 2", date: 2026-12-30, note: "Grade B, a Dutch standard for describing terms, in Dutch. Supports: one preferred term with alternatives, a definition, an explanation in plain language, a source, relations and examples, with somebody responsible for each domain. Checked by an AI assistant."}
  - {type: source-check, ref: "OpenMetadata, Glossary", date: 2026-12-30, note: "Grade C, the documentation of a product. Supports: a glossary holds the words of the business, and its terms can be attached to data. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/239", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: One list with the words of the business, what each word means, and who decides about it.
realizes:
- '[[Business Concept]]'
aliases:
- Glossary of Terms
- List of Business Terms
no_example_product: A shared page or a spreadsheet is enough to start. Many catalogue products have a part for it.
---

# Business Glossary

## Problem

Two reports show a different number of customers. Both are right, because each department means something else by "customer".

## Context

People from several departments use the same words in reports, rules and systems.

## Forces

- One clear meaning vs. departments that really need different meanings.

## Solution

Make one list of the words that cause confusion. Write down for each word what it means, and who decides about that. When two departments mean different things, give each meaning its own name or its own context, and do not force them to agree; see [[Bounded Context]]. Start with ten to twenty words from a report that people argue about. Put the list where everybody can read it, and link to it from reports.

Do not delete a word that is no longer used. Mark it as ended, and name the word that replaces it.

A glossary is one kind of [[Controlled Vocabulary]]. That is any list of agreed terms, also for labels and categories. A glossary is the one for the words of the business, made for people to read.

## What Belongs in It

One entry for each meaning.

| Write down | Example |
|---|---|
| The word that everybody uses | Active customer |
| What it means, in one or two sentences | Somebody who bought something in the last twelve months |
| What it does not include | Somebody who only asked for a quotation |
| Other words for the same thing | Buyer |
| Where this meaning holds | Sales and marketing |
| Related words | Customer, Former customer |
| Where the meaning comes from, such as a law | Decision of the sales team, 2026 |
| Who decides about it | Head of Sales |
| Draft, agreed or ended, and since when | Agreed, 1 March 2026 |

**Does not belong in it:** names of tables and columns, data types, and where the data is. Those belong in a [[Data Dictionary]] or a [[Data Catalogue]].

## Architecture

```text
word → meaning → who decides
  └→ is used in: reports, rules, fields in a data dictionary, data sets in a catalogue
```

## Advantages

- People stop arguing about numbers that measure different things.
- A dictionary and a catalogue can refer to it, so that each word is explained only once.

## Disadvantages

- Agreeing takes time, and people who may decide.
- Does not tell where the data is, or what is in a field.

## Risks

- A list of hundreds of words that nobody asked for.
- IT writes the meanings, and the business does not recognise them.

## When to Use

- The same word means different things to different people, or nobody can say what it means.

## When Not to Use

- The words are clear, but the fields in the data are not → [[Data Dictionary]].
- People cannot find the data → [[Data Catalogue]].

## Alternatives

A taxonomy or an ontology, when the relations between the words matter too; see [[Select Semantic Modeling Formalism]].

## Examples

- Sales counts everybody who bought something this year. Finance counts everybody with an open invoice. The glossary calls them "active customer" and "debtor".

## Related Decisions

- [[Select Glossary, Dictionary or Catalogue]]
