---
id: DA-ARL-0003
type: architecture-rule
title: Data Set Names One Owner
domain: Decision Intelligence
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.1
created: 2026-12-24
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/266", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Every set of data in a described architecture names exactly one accountable owner.
rule:
  scope: architecture
  for_type: data
  assert: {field: owner, min: 1, max: 1}
  severity: error
realizes:
- '[[Data Has an Accountable Owner]]'
---

# Data Set Names One Owner

## Rule

Every set of data has exactly one value in `owner`. When one person or role owns everything, write `owner` once at the top of the file. It counts for all data that names no owner of its own, and the answer says for which.

## Rationale

[[Data Has an Accountable Owner]]: without one owner, nobody decides what the data means and who may use it.

## Enforcement

`dakb.py conformance FILE` checks a described architecture on your own computer. The rule does not apply to this knowledge graph itself.

## Exceptions

No good reason is known for having no owner. Write an exception in the file, with the reason, who decided it and an end date. After that date, it counts as a violation again.
