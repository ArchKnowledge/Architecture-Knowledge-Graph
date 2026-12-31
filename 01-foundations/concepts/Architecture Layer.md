---
id: DA-CON-0003
type: concept
title: Architecture Layer
domain: Foundations
layer:
- cross-layer
status: proposed
quality: draft
confidence: medium
epistemic_status: expert-interpretation
maturity: 3
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-09-29
updated: 2026-12-31
sources:
  - "Fong & Goldfine (eds.), Information Management Directions: The Integration Challenge, NIST Special Publication 500-167, 1989, https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication500-167.pdf"
evidence:
  - {type: source-check, ref: "NIST SP 500-167, section 7.2", date: 2026-12-26, note: "Grade B. Supports: architecture has separate, related levels, and each level sets requirements for the one below. It has five levels: business unit, information, information system, data and delivery system. Not covered: our seven levels, a separate semantic level, decision rights per level. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/252", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
definition: A level of abstraction in the architecture stack (business, conceptual, semantic, information, logical, physical, technical) with its own questions, artifacts and decision rights.
aliases:
- Architecture Layers
- Layer Model
has-part:
- '[[Conceptual Data Model]]'
- '[[Semantic Model]]'
- '[[Information Model]]'
- '[[Logical Data Model]]'
- '[[Physical Data Model]]'
governed-by:
- '[[Decision Rights Model]]'
constrained-by:
- '[[Decisions Belong to Their Layer]]'
---

# Architecture Layer

## Definition

An Architecture Layer is a level of abstraction in the architecture stack with its own questions, artifacts and decision rights. This knowledge base distinguishes seven layers (machine-readable in `00-system/taxonomy/layers.yaml`):

| # | Layer | Central question | Typical decisions |
|---|---|---|---|
| 1 | Business | What does the organisation do and need? | scope, business rules, accountability |
| 2 | Conceptual | Which things and relationships matter? | concept scope, high-level relationships |
| 3 | Semantic | What exactly does each concept mean? | definitions, identity, specialization, equivalence |
| 4 | Information | How is meaning represented as information structures, paradigm-independent? | classes, attributes, cardinalities, information-level history |
| 5 | Logical Data | How is information structured in a chosen paradigm? | normalization, keys, temporal modeling approach |
| 6 | Physical Data | How is the logical model realized in a store? | data types, partitioning, indexing, physical history mechanism |
| 7 | Technical Implementation | Which technologies and operations implement it? | products, pipelines, deployment |

## Explanation

Layers are **not interchangeable**. A decision taken at the wrong layer produces lock-in or ambiguity: e.g. defining the meaning of "customer" in a physical table comment ([[Implicit Semantics]]) or choosing a history mechanism before stating the historical requirement ([[Historical Requirements Are Explicit]]).

The chain of realization is:

```text
Business Meaning → Governed Concept → Semantic Model → Information Model → Logical Data Model → Physical Data Model → Technical Implementation
```

Each step `realizes` the step above and is governed by the corresponding level of the [[Decision Rights Model]].

You do not need seven documents. In a small project, one person can answer the questions of several layers in one model or on one page. What counts is that each question gets an answer, and that the choice of a product does not decide what something means.

## Distinctions

- A layer is not a system tier (presentation / application / data). System tiers are a technical decomposition that lives entirely within the technical layer.
- The separation of **semantic** from **information** layer is an interpretation adopted by this knowledge base: the semantic layer answers "what does it mean?", the information layer answers "how is that meaning represented in an information model?".

## Examples

- "A customer is a party that has at least one active agreement" → semantic layer.
- "Customer has attribute `customer since` with cardinality 1..1" → information layer.
- "`customer_since DATE NOT NULL` partitioned by year" → physical layer.

## Open Questions

- Many frameworks merge conceptual and semantic, or information and logical. The seven-layer separation needs review by the domain owner for Foundations.
- The source for levels of architecture has five, one of which is for information systems. It has no separate conceptual or semantic level.
