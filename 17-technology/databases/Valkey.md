---
id: DA-TEC-0006
type: technology
title: Valkey
domain: Technologies
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-24
updated: 2026-12-31
sources:
  - "Valkey, Introduction, https://valkey.io/topics/introduction/"
  - "Valkey, Releases and versioning schema, https://valkey.io/topics/releases/"
evidence:
  - {type: source-check, ref: "Valkey, Introduction", date: 2026-12-24, note: "Grade A for the product itself. Supports: data in memory, saving to disk is optional, keys that expire, copies and spreading over servers. Checked by an AI assistant."}
  - {type: source-check, ref: "Valkey, Releases", date: 2026-12-24, note: "Grade A. Supports: a new major version about once a year. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/258", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Open-source store that keeps data in memory and finds each value by its key.
vendor: Valkey community (open source, BSD licence)
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Key-Value Store]]'
---

# Valkey

## Purpose

Return a value very fast when the key is known.

## Capabilities

- Values can also be lists, sets and counters.
- Keys can expire by themselves.
- Saving to disk: now and then, after each change, or not at all.

## Limitations

- The data set has to fit in memory.
- Copies to other servers run a little behind, so the last changes can be lost when a server fails.

## Architecture Role

Copy for speed, session store or counter beside a main database.

## Applicable Patterns

[[Key-Value Store]]

## Alternatives

Other stores in memory; a key-value service of a cloud supplier.

## Integration

Libraries for most languages.

## Verification Notes

An example of the pattern, not a recommendation. The effect of copies running behind follows from the documentation, which calls them asynchronous.
