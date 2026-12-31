---
id: DA-ARL-0004
type: architecture-rule
title: Data Set Names One Source
domain: Decision Intelligence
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
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/266", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Every set of data in a described architecture names exactly one authoritative source system, unless each source holds its own part.
rule:
  scope: architecture
  for_type: data
  assert: {field: source, min: 1, max: 1, max_unless: separate_sources}
  severity: error
realizes:
- '[[Each Data Element Has an Authoritative Source]]'
---

# Data Set Names One Source

## Rule

Every set of data has exactly one system in `source`: the system whose version counts when copies differ.

Some data comes from several systems that each hold their own part, such as vacancies from two portals. Then write `separate_sources: true`. Do this only if the same record is never in two of them.

## Rationale

[[Each Data Element Has an Authoritative Source]]: with two sources, two different answers can both be right.

## Enforcement

`dakb.py conformance FILE` checks a described architecture on your own computer. The rule does not apply to this knowledge graph itself.

## Exceptions

During a move from an old to a new system, there can be two for a short time. Write an exception in the file, with the reason, who decided it and an end date. After that date, it counts as a violation again.
