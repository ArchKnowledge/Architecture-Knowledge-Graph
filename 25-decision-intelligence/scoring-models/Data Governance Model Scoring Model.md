---
id: DA-SCM-0034
type: scoring-model
title: Data Governance Model Scoring Model
domain: Decision Intelligence
status: proposed
quality: draft
confidence: low
epistemic_status: expert-interpretation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-31
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/281", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Comparison of central, federated and local rules for data on freedom, data that fits together, introduction, governance work, growth and compliance.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: autonomy
    name: Freedom for the domains
    weight: 1
  - id: consistency
    name: Data fits together
    weight: 1
  - id: simplicity
    name: Easy to introduce
    weight: 1
  - id: overhead
    name: Little governance work
    weight: 1
  - id: scale
    name: Can grow to many domains
    weight: 1
  - id: compliance
    name: Easy to show that you comply with rules
    weight: 1
  options:
  - option: '[[Central Data Governance]]'
    scores:
      autonomy: 1
      consistency: 5
      simplicity: 3
      overhead: 3
      scale: 2
      compliance: 5
    because:
      autonomy: "The domains carry out what others decide."
      consistency: "One meaning and one rule for everybody, if they are kept."
      simplicity: "One group is quickly formed, but every domain has to change."
      overhead: "One group does most of the work, but exceptions take time."
      scale: "Every new domain and question comes to the same group."
      compliance: "One place that knows the rules and can show them."
  - option: '[[Federated Data Governance]]'
    scores:
      autonomy: 4
      consistency: 4
      simplicity: 2
      overhead: 2
      scale: 4
      compliance: 4
    because:
      autonomy: "Free, except for the short list."
      consistency: "Shared data fits together, the rest may differ."
      simplicity: "Needs people in every domain, a shared group and a mandate."
      overhead: "Work in every domain, and meetings to agree."
      scale: "Each domain brings its own people; the short list stays short."
      compliance: "The same rules for privacy, but each domain has to keep them."
  - option: '[[Local Data Governance]]'
    scores:
      autonomy: 5
      consistency: 2
      simplicity: 4
      overhead: 4
      scale: 2
      compliance: 2
    because:
      autonomy: "Each domain decides everything itself."
      consistency: "Only the data that is exchanged fits, pair by pair."
      simplicity: "Nothing changes until data is exchanged."
      overhead: "Little at first, more with every exchange."
      scale: "Every new exchange needs its own agreement."
      compliance: "Every domain has to show it separately, in its own words."
assesses:
- '[[Central Data Governance]]'
- '[[Federated Data Governance]]'
- '[[Local Data Governance]]'
supports:
- '[[Select Data Governance Model]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Data Governance Model Scoring Model

## Purpose

Make the trade-offs between ways to govern data explicit. The [[Data Governance Model Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Freedom for the domains (w1) | Data fits together (w1) | Easy to introduce (w1) | Little governance work (w1) | Can grow to many domains (w1) | Easy to show that you comply with rules (w1) | Weighted |
|---|---|---|---|---|---|---|---|
| [[Central Data Governance]] | 1 | 5 | 3 | 3 | 2 | 5 | 63.3% |
| [[Federated Data Governance]] | 4 | 4 | 2 | 2 | 4 | 4 | 66.7% |
| [[Local Data Governance]] | 5 | 2 | 4 | 4 | 2 | 2 | 63.3% |

Why these scores:

- **[[Central Data Governance]]**
    - Freedom for the domains, 1: The domains carry out what others decide.
    - Data fits together, 5: One meaning and one rule for everybody, if they are kept.
    - Easy to introduce, 3: One group is quickly formed, but every domain has to change.
    - Little governance work, 3: One group does most of the work, but exceptions take time.
    - Can grow to many domains, 2: Every new domain and question comes to the same group.
    - Easy to show that you comply with rules, 5: One place that knows the rules and can show them.
- **[[Federated Data Governance]]**
    - Freedom for the domains, 4: Free, except for the short list.
    - Data fits together, 4: Shared data fits together, the rest may differ.
    - Easy to introduce, 2: Needs people in every domain, a shared group and a mandate.
    - Little governance work, 2: Work in every domain, and meetings to agree.
    - Can grow to many domains, 4: Each domain brings its own people; the short list stays short.
    - Easy to show that you comply with rules, 4: The same rules for privacy, but each domain has to keep them.
- **[[Local Data Governance]]**
    - Freedom for the domains, 5: Each domain decides everything itself.
    - Data fits together, 2: Only the data that is exchanged fits, pair by pair.
    - Easy to introduce, 4: Nothing changes until data is exchanged.
    - Little governance work, 4: Little at first, more with every exchange.
    - Can grow to many domains, 2: Every new exchange needs its own agreement.
    - Easy to show that you comply with rules, 2: Every domain has to show it separately, in its own words.

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Data Governance Model Scoring Model" --weight compliance=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

The totals lie close together, so the weights decide the order. That is a reason to talk about the weights first, and not to trust the total.

The scores for federated rules assume that its conditions are met: people in each domain, and somebody who can settle a disagreement. Without those, it scores lower on almost everything.

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
