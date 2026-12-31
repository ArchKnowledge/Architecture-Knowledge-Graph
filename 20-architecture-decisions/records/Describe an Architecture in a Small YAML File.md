---
id: DA-ADR-0041
type: decision
title: Describe an Architecture in a Small YAML File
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
version: 0.2.0
created: 2026-12-24
updated: 2026-12-31
sources:
- The Open Group, ArchiMate Model Exchange File Format, https://www.opengroup.org/open-group-archimate-model-exchange-file-format
evidence:
  - {type: source-check, ref: "The Open Group, ArchiMate Model Exchange File Format, questions and answers", date: 2026-12-24, note: "Grade A for the format. Supports: the format is meant to carry a model from one tool to another, and to be read by a tool that knows ArchiMate. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/266", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Let people describe the architecture they want to check in a small YAML file with systems, data and flows, which stays on their own computer.
decision_status: proposed
depends-on:
- '[[Keep a Small Format for Architecture Rules]]'
---

# Describe an Architecture in a Small YAML File

## Context

The rules can check the architecture of an organisation. For that, somebody has to describe it in a form that a computer can read.

## Problem

Which form asks the least of people, and says enough to check the rules?

## Options

1. A small YAML file made for this purpose.
2. An ArchiMate exchange file from a modelling tool.
3. Structured diagrams, written as text.
4. An export from a data catalogue.

## Evaluation Criteria

Can be made without a special tool; contains what the rules need; changes can be followed; keeps confidential information inside.

## Trade-offs

| | 1. YAML | 2. ArchiMate | 3. Diagrams | 4. Catalogue |
|---|---|---|---|---|
| To make | by hand | with a modelling tool | by hand | needs a catalogue |
| Owner, source, personal data | yes | only when the organisation added its own fields | not by itself | differs per product |
| Already there | no | in some organisations | in some | in some |

This table is an estimate. No files of real organisations were compared.

## Decision

Proposed: option 1, with three lists: `systems`, `data` and `flows`, and a list of `exceptions`. Files from other tools can be turned into this form later, when somebody has such a file and wants to use it.

- The file stays outside this repository. `dakb.py conformance` reads it on the user's own computer, and stores or sends nothing.
- A word that the checker does not know is refused, so that a typing mistake cannot hide a finding.
- What the file does not say is reported as unknown.
- The MCP server takes the same description from a conversation, with `check_architecture`. There, an owner that the user did not mention is unknown; in a file it is a mistake.
- An exception needs a reason, a person who decided it, and an end date.

## Consequences

- People have to type what a tool may already know.
- The answer is as good as the description. A flow that nobody wrote down is not checked.
- In a conversation, the description goes to the supplier of the AI assistant. For a confidential architecture, use the file.

## Assumptions

- A first check of ten to thirty sets of data can be written down by hand.

## Constraints

- No real architecture is ever added to this repository.

## Related Architecture

- [[Architecture Check Example]]
- [[Keep a Small Format for Architecture Rules]]

## Open Questions

- Which files do organisations have already? This needs people who want to try it with their own architecture.
