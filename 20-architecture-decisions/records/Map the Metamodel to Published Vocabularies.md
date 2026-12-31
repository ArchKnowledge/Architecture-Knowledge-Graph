---
id: DA-ADR-0021
type: decision
title: Map the Metamodel to Published Vocabularies
domain: Semantic Architecture
layer:
- semantic
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-23
updated: 2026-12-31
sources:
  - "DCMI, DCMI Metadata Terms, https://www.dublincore.org/specifications/dublin-core/dcmi-terms/"
  - "W3C, SKOS Simple Knowledge Organization System Reference, Recommendation of 18 August 2009, https://www.w3.org/TR/skos-reference/"
  - "W3C, Data Catalog Vocabulary (DCAT), vocabulary file, https://www.w3.org/ns/dcat.ttl"
  - "W3C, Asset Description Metadata Schema (ADMS), vocabulary file, https://www.w3.org/ns/adms.ttl"
  - "W3C, PROV-O, vocabulary file, https://www.w3.org/ns/prov-o.ttl"
evidence:
  - {type: source-check, ref: "DCMI Metadata Terms, definitions of the terms used", date: 2026-12-23, note: "Grade A. Supports: the definitions of replaces, isPartOf, requires, source, identifier, title, abstract, created and modified fit ours. Checked by an AI assistant."}
  - {type: source-check, ref: "SKOS vocabulary, definitions of the terms used", date: 2026-12-23, note: "Grade A. Supports: broader, related, exactMatch, definition and altLabel. Their use makes an object a SKOS concept. Checked by an AI assistant."}
  - {type: source-check, ref: "DCAT and ADMS vocabularies", date: 2026-12-23, note: "Grade A. Supports: keyword and version in DCAT, and status in ADMS, which expects a SKOS concept. Checked by an AI assistant."}
  - {type: source-check, ref: "PROV-O vocabulary, used and wasGeneratedBy", date: 2026-12-23, note: "Grade A. Supports: used and wasGeneratedBy connect an entity with an activity, so they do not fit relationships between two objects. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/266", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Keep our own relationship and field names, and say in the ontology which published terms they imply.
aliases:
- Vocabulary Mapping
decision_status: proposed
depends-on:
- '[[SKOS]]'
- '[[RDF 1.1]]'
governed-by:
- '[[Knowledge Repository Governance]]'
---

# Map the Metamodel to Published Vocabularies

## Context

The graph has its own names for relationships and fields. Other tools know published vocabularies, such as SKOS and Dublin Core.

## Problem

How can others combine this graph with their own data without learning our names first?

## Options

1. Keep only our own names.
2. Replace our names with published terms where they exist.
3. Keep our names, and map them to published terms where the meaning fits.

## Evaluation Criteria

Usable by others; no loss of meaning; no change to existing objects; little upkeep.

## Trade-offs

- Option 1 costs nothing, but every user has to make the mapping.
- Option 2 loses meaning. For example, "requires" and "depends on" would become one term, and most of our relationships have no published equivalent.
- Option 3 needs one extra file, and a check when a published definition changes.

## Decision

Proposed: option 3. The mappings are in `00-system/ontology/mappings.yaml`. A mapping is only made when the published definition holds for every use of our term.

| Ours | Published term | Fit |
|---|---|---|
| supersedes, part of, requires | `dcterms:replaces`, `isPartOf`, `requires` | Same meaning |
| derived from | `dcterms:source` | Same meaning |
| depends on | `dcterms:requires` | Ours is narrower |
| specializes, related to | `skos:broader`, `skos:related` | Same meaning, for concepts |
| equivalent to | `skos:exactMatch` | Same meaning, not used yet |
| produces, consumes | PROV-O `wasGeneratedBy`, `used` | Not mapped: PROV-O needs an activity on one side |
| owned by | PROV-O `wasAttributedTo` | Not mapped: that is about who made something |
| realizes, governed by, mitigates, recommends, violates and the rest | None found in these five vocabularies | Our own |

## Consequences

- The ontology states the mappings, and `graph.ttl` contains the published terms next to ours.
- An object in a SKOS relationship also counts as a SKOS concept, whatever its type.
- Names, IDs and existing objects stay as they are.
- The generator refuses a mapping for a name that does not exist.

## Assumptions

- Users of the export want simple RDF. Whether the ontology fits the stricter OWL 2 DL rules was not checked.

## Constraints

- The web address of the ontology is not registered yet, so our own terms cannot be looked up online.

## Related Architecture

- [[Ontology]]
- [[SKOS]]

## Open Questions

- Should the approval record be exported with PROV-O? An approval is an activity by a person, so it seems to fit. There is no approval record to try it on yet.
- Which relationships match ArchiMate? Its specification needs a licence, so it was not read.
