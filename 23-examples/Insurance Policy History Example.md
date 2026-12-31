---
id: DA-EXA-0001
type: example
title: Insurance Policy History Example
domain: Examples & Case Studies
status: proposed
quality: draft
confidence: medium
epistemic_status: hypothesis
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/264", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: 'Fictitious worked example: taking a history-strategy decision for policy data from requirement to recommendation, using the decision tree, a recommendation rule and a scoring model.'
depends-on:
- '[[Policy State Is Reproducible As Known At Any Past Date]]'
consumes:
- '[[Select Historical Data Strategy]]'
- '[[Database History Pattern Decision Tree]]'
- '[[Retroactive Corrections Call for Bitemporal History]]'
- '[[History Strategy Scoring Model]]'
steps:
- decision: '[[Select Historical Data Strategy]]'
  situation: "The insurer must be able to show a policy as it was known on any date. Changes are often entered late, and count from an earlier date."
  facts: {history.required: true, history.retroactive_corrections: true}
  advice: [Bitemporal Data Model]
---

# Insurance Policy History Example

## Context

**Fictitious.** An insurer replaces its policy administration. Requirement: [[Policy State Is Reproducible As Known At Any Past Date]]. No real organisation, data or outcome is described.

## Illustration

<!-- BEGIN GENERATED -->
1. **[[Select Historical Data Strategy]]**. The insurer must be able to show a policy as it was known on any date. Changes are often entered late, and count from an earlier date.
    - Must historical states of this data be reconstructable? **Yes**
    - Must backdated business corrections be reconstructable 'as known at' a past time? **Yes**
    - Advice: [[Bitemporal Data Model]]
<!-- END GENERATED -->

Two questions are enough. Three things support the answer or put it in doubt:

- **The rule.** [[Retroactive Corrections Call for Bitemporal History]] gives the same advice when the past must also be reproducible, as it must here.
- **The scores.** In the [[History Strategy Scoring Model]] with its normal weights, the bitemporal model comes last. Three options that take less effort share the first place: [[System-Versioned History Table]], [[Slowly Changing Dimension Type 2]] and [[Dated Copy]]. When late corrections count for 5 instead of 3, the bitemporal model is first. Scores compare, but do not check whether an option meets the requirement. The tree does.
- **The downsides.** Writing and asking questions become harder, and more has to be stored. The insurer therefore uses it for policies only, and not for every table.

The whole answer:

```bash
python 00-system/validation/dakb.py advise "Select Historical Data Strategy" \
  --fact history.required=true --fact history.retroactive_corrections=true \
  --fact history.reproducibility_required=true --weight retroactive=5
```

The [[Data Architect]] takes the decision and records it. `advise` can write a draft of that record with `--adr`.

## Lessons

- The questions remove options, the rule gives a reason, and the scores show what an option costs.
- An option that scores well can still miss the requirement.
- A person decides, and writes down why.
