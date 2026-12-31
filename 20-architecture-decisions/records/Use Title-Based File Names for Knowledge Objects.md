---
id: DA-ADR-0002
type: decision
title: Use Title-Based File Names for Knowledge Objects
domain: Foundations
layer:
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.1
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/266", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Name each knowledge object file after its title (unique across the repository) and keep the immutable ID in front matter, so Obsidian wikilinks and graph labels are human-readable.
decision_status: proposed
depends-on:
- '[[Use Markdown and Git as the Initial Knowledge Store]]'
---

# Use Title-Based File Names for Knowledge Objects

## Context

Obsidian resolves `[[wikilinks]]` by file name and labels graph nodes by file name. The first design used links such as `[[Information Architecture]]`.

## Problem

Should files be named by ID (`DA-CON-0001.md`) or by title (`Data Architecture.md`)?

## Options

1. Title-based file names, ID in front matter.
2. ID-based file names, title in front matter, links as `[[DA-CON-0001|Data Architecture]]`.

## Evaluation Criteria

Graph readability, link readability in plain text, rename stability, uniqueness.

## Trade-offs

- Title-based: readable links and graph; renames require link updates (Obsidian does this automatically; outside Obsidian a script must).
- ID-based: rename-stable; unreadable graph labels and raw links.

## Decision

Proposed: option 1. The validator enforces `title == file name`, unique titles and unique IDs. IDs are immutable; titles may change via governed rename.

## Consequences

- Titles may not contain `/ \ : # ^ [ ] |`; e.g. "ISO IEC 11179" instead of "ISO/IEC 11179" (the official form is kept as an alias).

## Assumptions

- Exports use IDs as stable keys, so external stores are unaffected by renames.

## Constraints

- File-system-safe characters only.

## Related Architecture

- [[Use Markdown and Git as the Initial Knowledge Store]]
