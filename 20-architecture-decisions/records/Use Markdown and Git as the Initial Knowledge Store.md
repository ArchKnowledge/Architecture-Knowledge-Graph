---
id: DA-ADR-0001
type: decision
title: Use Markdown and Git as the Initial Knowledge Store
domain: Foundations
layer:
- technical
status: proposed
quality: draft
confidence: high
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/266", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Implement the knowledge graph initially as Markdown files with YAML front matter in a Git repository, navigable in Obsidian, validated by a script.
decision_status: proposed
governed-by:
- '[[Knowledge Repository Governance]]'
supports:
- '[[Governance Is Embedded in Delivery]]'
---

# Use Markdown and Git as the Initial Knowledge Store

## Context

The knowledge base must be personally usable now, governed, and transformable later into another knowledge-store technology.

## Problem

Which storage and change-management mechanism to use for version 0.1?

## Options

1. Markdown + YAML front matter + Git (+ Obsidian as viewer).
2. A graph database (property graph or RDF triple store) from the start.
3. A wiki or document-management system.

## Evaluation Criteria

Human readability, machine readability, change governance, tooling cost, portability, graph navigation.

## Trade-offs

| Option | Gains | Losses |
|---|---|---|
| Markdown + Git | readable, diffable, PR-based governance, free, portable | no query language, validation must be built |
| Graph database | queries, constraints | lower readability, no PR review, lock-in early |
| Wiki | easy editing | weak structure and validation |

## Decision

Proposed: option 1. Typed relationships live in front matter so the files can be exported to a graph (`dakb.py export` produces JSON, CSV and RDF Turtle).

## Consequences

- Validation is implemented as a script and CI workflow.
- The tooling answers questions about decisions (`dakb.py advise`), searches by words, and serves AI assistants through an MCP server.
- For free queries over all relationships, the export to a graph database is still needed.

## Assumptions

- Repository stays below a few thousand objects for the Markdown phase.

## Constraints

- Must open in Obsidian.

## Related Architecture

- [[Store Typed Relationships as Front-Matter Keys]]
- [[Use Title-Based File Names for Knowledge Objects]]
