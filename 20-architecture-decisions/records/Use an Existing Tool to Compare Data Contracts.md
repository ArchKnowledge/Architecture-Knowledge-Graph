---
id: DA-ADR-0044
type: decision
title: Use an Existing Tool to Compare Data Contracts
domain: Decision Intelligence
layer:
- technical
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
  - "Data Contract CLI, README and release notes, https://github.com/datacontract/datacontract-cli"
  - "Bitol, Open Data Contract Standard v3.2.0, Schema, https://bitol-io.github.io/open-data-contract-standard/latest/schema/"
  - "dbt Labs, Model contracts, https://docs.getdbt.com/docs/mesh/govern/model-contracts"
  - "Buf, Breaking change rules, https://buf.build/docs/breaking/rules/"
evidence:
  - {type: source-check, ref: "Data Contract CLI, README and release notes", date: 2026-12-30, note: "Grade A for the product itself. Supports: a command that fails when a change breaks a guarantee that users rely on, with a result that other tools can read. Checked by an AI assistant."}
  - {type: source-check, ref: "Open Data Contract Standard v3.2.0, Schema", date: 2026-12-30, note: "Grade A for the standard. Supports: a contract holds names, types, required fields, allowed values and descriptions of the data. Checked by an AI assistant."}
  - {type: source-check, ref: "dbt Labs, Model contracts", date: 2026-12-30, note: "Grade A for the product. Supports: dbt reports removed columns and changed types as breaking, for its own models. Checked by an AI assistant."}
  - {type: source-check, ref: "Buf, Breaking change rules", date: 2026-12-30, note: "Grade A for the product. Supports: rules in four groups, from strict to lenient, for Protocol Buffers. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/266", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Let the open-source Data Contract CLI find what a change breaks, and build only what it does not say.
decision_status: proposed
depends-on:
- '[[Describe an Architecture in a Small YAML File]]'
---

# Use an Existing Tool to Compare Data Contracts

## Context

A change to shared data can break the systems that use it; see [[Unannounced Breaking Change]]. We want a check that people can try before they make the change.

## Problem

Do we build the comparison of two versions ourselves, or use a tool that exists?

## Options

1. Build our own comparison, with a small format of our own.
2. Use the [[Data Contract CLI]], which reads the Open Data Contract Standard.
3. Use a tool that belongs to one technique, such as dbt for tables or Buf for messages.

## Evaluation Criteria

Finds what breaks; works for tables, files and messages; little to maintain; keeps confidential information inside.

## Trade-offs

| | 1. Own comparison | 2. Data Contract CLI | 3. dbt or Buf |
|---|---|---|---|
| Finds what breaks | what we build | all ten changes to the structure that we planted and that break a reader | not tried |
| Works for | every technique | every technique | one technique |
| To maintain | all rules for changes | the place where we read its result | the place where we read its result |
| To install | nothing extra | a Python tool of 111 MB with its libraries | dbt or Buf |

Option 2 lets a changed meaning pass, does not know which systems get the data, and does not say how to go on.

## Decision

Proposed: option 2 for the comparison. `dakb.py impact` reads its result and adds the three things that are missing:

- Everything that may be about the meaning, or about what is allowed with the data, goes to a person.
- The systems that get the data, also through other systems, from the same file as `dakb.py conformance`.
- The way to [[Select Schema Change Policy]].

The tool is not needed to use the rest of this repository.

## Consequences

- People who already have a contract in the standard can use it straight away. Others have to write one first.
- When the tool changes its result, our command has to change. A result that it cannot read is refused, and never taken for "nothing breaks".

## Assumptions

- The people who own shared data are willing to write a contract for it.

## Constraints

- No contract of a real organisation is ever added to this repository.
- The described architecture does not say which system uses which field. Somebody has to ask.

## Related Architecture

- [[Shared Data Change Example]]
- [[Architecture Checks in the Delivery Pipeline]]
- [[Select Build or Buy]]

## Open Questions

- Does this work for contracts of real organisations? It has only been tried on fictitious ones.
