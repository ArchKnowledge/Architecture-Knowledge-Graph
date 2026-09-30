---
template_schema: architecture-rule.schema.yaml
template_for: architecture-rule
id: DA-ARL-0000
type: architecture-rule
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
  scope: knowledge-graph
  for_type: pattern
  assert:
    relationship: realizes
    min: 1
  severity: warning
aliases: []
---

<!-- GENERATED authoring template for type `architecture-rule` (dakb.py generate). Canonical schema: 00-system/schemas/architecture-rule.schema.yaml
     extending 00-system/metadata/metadata-schema.yaml. Copy to a domain folder, remove template_schema/template_for,
     name the file after the title, assign the next free ID, add precise relationship keys from
     00-system/relationships/relationship-types.yaml, keep `sources: []` unless a verified source exists. -->

# {{title}}

## Rule

_Rendered from `rule` by `dakb.py index` (machine-readable in front matter)._

## Rationale

_Why this exists._

## Enforcement

_Write this section._

## Exceptions

_Write this section._
