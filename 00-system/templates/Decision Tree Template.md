---
template_schema: decision-tree.schema.yaml
template_for: decision-tree
id: DA-DTR-0000
type: decision-tree
title: Same As File Name
domain: One of 00-system/taxonomy/domains.yaml
status: draft
quality: draft
confidence: medium
epistemic_status: expert-interpretation
owner: unassigned
reviewer: unassigned
version: 0.1.0
created: YYYY-MM-DD
updated: YYYY-MM-DD
review_date: YYYY-MM-DD
sources: []
summary: One-sentence summary.
publication_tier: community
aliases: []
related-to: []
---

<!-- Authoring template for type `decision-tree`. Canonical schema: 00-system/schemas/decision-tree.schema.yaml.
     Copy to the target domain folder, rename the file to the title, assign the next free ID,
     replace `related-to` with precise relationship keys from 00-system/relationships,
     and leave `sources: []` if no verified source exists. Never invent sources. -->

# {{title}}

## Purpose

_What this artifact is for._

## Entry Question

_The question that starts the tree._

## Decision Logic

_Nested questions; every leaf links to a knowledge object (pattern/decision)._

## Outcomes

_Table of outcomes and linked objects._

## Assumptions

_Assumptions the decision depends on._ _(recommended)_

## Limitations

_Known limitations._ _(recommended)_
```text
Question?
├── YES → Next question?
│         ├── YES → Evaluate [[Pattern A]]
│         └── NO  → Evaluate [[Pattern B]]
└── NO  → Evaluate [[Pattern C]]
```
