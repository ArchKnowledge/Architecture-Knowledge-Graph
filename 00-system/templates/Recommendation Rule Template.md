---
template_schema: recommendation-rule.schema.yaml
template_for: recommendation-rule
id: DA-RRL-0000
type: recommendation-rule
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
publication_tier: community
created: YYYY-MM-DD
updated: YYYY-MM-DD
review_cycle: semiannual
review_date: YYYY-MM-DD
sources: []
evidence: []
summary: One-sentence summary.
rule:
  when:
  - fact: history.required
    equals: true
  recommend:
  - '[[Pattern A]]'
  because:
  - '[[Principle A]]'
aliases: []
---

<!-- GENERATED authoring template for type `recommendation-rule` (dakb.py generate). Canonical schema: 00-system/schemas/recommendation-rule.schema.yaml
     extending 00-system/metadata/metadata-schema.yaml. Copy to a domain folder, remove template_schema/template_for,
     name the file after the title, assign the next free ID, add precise relationship keys from
     00-system/relationships/relationship-types.yaml, keep `sources: []` unless a verified source exists. -->

# {{title}}

## Rule

_Rendered from `rule` by `dakb.py index` (machine-readable in front matter)._

## Rationale

_Why this exists._

## Evidence

_Write this section._

## Limitations

_Write this section._
