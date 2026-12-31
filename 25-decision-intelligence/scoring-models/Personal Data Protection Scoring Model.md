---
id: DA-SCM-0008
type: scoring-model
title: Personal Data Protection Scoring Model
domain: Decision Intelligence
status: proposed
quality: draft
confidence: low
epistemic_status: expert-interpretation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.2
created: 2026-12-23
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/183", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the scores was not asked."}
summary: Comparison of anonymisation, pseudonymisation and masking on harm after a leak, usefulness, identity, duties and effort.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: leak
    name: Little harm after a leak
    weight: 1
  - id: analysis
    name: Useful for detailed analysis
    weight: 1
  - id: contact
    name: The person can still be reached
    weight: 1
  - id: duties
    name: Fewer duties for personal data
    weight: 1
  - id: effort
    name: Low effort to build and run
    weight: 1
  options:
  - option: '[[Anonymisation]]'
    scores:
      leak: 5
      analysis: 2
      contact: 1
      duties: 5
      effort: 2
    because:
      leak: "Nobody can be recognised, if it was done well."
      analysis: "Totals and patterns only."
      contact: "There is no way back to the person."
      duties: "The GDPR does not apply to anonymous data."
      effort: "Needs tests for recognisable persons, again for each new data set."
  - option: '[[Pseudonymisation]]'
    scores:
      leak: 3
      analysis: 4
      contact: 3
      duties: 2
      effort: 3
    because:
      leak: "Codes hide the identity, but other fields can still point to someone."
      analysis: "Records of one person can be combined over time."
      contact: "Only through the key or link table."
      duties: "It stays personal data, but it is a recognised safeguard."
      effort: "The key or link table needs separate management."
  - option: '[[Data Masking]]'
    scores:
      leak: 1
      analysis: 2
      contact: 5
      duties: 1
      effort: 4
    because:
      leak: "The stored data is still complete."
      analysis: "Hidden fields cannot be analysed, and own queries can reveal them."
      contact: "Users see the person, without the hidden fields."
      duties: "All duties for personal data stay."
      effort: "Rules per field; existing screens keep working."
assesses:
- '[[Anonymisation]]'
- '[[Pseudonymisation]]'
- '[[Data Masking]]'
supports:
- '[[Select Personal Data Protection Technique]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Personal Data Protection Scoring Model

## Purpose

Make the trade-offs between ways to protect personal data explicit. The [[Personal Data Protection Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | Little harm after a leak (w1) | Useful for detailed analysis (w1) | The person can still be reached (w1) | Fewer duties for personal data (w1) | Low effort to build and run (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[Anonymisation]] | 5 | 2 | 1 | 5 | 2 | 60.0% |
| [[Pseudonymisation]] | 3 | 4 | 3 | 2 | 3 | 60.0% |
| [[Data Masking]] | 1 | 2 | 5 | 1 | 4 | 52.0% |

Why these scores:

- **[[Anonymisation]]**
    - Little harm after a leak, 5: Nobody can be recognised, if it was done well.
    - Useful for detailed analysis, 2: Totals and patterns only.
    - The person can still be reached, 1: There is no way back to the person.
    - Fewer duties for personal data, 5: The GDPR does not apply to anonymous data.
    - Low effort to build and run, 2: Needs tests for recognisable persons, again for each new data set.
- **[[Pseudonymisation]]**
    - Little harm after a leak, 3: Codes hide the identity, but other fields can still point to someone.
    - Useful for detailed analysis, 4: Records of one person can be combined over time.
    - The person can still be reached, 3: Only through the key or link table.
    - Fewer duties for personal data, 2: It stays personal data, but it is a recognised safeguard.
    - Low effort to build and run, 3: The key or link table needs separate management.
- **[[Data Masking]]**
    - Little harm after a leak, 1: The stored data is still complete.
    - Useful for detailed analysis, 2: Hidden fields cannot be analysed, and own queries can reveal them.
    - The person can still be reached, 5: Users see the person, without the hidden fields.
    - Fewer duties for personal data, 1: All duties for personal data stay.
    - Low effort to build and run, 4: Rules per field; existing screens keep working.

Named by the decision tree, without a score here: [[Crypto-Shredding]], [[Synthetic Data]].

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Personal Data Protection Scoring Model" --weight leak=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about. Not collecting data about people is not in this table, because there is nothing to compare: the decision tree asks about it.
