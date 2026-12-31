---
id: DA-ARL-0005
type: architecture-rule
title: Every Copy Comes From the Source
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
summary: Every system with a copy of data received it from the authoritative source, directly or through other systems.
rule:
  scope: architecture
  for_type: data
  assert: {traceable_to: source, except: supplied_by}
  severity: error
realizes:
- '[[Each Data Element Has an Authoritative Source]]'
---

# Every Copy Comes From the Source

## Rule

Follow the flows from the source. Every system that has the data is reached.

One case is a question, and not a violation: a system that sends the data *to* the source. It may only supply the source, as an editor supplies a website. Then list it in `supplied_by`. If the data is corrected in that system too, there are two sources.

## Rationale

[[Each Data Element Has an Authoritative Source]]: a copy that does not come from the source is a second truth, which nobody corrects.

## Enforcement

`dakb.py conformance FILE` checks a described architecture on your own computer. The rule does not apply to this knowledge graph itself.

## Exceptions

Data that you buy from another party can come in twice. Write an exception in the file, with the reason, who decided it and an end date. After that date, it counts as a violation again.
