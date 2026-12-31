---
id: DA-SCM-0033
type: scoring-model
title: Data Modeling Method Scoring Model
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
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/278", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked. How well known each method is was named as an estimate."}
summary: Comparison of ways to make a data model on how well others can check it, finding rules, effort, how many people know it and the way to a schema.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: readable
    name: People from the business can check it
    weight: 1
  - id: rules
    name: Finds rules and mistakes in meaning
    weight: 1
  - id: effort
    name: Little time and training
    weight: 1
  - id: known
    name: Many people know it
    weight: 1
  - id: schema
    name: Short way to a database schema
    weight: 1
  options:
  - option: '[[Entity-Relationship Modeling]]'
    scores:
      readable: 4
      rules: 3
      effort: 4
      known: 5
      schema: 4
    because:
      readable: "A drawing with few symbols, and lines you can read aloud."
      rules: "It asks how things relate and how many, but shows few other rules."
      effort: "A first drawing is made in hours."
      known: "It is taught in most courses on databases."
      schema: "Things become tables, almost one to one."
  - option: '[[Fact-Based Modeling]]'
    scores:
      readable: 5
      rules: 5
      effort: 2
      known: 1
      schema: 4
    because:
      readable: "Sentences and examples instead of a drawing."
      rules: "Each rule is a sentence with an example that is not allowed."
      effort: "Every fact is written out and checked."
      known: "Few courses teach it."
      schema: "Tables follow from the sentences by fixed steps."
  - option: '[[UML Class Modeling]]'
    scores:
      readable: 3
      rules: 3
      effort: 3
      known: 4
      schema: 3
    because:
      readable: "Readable after an explanation, with more symbols."
      rules: "Shows kinds of the same thing well, but does not ask for keys."
      effort: "More to learn than an ER diagram."
      known: "Many developers know it, fewer people outside software."
      schema: "Keys and tables still have to be worked out."
  - option: '[[Event Storming]]'
    scores:
      readable: 5
      rules: 3
      effort: 3
      known: 3
      schema: 1
    because:
      readable: "Notes on a wall, in the words of the work."
      rules: "Finds disagreement about the work, but no exact rules."
      effort: "Easy to learn, but it needs many people for a day."
      known: "Known among software teams, less elsewhere."
      schema: "It gives events and words, not tables."
  - option: '[[Four-Step Dimensional Design]]'
    only_when:
    - fact: modeling.for_analysis
      equals: true
    scores:
      readable: 4
      rules: 2
      effort: 4
      known: 4
      schema: 5
    because:
      readable: "People recognise what they filter and count by."
      rules: "It asks what one row stands for, and few other rules."
      effort: "Four choices for each process."
      known: "Well known among people who make reports."
      schema: "The four answers are the tables."
  - option: '[[Query-First Modeling]]'
    only_when:
    - fact: modeling.plan_searches_first
      equals: true
    scores:
      readable: 2
      rules: 1
      effort: 3
      known: 3
      schema: 5
    because:
      readable: "A list of searches is clear, the design that follows is not."
      rules: "It is about speed, not about meaning."
      effort: "The list of searches takes time, and changes often."
      known: "Known among teams that use these databases."
      schema: "The result is the design for the product."
  - option: '[[Normalisation of Existing Data]]'
    only_when:
    - fact: modeling.existing_lists
      equals: true
    scores:
      readable: 2
      rules: 2
      effort: 4
      known: 4
      schema: 5
    because:
      readable: "The steps are technical, the start with real data helps."
      rules: "Finds facts that are stored twice, not what is missing."
      effort: "Three steps on data that you have."
      known: "It is taught in most courses on databases."
      schema: "The result is a set of tables."
  - option: '[[Ontology Modeling with Questions]]'
    only_when:
    - fact: modeling.meaning_for_computers
      equals: true
    scores:
      readable: 2
      rules: 5
      effort: 1
      known: 2
      schema: 1
    because:
      readable: "The questions are clear, the formal model is not."
      rules: "Terms and rules are so precise that a computer can test them."
      effort: "It takes special knowledge and several rounds."
      known: "Known in a small field."
      schema: "It describes meaning, not storage."
assesses:
- '[[Entity-Relationship Modeling]]'
- '[[Fact-Based Modeling]]'
- '[[UML Class Modeling]]'
- '[[Event Storming]]'
- '[[Four-Step Dimensional Design]]'
- '[[Query-First Modeling]]'
- '[[Normalisation of Existing Data]]'
- '[[Ontology Modeling with Questions]]'
supports:
- '[[Select Data Modeling Method]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Data Modeling Method Scoring Model

## Purpose

Make the trade-offs between ways to make a data model explicit. The [[Data Modeling Method Decision Tree]] chooses for a situation; this model shows what each method costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | People from the business can check it (w1) | Finds rules and mistakes in meaning (w1) | Little time and training (w1) | Many people know it (w1) | Short way to a database schema (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[Entity-Relationship Modeling]] | 4 | 3 | 4 | 5 | 4 | 80.0% |
| [[Fact-Based Modeling]] | 5 | 5 | 2 | 1 | 4 | 68.0% |
| [[UML Class Modeling]] | 3 | 3 | 3 | 4 | 3 | 64.0% |
| [[Event Storming]] | 5 | 3 | 3 | 3 | 1 | 60.0% |
| [[Four-Step Dimensional Design]] | 4 | 2 | 4 | 4 | 5 | 76.0% |
| [[Query-First Modeling]] | 2 | 1 | 3 | 3 | 5 | 56.0% |
| [[Normalisation of Existing Data]] | 2 | 2 | 4 | 4 | 5 | 68.0% |
| [[Ontology Modeling with Questions]] | 2 | 5 | 1 | 2 | 1 | 44.0% |

Why these scores:

- **[[Entity-Relationship Modeling]]**
    - People from the business can check it, 4: A drawing with few symbols, and lines you can read aloud.
    - Finds rules and mistakes in meaning, 3: It asks how things relate and how many, but shows few other rules.
    - Little time and training, 4: A first drawing is made in hours.
    - Many people know it, 5: It is taught in most courses on databases.
    - Short way to a database schema, 4: Things become tables, almost one to one.
- **[[Fact-Based Modeling]]**
    - People from the business can check it, 5: Sentences and examples instead of a drawing.
    - Finds rules and mistakes in meaning, 5: Each rule is a sentence with an example that is not allowed.
    - Little time and training, 2: Every fact is written out and checked.
    - Many people know it, 1: Few courses teach it.
    - Short way to a database schema, 4: Tables follow from the sentences by fixed steps.
- **[[UML Class Modeling]]**
    - People from the business can check it, 3: Readable after an explanation, with more symbols.
    - Finds rules and mistakes in meaning, 3: Shows kinds of the same thing well, but does not ask for keys.
    - Little time and training, 3: More to learn than an ER diagram.
    - Many people know it, 4: Many developers know it, fewer people outside software.
    - Short way to a database schema, 3: Keys and tables still have to be worked out.
- **[[Event Storming]]**
    - People from the business can check it, 5: Notes on a wall, in the words of the work.
    - Finds rules and mistakes in meaning, 3: Finds disagreement about the work, but no exact rules.
    - Little time and training, 3: Easy to learn, but it needs many people for a day.
    - Many people know it, 3: Known among software teams, less elsewhere.
    - Short way to a database schema, 1: It gives events and words, not tables.
- **[[Four-Step Dimensional Design]]**
    - People from the business can check it, 4: People recognise what they filter and count by.
    - Finds rules and mistakes in meaning, 2: It asks what one row stands for, and few other rules.
    - Little time and training, 4: Four choices for each process.
    - Many people know it, 4: Well known among people who make reports.
    - Short way to a database schema, 5: The four answers are the tables.
- **[[Query-First Modeling]]**
    - People from the business can check it, 2: A list of searches is clear, the design that follows is not.
    - Finds rules and mistakes in meaning, 1: It is about speed, not about meaning.
    - Little time and training, 3: The list of searches takes time, and changes often.
    - Many people know it, 3: Known among teams that use these databases.
    - Short way to a database schema, 5: The result is the design for the product.
- **[[Normalisation of Existing Data]]**
    - People from the business can check it, 2: The steps are technical, the start with real data helps.
    - Finds rules and mistakes in meaning, 2: Finds facts that are stored twice, not what is missing.
    - Little time and training, 4: Three steps on data that you have.
    - Many people know it, 4: It is taught in most courses on databases.
    - Short way to a database schema, 5: The result is a set of tables.
- **[[Ontology Modeling with Questions]]**
    - People from the business can check it, 2: The questions are clear, the formal model is not.
    - Finds rules and mistakes in meaning, 5: Terms and rules are so precise that a computer can test them.
    - Little time and training, 1: It takes special knowledge and several rounds.
    - Many people know it, 2: Known in a small field.
    - Short way to a database schema, 1: It describes meaning, not storage.

Only in some situations:

- **[[Four-Step Dimensional Design]]** takes part only when: Is the model mainly for reports and analysis? → yes
- **[[Query-First Modeling]]** takes part only when: Will the data go into a database that is only fast for searches you plan beforehand, such as a key-value store? → yes
- **[[Normalisation of Existing Data]]** takes part only when: Is it mainly about putting existing data in order, such as a spreadsheet or an old list? → yes
- **[[Ontology Modeling with Questions]]** takes part only when: Must computers derive new facts from the meaning, or must several organisations mean exactly the same by each term? → yes

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Data Modeling Method Scoring Model" --weight rules=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Some methods only take part in the situation that they were made for. Methods can also be combined, and the scores do not show that.

Scores are not measurements. How many people know a method was not counted. The highest total is not always the best choice.
