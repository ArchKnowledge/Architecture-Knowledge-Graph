---
id: DA-PAT-0136
type: pattern
title: Data Dictionary
domain: Metadata Management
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
version: 0.2.1
created: 2026-12-30
updated: 2026-12-31
sources:
  - "Network of the National Library of Medicine, Data Dictionary, https://www.nnlm.gov/guides/data-glossary/data-dictionary"
  - "OSF Support, How to Make a Data Dictionary, https://help.osf.io/article/217-how-to-make-a-data-dictionary"
  - "IBM, What is a data catalog?, https://www.ibm.com/think/topics/data-catalog"
evidence:
  - {type: source-check, ref: "NNLM, Data Dictionary", date: 2026-12-30, note: "Grade B, a network of libraries. Supports: it describes the structure, content and meaning of each variable, with the allowed values and what they mean. Checked by an AI assistant."}
  - {type: source-check, ref: "OSF, How to Make a Data Dictionary", date: 2026-12-30, note: "Grade C, a support page for researchers. Supports: name as in the data, readable name, unit, allowed values, definition, synonyms and description. Checked by an AI assistant."}
  - {type: source-check, ref: "IBM, What is a data catalog?, data catalog vs. data dictionary", date: 2026-12-30, note: "Grade C, a supplier. Supports the difference: a catalogue gives an overview of all data, and a dictionary defines the structure and content of one data set. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/239", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/273", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: A description of every field or column in one data set, with its meaning, unit, codes and allowed values.
realizes:
- '[[Metadata]]'
aliases:
- Codebook
- Field Descriptions
- Column Descriptions
no_example_product: A shared page or a spreadsheet is enough to start. Many catalogue products have a part for it.
---

# Data Dictionary

## Problem

A column is called `stat_cd` and contains 1, 2 and 9. Nobody knows what the codes stand for.

## Context

People already have the right data set, and want to use it.

## Forces

- Complete for every field vs. time that the makers do not have.

## Solution

Describe each field of the data set. Take the names and types from the database automatically, and let the people who make the data write the rest. Explain what the name does not tell you: the unit, the codes, and what an empty field means. Keep it beside the data and change it in the same step; see [[Descriptions Beside the Data]]. Start with the data set that causes most questions.

## What Belongs in It

For the whole data set: its name, what one row stands for, who maintains it, and the version or date. Then one entry for each field.

| Write down | Example |
|---|---|
| The name, exactly as in the data | `stat_cd` |
| A readable name | Status of the order |
| What it means, with a link to the glossary if there is one | The last step that the order reached |
| Type and format | Whole number, one digit |
| Unit | Does not apply |
| Allowed values, and what each one means | 1 = received, 2 = sent, 9 = cancelled |
| Whether it may be empty, and what empty means | Never empty |
| Whether it identifies the row, or refers to other data | No |
| Where it comes from, or how it is calculated | Order system |
| Whether it says something about a person | No |
| Known problems | Often empty before 2020 |

Use invented examples, and never real data about people.

**Does not belong in it:** discussions about what a word means for the whole business, and data sets of others. Those belong in a [[Business Glossary]] or a [[Data Catalogue]].

## Architecture

```text
database → names and types ─┐
makers → meaning, codes, unit ─┴→ data dictionary of one data set → people who use the data
```

## Advantages

- Fewer mistakes with codes, units and empty fields.
- Can be checked automatically: a new field without a description is noticed.

## Disadvantages

- Useful only when people already know which data set they need.
- Each data set needs its own.

## Risks

- Descriptions that repeat the name: "status code: the code of the status".
- It is made once, and the data changes after that.

## When to Use

- People have the data, but do not understand the fields or the codes.

## When Not to Use

- People argue about the word itself → [[Business Glossary]].
- People do not know which data exists → [[Data Catalogue]].

## Alternatives

A [[Data Contract]], when other teams depend on the data and need to know what they can count on, and how changes are announced.

## Examples

- A team that sells bicycles explains that `amount` is in euro cents and without VAT. Until then, two reports were wrong by a factor of a hundred.

## Related Decisions

- [[Select Glossary, Dictionary or Catalogue]]
