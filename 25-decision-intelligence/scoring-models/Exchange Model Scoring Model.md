---
id: DA-SCM-0023
type: scoring-model
title: Exchange Model Scoring Model
domain: Decision Intelligence
status: proposed
quality: draft
confidence: low
epistemic_status: expert-interpretation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.2
created: 2026-12-24
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/191", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the scores was not asked."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.2, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/0", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Comparison of ways to choose an exchange format on translations, agreement, freedom to change, use outside and speed.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: translations
    name: Few translations with many systems
    weight: 1
  - id: agreement
    name: Little to agree on
    weight: 1
  - id: change
    name: A system can change on its own
    weight: 1
  - id: outside
    name: Understood by other organisations
    weight: 1
  - id: speed
    name: First connection works quickly
    weight: 1
  options:
  - option: '[[Direct Mapping]]'
    scores:
      translations: 1
      agreement: 4
      change: 2
      outside: 2
      speed: 5
    because:
      translations: "One for each pair and direction."
      agreement: "Only the two teams involved."
      change: "A change touches every translation of that system."
      outside: "Only by the partner it was made for."
      speed: "Nothing to set up first."
  - option: '[[Published Source Format]]'
    scores:
      translations: 3
      agreement: 5
      change: 4
      outside: 2
      speed: 4
    because:
      translations: "One for each receiver of each source."
      agreement: "The source decides, after listening to the receivers."
      change: "The source can change inside, as long as the published format stays."
      outside: "Partners have to learn the words of the source."
      speed: "The source has to design one format first."
  - option: '[[Shared Exchange Model]]'
    scores:
      translations: 5
      agreement: 1
      change: 3
      outside: 2
      speed: 2
    because:
      translations: "Two for each system at most."
      agreement: "All parties have to agree on the meaning."
      change: "Free inside, but a change to the model needs everybody."
      outside: "Partners have to learn your model."
      speed: "The model has to be agreed first."
  - option: '[[Adopted Industry Exchange Model]]'
    scores:
      translations: 5
      agreement: 3
      change: 3
      outside: 5
      speed: 2
    because:
      translations: "Two for each system at most."
      agreement: "The standard is given, but the choices in it are not."
      change: "Free inside, but the standard changes slowly."
      outside: "Many partners know it already."
      speed: "Takes time to learn and to test."
assesses:
- '[[Direct Mapping]]'
- '[[Published Source Format]]'
- '[[Shared Exchange Model]]'
- '[[Adopted Industry Exchange Model]]'
supports:
- '[[Select Canonical Model or Direct Mappings]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Exchange Model Scoring Model

## Purpose

Make the trade-offs between ways to agree on an exchange format explicit. The [[Exchange Model Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Few translations with many systems (w1) | Little to agree on (w1) | A system can change on its own (w1) | Understood by other organisations (w1) | First connection works quickly (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[Direct Mapping]] | 1 | 4 | 2 | 2 | 5 | 56.0% |
| [[Published Source Format]] | 3 | 5 | 4 | 2 | 4 | 72.0% |
| [[Shared Exchange Model]] | 5 | 1 | 3 | 2 | 2 | 52.0% |
| [[Adopted Industry Exchange Model]] | 5 | 3 | 3 | 5 | 2 | 72.0% |

Why these scores:

- **[[Direct Mapping]]**
    - Few translations with many systems, 1: One for each pair and direction.
    - Little to agree on, 4: Only the two teams involved.
    - A system can change on its own, 2: A change touches every translation of that system.
    - Understood by other organisations, 2: Only by the partner it was made for.
    - First connection works quickly, 5: Nothing to set up first.
- **[[Published Source Format]]**
    - Few translations with many systems, 3: One for each receiver of each source.
    - Little to agree on, 5: The source decides, after listening to the receivers.
    - A system can change on its own, 4: The source can change inside, as long as the published format stays.
    - Understood by other organisations, 2: Partners have to learn the words of the source.
    - First connection works quickly, 4: The source has to design one format first.
- **[[Shared Exchange Model]]**
    - Few translations with many systems, 5: Two for each system at most.
    - Little to agree on, 1: All parties have to agree on the meaning.
    - A system can change on its own, 3: Free inside, but a change to the model needs everybody.
    - Understood by other organisations, 2: Partners have to learn your model.
    - First connection works quickly, 2: The model has to be agreed first.
- **[[Adopted Industry Exchange Model]]**
    - Few translations with many systems, 5: Two for each system at most.
    - Little to agree on, 3: The standard is given, but the choices in it are not.
    - A system can change on its own, 3: Free inside, but the standard changes slowly.
    - Understood by other organisations, 5: Many partners know it already.
    - First connection works quickly, 2: Takes time to learn and to test.

Named by the decision tree, without a score here: [[Translation Layer at the Border]].

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Exchange Model Scoring Model" --weight translations=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
