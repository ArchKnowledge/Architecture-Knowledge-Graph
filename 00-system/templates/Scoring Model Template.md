---
template_schema: scoring-model.schema.yaml
template_for: scoring-model
id: DA-SCM-0000
type: scoring-model
title: Same As File Name
domain: One of 00-system/taxonomy/domains.yaml
status: draft
quality: draft
version: 0.1.0
owner: unassigned
reviewer: unassigned
authority: unreviewed
confidence: medium
epistemic_status: expert-interpretation
created: YYYY-MM-DD
updated: YYYY-MM-DD
review_cycle: semiannual
review_date: YYYY-MM-DD
sources: []
evidence: []
summary: One-sentence summary.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: c1
    name: Criterion
    weight: 1
  options:
  - option: '[[Pattern A]]'
    scores:
      c1: 3
    because:
      c1: One line that explains the score
aliases: []
---

<!-- GENERATED authoring template for type `scoring-model` (dakb.py generate). Canonical schema: 00-system/schemas/scoring-model.schema.yaml
     extending 00-system/metadata/metadata-schema.yaml. Copy to a domain folder, remove template_schema/template_for,
     name the file after the title, assign the next free ID, add precise relationship keys from
     00-system/relationships/relationship-types.yaml, keep `sources: []` unless a verified source exists. -->

# {{title}}

## Purpose

_Write this section._

## Criteria

_Rendered from `scoring_model` by `dakb.py index`._

## Options

_Write this section._

## How to Use

_Write this section._

## Limitations

_Write this section._
