---
template_schema: decision-tree.schema.yaml
template_for: decision-tree
id: DA-DTR-0000
type: decision-tree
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
decision_logic:
  start: q1
  nodes:
    q1:
      fact: history.required
      answers:
        'yes':
          outcome: o1
        'no':
          outcome: o2
  outcomes:
    o1:
      label: Evaluate pattern A
      recommends:
      - '[[Pattern A]]'
    o2:
      label: No action
      recommends: []
aliases: []
---

<!-- GENERATED authoring template for type `decision-tree` (dakb.py generate). Canonical schema: 00-system/schemas/decision-tree.schema.yaml
     extending 00-system/metadata/metadata-schema.yaml. Copy to a domain folder, remove template_schema/template_for,
     name the file after the title, assign the next free ID, add precise relationship keys from
     00-system/relationships/relationship-types.yaml, keep `sources: []` unless a verified source exists. -->

# {{title}}

## Purpose

_Write this section._

## Entry Question

_Write this section._

## Decision Logic

_Rendered from `decision_logic` by `dakb.py index` - edit the front matter, not this text._

## Outcomes

_Write this section._

## Assumptions

_Write this section._ _(recommended)_

## Limitations

_Write this section._ _(recommended)_
