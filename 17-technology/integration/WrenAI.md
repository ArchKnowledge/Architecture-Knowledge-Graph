---
id: DA-TEC-0038
type: technology
title: WrenAI
domain: Technologies
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-26
updated: 2026-12-31
sources:
  - "WrenAI, README, https://github.com/Canner/WrenAI"
evidence:
  - {type: source-check, ref: "WrenAI, README", date: 2026-12-26, note: "Grade A for the product itself. Supports: an AI assistant turns a business question into SQL with the help of defined metrics and descriptions, the SQL is checked before it runs, and the number of rows is limited. The definitions are files that people can review. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/260", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Open-source software that lets a language model turn a question into SQL, with defined metrics as a guide.
vendor: Canner (open source)
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Questions Turned into Queries]]'
---

# WrenAI

## Purpose

Let people ask a question in their own words, and answer it from the database.

## Capabilities

- Gives the model the meaning of tables, metrics and joins.
- Checks a query before it runs, and limits the number of rows.
- Keeps the definitions as files that people can review.

## Limitations

- The answers depend on the descriptions that you write.
- A query can run without an error and still answer another question. Show the query with the answer.
- Give it an account that can only read.

## Architecture Role

Layer between an AI assistant and the databases.

## Applicable Patterns

[[Questions Turned into Queries]]

## Alternatives

[[Cube]], when people choose from defined metrics instead of asking freely.

## Integration

Connects to databases, and to AI assistants through a command line or MCP.

## Verification Notes

An example of the pattern, not a recommendation. Versions and support dates were not looked up.
