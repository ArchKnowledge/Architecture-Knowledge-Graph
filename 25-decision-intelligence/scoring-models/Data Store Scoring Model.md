---
id: DA-SCM-0015
type: scoring-model
title: Data Store Scoring Model
domain: Decision Intelligence
status: proposed
quality: draft
confidence: low
epistemic_status: expert-interpretation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.1
created: 2026-12-24
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/187", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the scores was not asked."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/251", note: "Prepared by an AI assistant. Verdict: good, given on a description. The highest and lowest scores of the new option were shown to the reviewer, without the reasons."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/0", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Comparison of kinds of data stores on new questions, guarded rules, speed for their main task, growth and the work to run them.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: questions
    name: New questions later need no new design
    weight: 1
  - id: rules
    name: The database guards the rules
    weight: 1
  - id: speed
    name: Fast for its main task
    weight: 1
  - id: growth
    name: Grows over many servers
    weight: 1
  - id: effort
    name: Little extra work and knowledge
    weight: 1
  options:
  - option: '[[Relational Database]]'
    scores:
      questions: 5
      rules: 5
      speed: 3
      growth: 2
      effort: 5
    because:
      questions: "SQL answers any question on the tables."
      rules: "Keys, types and rules are checked with every change."
      speed: "Good at most tasks, the best at few."
      growth: "Spreading writes over servers takes extra work."
      effort: "Most teams already have one and know it."
  - option: '[[Document Database]]'
    scores:
      questions: 3
      rules: 2
      speed: 4
      growth: 4
      effort: 3
    because:
      questions: "Any field can be searched, but combining documents is harder."
      rules: "Rules on structure are optional, and rules between documents are up to the application."
      speed: "One read gives the whole item."
      growth: "Documents stand alone, so they are easy to spread."
      effort: "Easy to start with, but the structure needs discipline."
  - option: '[[Key-Value Store]]'
    scores:
      questions: 1
      rules: 1
      speed: 5
      growth: 5
      effort: 4
    because:
      questions: "Only the key finds an item."
      rules: "The store does not look inside the value."
      speed: "One step from key to value."
      growth: "Keys are easy to spread over servers."
      effort: "Simple to run, if it is only a copy that may get lost."
  - option: '[[Graph Database]]'
    scores:
      questions: 4
      rules: 3
      speed: 5
      growth: 2
      effort: 2
    because:
      questions: "New paths need no new design, but totals over everything are slow."
      rules: "Some rules on types and connections, depending on the product."
      speed: "Follows many steps without searching."
      growth: "Connections run across servers, which makes spreading hard."
      effort: "Its own language, and few people know it."
  - option: '[[Column-Oriented Database]]'
    scores:
      questions: 4
      rules: 2
      speed: 5
      growth: 4
      effort: 3
    because:
      questions: "SQL on all columns, but not for single records."
      rules: "Rules are often not checked while loading."
      speed: "Reads only the columns that it needs."
      growth: "Made to divide large totals over servers."
      effort: "Needs a flow that fills it."
  - option: '[[Search Index]]'
    scores:
      questions: 3
      rules: 1
      speed: 5
      growth: 4
      effort: 2
    because:
      questions: "Good at searching and filtering, weak at combining."
      rules: "It is a copy, and the main database guards the rules."
      speed: "Ranks results from millions of texts at once."
      growth: "The index can be divided over servers."
      effort: "A second copy to fill, watch and secure."
  - option: '[[Object Storage]]'
    scores:
      questions: 1
      rules: 1
      speed: 3
      growth: 5
      effort: 4
    because:
      questions: "Finds a file by its name."
      rules: "Does not look inside the file."
      speed: "Fast for large files, slow for many small ones."
      growth: "Practically without limit."
      effort: "Little to run, but access rules need care."
  - option: '[[One Shared Spreadsheet]]'
    only_when:
    - fact: datastore.one_simple_list
      equals: true
    scores:
      questions: 2
      rules: 1
      speed: 3
      growth: 1
      effort: 5
    because:
      questions: "Filtering and adding up are easy, but combining several lists is not."
      rules: "At best it refuses a wrong value in a cell."
      speed: "Fast enough while the list is short."
      growth: "One file, for a few people."
      effort: "Nothing to build, and everybody knows it."
assesses:
- '[[Relational Database]]'
- '[[Document Database]]'
- '[[Key-Value Store]]'
- '[[Graph Database]]'
- '[[Column-Oriented Database]]'
- '[[Search Index]]'
- '[[Object Storage]]'
- '[[One Shared Spreadsheet]]'
supports:
- '[[Select Data Store]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Data Store Scoring Model

## Purpose

Make the trade-offs between kinds of data stores explicit. The [[Data Store Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | New questions later need no new design (w1) | The database guards the rules (w1) | Fast for its main task (w1) | Grows over many servers (w1) | Little extra work and knowledge (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[Relational Database]] | 5 | 5 | 3 | 2 | 5 | 80.0% |
| [[Document Database]] | 3 | 2 | 4 | 4 | 3 | 64.0% |
| [[Key-Value Store]] | 1 | 1 | 5 | 5 | 4 | 64.0% |
| [[Graph Database]] | 4 | 3 | 5 | 2 | 2 | 64.0% |
| [[Column-Oriented Database]] | 4 | 2 | 5 | 4 | 3 | 72.0% |
| [[Search Index]] | 3 | 1 | 5 | 4 | 2 | 60.0% |
| [[Object Storage]] | 1 | 1 | 3 | 5 | 4 | 56.0% |
| [[One Shared Spreadsheet]] | 2 | 1 | 3 | 1 | 5 | 48.0% |

Why these scores:

- **[[Relational Database]]**
    - New questions later need no new design, 5: SQL answers any question on the tables.
    - The database guards the rules, 5: Keys, types and rules are checked with every change.
    - Fast for its main task, 3: Good at most tasks, the best at few.
    - Grows over many servers, 2: Spreading writes over servers takes extra work.
    - Little extra work and knowledge, 5: Most teams already have one and know it.
- **[[Document Database]]**
    - New questions later need no new design, 3: Any field can be searched, but combining documents is harder.
    - The database guards the rules, 2: Rules on structure are optional, and rules between documents are up to the application.
    - Fast for its main task, 4: One read gives the whole item.
    - Grows over many servers, 4: Documents stand alone, so they are easy to spread.
    - Little extra work and knowledge, 3: Easy to start with, but the structure needs discipline.
- **[[Key-Value Store]]**
    - New questions later need no new design, 1: Only the key finds an item.
    - The database guards the rules, 1: The store does not look inside the value.
    - Fast for its main task, 5: One step from key to value.
    - Grows over many servers, 5: Keys are easy to spread over servers.
    - Little extra work and knowledge, 4: Simple to run, if it is only a copy that may get lost.
- **[[Graph Database]]**
    - New questions later need no new design, 4: New paths need no new design, but totals over everything are slow.
    - The database guards the rules, 3: Some rules on types and connections, depending on the product.
    - Fast for its main task, 5: Follows many steps without searching.
    - Grows over many servers, 2: Connections run across servers, which makes spreading hard.
    - Little extra work and knowledge, 2: Its own language, and few people know it.
- **[[Column-Oriented Database]]**
    - New questions later need no new design, 4: SQL on all columns, but not for single records.
    - The database guards the rules, 2: Rules are often not checked while loading.
    - Fast for its main task, 5: Reads only the columns that it needs.
    - Grows over many servers, 4: Made to divide large totals over servers.
    - Little extra work and knowledge, 3: Needs a flow that fills it.
- **[[Search Index]]**
    - New questions later need no new design, 3: Good at searching and filtering, weak at combining.
    - The database guards the rules, 1: It is a copy, and the main database guards the rules.
    - Fast for its main task, 5: Ranks results from millions of texts at once.
    - Grows over many servers, 4: The index can be divided over servers.
    - Little extra work and knowledge, 2: A second copy to fill, watch and secure.
- **[[Object Storage]]**
    - New questions later need no new design, 1: Finds a file by its name.
    - The database guards the rules, 1: Does not look inside the file.
    - Fast for its main task, 3: Fast for large files, slow for many small ones.
    - Grows over many servers, 5: Practically without limit.
    - Little extra work and knowledge, 4: Little to run, but access rules need care.
- **[[One Shared Spreadsheet]]**
    - New questions later need no new design, 2: Filtering and adding up are easy, but combining several lists is not.
    - The database guards the rules, 1: At best it refuses a wrong value in a cell.
    - Fast for its main task, 3: Fast enough while the list is short.
    - Grows over many servers, 1: One file, for a few people.
    - Little extra work and knowledge, 5: Nothing to build, and everybody knows it.

Only in some situations:

- **[[One Shared Spreadsheet]]** takes part only when: Is it one simple list of at most a few thousand lines, which a few people change and no other system needs? → yes

Named by the decision tree, without a score here: [[Reporting Database]], [[Time-Series Database]].

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Data Store Scoring Model" --weight questions=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
