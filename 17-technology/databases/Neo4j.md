---
id: DA-TEC-0008
type: technology
title: Neo4j
domain: Technologies
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-12-24
updated: 2026-12-31
sources:
  - "Neo4j, What is a graph database, https://neo4j.com/docs/getting-started/graph-database/"
  - "Neo4j documentation, GraphRAG for Python, https://neo4j.com/docs/neo4j-graphrag-python/current/"
  - "Neo4j, Operations Manual, Introduction, https://neo4j.com/docs/operations-manual/current/introduction/"
  - "Neo4j, Licensing FAQ, https://neo4j.com/open-core-and-neo4j/"
evidence:
  - {type: source-check, ref: "Neo4j, What is a graph database", date: 2026-12-24, note: "Grade A for the product itself. Supports: nodes and relationships with properties, every relationship has a direction and one type, and no joins are needed to follow them. Checked by an AI assistant."}
  - {type: source-check, ref: "Neo4j, GraphRAG for Python", date: 2026-12-24, note: "Grade A for the product itself. Supports: a package of the supplier for giving a language model information from a graph. Checked by an AI assistant."}
  - {type: source-check, ref: "Neo4j Operations Manual, Introduction, editions, and Licensing FAQ", date: 2026-12-31, note: "Grade A for the product itself. Supports: what the two editions contain, and the commercial licence of the Enterprise Edition. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/258", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Graph database that stores things and the connections between them, and searches along those connections.
vendor: Neo4j
technology_version: not pinned
lifecycle_status: mature
implements:
- '[[Retrieval over a Knowledge Graph]]'
- '[[Graph Database]]'
- '[[Property Graph Model]]'
---

# Neo4j

## Purpose

Answer questions about long chains of connections.

## Capabilities

- Has a package that looks up information in the graph for a language model.
- Things and connections both have properties.
- Its query language Cypher describes a path as a pattern.

## Limitations

- The free Community Edition runs on one server. Backups while it runs, several servers and rights per role need the Enterprise Edition, which has a commercial licence.
- The comparison with relational databases on the page comes from the supplier; test it with your own questions.
- Totals over the whole set are not what it is made for.*

## Architecture Role

Copy of data from other systems, for questions about connections.

## Applicable Patterns

[[Retrieval over a Knowledge Graph]], [[Graph Database]], [[Property Graph Model]]

## Alternatives

Repeated joins in a [[Relational Database]]; a database for [[RDF 1.1]].

## Integration

Load it from the systems where the data is maintained.

## Verification Notes

An example of the pattern, not a recommendation. The limitations marked with * come from general knowledge and were not checked. Versions and support dates were not looked up.
