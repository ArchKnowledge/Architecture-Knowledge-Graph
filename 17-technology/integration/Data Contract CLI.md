---
id: DA-TEC-0041
type: technology
title: Data Contract CLI
domain: Technologies
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-30
updated: 2026-12-31
sources:
  - "Data Contract CLI, README and release notes, https://github.com/datacontract/datacontract-cli"
evidence:
  - {type: source-check, ref: "Data Contract CLI, README and release notes", date: 2026-12-30, note: "Grade A for the product itself. Supports: checks contracts in the Open Data Contract Standard, tests real data against them, and has a command that fails when a change breaks a guarantee. Version 1.3.1 was also tried on 29 planted changes in a fictitious contract. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/260", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Open-source command-line tool that checks data contracts, and compares two versions to find changes that break the users.
vendor: Data Contract CLI project (open source, MIT licence)
technology_version: 1.3.1 (tried on 30 December 2026)
lifecycle_status: current
implements:
- '[[Compatible Changes Only]]'
- '[[Data Contract]]'
---

# Data Contract CLI

## Purpose

Check a data contract by computer, before a change reaches the users.

## Capabilities

- Reads and checks contracts in the Open Data Contract Standard.
- Compares two versions: `datacontract breaking old.yaml new.yaml`. It stops with an error when something breaks.
- Tests real data against a contract.

## Limitations

- A changed description passes as harmless. If "amount without tax" becomes "amount with tax", a person has to notice.
- It does not know who uses the data.
- It judges for people who read the data. For people who send you data, other changes break something, such as a field that becomes required.
- Without `--no-inline-references`, it can fetch definitions from the web that the contract refers to.

## Architecture Role

A step in the pipeline of the team that owns the data.

## Applicable Patterns

[[Compatible Changes Only]], [[Data Contract]], [[Architecture Checks in the Delivery Pipeline]]

## Alternatives

A schema registry for messages, model contracts in dbt for tables, or Buf for Protocol Buffers. Each checks changes in its own format.

## Integration

`dakb.py impact` reads its result and adds the systems that get the data; see [[Shared Data Change Example]].

## Verification Notes

An example of the pattern, not a recommendation. Support dates were not looked up.
