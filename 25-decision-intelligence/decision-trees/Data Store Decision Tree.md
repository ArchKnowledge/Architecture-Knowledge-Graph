---
id: DA-DTR-0015
type: decision-tree
title: Data Store Decision Tree
domain: Decision Intelligence
layer:
- logical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.4.0
created: 2026-12-24
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/187", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.4.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/247", note: "Prepared by an AI assistant. Verdict: good, given on a description. The reviewer saw one small situation with the advice before and after, not the wording of the new question."}
summary: Guides the choice between a relational database and more specialised stores, and asks for proof before adding one.
recommends:
- '[[Object Storage]]'
- '[[Relational Database]]'
- '[[Column-Oriented Database]]'
- '[[Graph Database]]'
- '[[Key-Value Store]]'
- '[[Search Index]]'
- '[[Document Database]]'
- '[[Time-Series Database]]'
- '[[Reporting Database]]'
- '[[One Shared Spreadsheet]]'
warns-against:
- '[[A New Database for Every Need]]'
decision_logic:
  start: q1
  nodes:
    q1:
      fact: datastore.large_files
      answers:
        'yes':
          outcome: files
        'no':
          next: q1a
    q1a:
      fact: datastore.measurements
      answers:
        'yes':
          next: q1b
        'no':
          next: q2
    q1b:
      fact: datastore.proven_shortfall
      answers:
        'yes':
          outcome: timeseries
        'no':
          outcome: periods
    q2:
      fact: modeling.for_analysis
      answers:
        'yes':
          next: q8
        'no':
          next: q3
    q3:
      fact: datastore.proven_shortfall
      answers:
        'yes':
          next: q4
        'no':
          next: q10
    q10:
      fact: datastore.one_simple_list
      answers:
        'yes':
          outcome: spreadsheet
        'no':
          outcome: relational
    q4:
      fact: modeling.follows_paths
      answers:
        'yes':
          outcome: graph
        'no':
          next: q5
    q5:
      fact: datastore.only_by_key
      answers:
        'yes':
          outcome: keyvalue
        'no':
          next: q6
    q6:
      fact: datastore.text_search
      answers:
        'yes':
          outcome: search
        'no':
          next: q7
    q7:
      fact: modeling.read_as_whole
      answers:
        'yes':
          outcome: document
        'no':
          outcome: cause
    q8:
      fact: datastore.heavy_reports
      answers:
        'yes':
          next: q9
        'no':
          outcome: relational
    q9:
      fact: platform.one_database_enough
      answers:
        'yes':
          outcome: reporting-copy
        'no':
          outcome: columns
  outcomes:
    files:
      label: Object storage for the files, and a relational database for what you know about them
      recommends:
      - '[[Object Storage]]'
      - '[[Relational Database]]'
    timeseries:
      label: A time-series database
      recommends:
      - '[[Time-Series Database]]'
    periods:
      label: A relational database, with the measurements split by period
      recommends:
      - '[[Relational Database]]'
      avoid:
      - '[[A New Database for Every Need]]'
    reporting-copy:
      label: A copy for reports in an ordinary database
      recommends:
      - '[[Reporting Database]]'
      avoid:
      - '[[A New Database for Every Need]]'
    columns:
      label: A column-oriented database, separate from daily work
      recommends:
      - '[[Column-Oriented Database]]'
    spreadsheet:
      label: No database yet - one shared spreadsheet is enough
      recommends:
      - '[[One Shared Spreadsheet]]'
    relational:
      label: A relational database, with its extra features before another product
      recommends:
      - '[[Relational Database]]'
      avoid:
      - '[[A New Database for Every Need]]'
    graph:
      label: A graph database
      recommends:
      - '[[Graph Database]]'
    keyvalue:
      label: A key-value store
      recommends:
      - '[[Key-Value Store]]'
    search:
      label: A search index beside the relational database
      recommends:
      - '[[Search Index]]'
      - '[[Relational Database]]'
    document:
      label: A document database
      recommends:
      - '[[Document Database]]'
    cause:
      label: Stay with a relational database, and first find out what causes the shortfall
      recommends:
      - '[[Relational Database]]'
      avoid:
      - '[[A New Database for Every Need]]'
---

# Data Store Decision Tree

## Purpose

Select the kind of data store for an application or a part of it. Input to [[Select Data Store]].

## Entry Question

**Q1. Is this about large files, such as photos, scans or videos?** Answer for one part of the application at a time. The files and the data about them can go to different stores.

## Decision Logic

Machine-readable in `decision_logic` (front matter); run it with
`python 00-system/validation/dakb.py decide "Data Store Decision Tree"`.
The rendering below is generated by `dakb.py index`.

<!-- BEGIN GENERATED -->
- **q1. Is this about large files, such as photos, scans or videos?** `datastore.large_files`
    - **YES** → Object storage for the files, and a relational database for what you know about them: [[Object Storage]], [[Relational Database]]
    - **NO** →
        - **q1a. Is this about a steady stream of measurements with a time, such as from sensors?** `datastore.measurements`
            - **YES** →
                - **q1b. Is there proof, such as a test with realistic data, that a relational database is not enough for this?** `datastore.proven_shortfall`
                    - **YES** → A time-series database: [[Time-Series Database]]
                    - **NO** → A relational database, with the measurements split by period: [[Relational Database]]; **avoid** [[A New Database for Every Need]]
            - **NO** →
                - **q2. Is the model mainly for reports and analysis?** `modeling.for_analysis`
                    - **YES** →
                        - **q8. Do the reports add up very many rows, or do they slow down daily work?** `datastore.heavy_reports`
                            - **YES** →
                                - **q9. Can one ordinary database hold all this data and answer the questions fast enough, now and in the coming years?** `platform.one_database_enough`
                                    - **YES** → A copy for reports in an ordinary database: [[Reporting Database]]; **avoid** [[A New Database for Every Need]]
                                    - **NO** → A column-oriented database, separate from daily work: [[Column-Oriented Database]]
                            - **NO** → A relational database, with its extra features before another product: [[Relational Database]]; **avoid** [[A New Database for Every Need]]
                    - **NO** →
                        - **q3. Is there proof, such as a test with realistic data, that a relational database is not enough for this?** `datastore.proven_shortfall`
                            - **YES** →
                                - **q4. Do the main questions follow connections of unknown length, such as who is linked to whom through others?** `modeling.follows_paths`
                                    - **YES** → A graph database: [[Graph Database]]
                                    - **NO** →
                                        - **q5. Does the application always know the exact key, and never search on anything else?** `datastore.only_by_key`
                                            - **YES** → A key-value store: [[Key-Value Store]]
                                            - **NO** →
                                                - **q6. Must people search in text, with the best result first and tolerance for typing errors?** `datastore.text_search`
                                                    - **YES** → A search index beside the relational database: [[Search Index]], [[Relational Database]]
                                                    - **NO** →
                                                        - **q7. Is the data always read and saved as one whole, with a structure that differs per item?** `modeling.read_as_whole`
                                                            - **YES** → A document database: [[Document Database]]
                                                            - **NO** → Stay with a relational database, and first find out what causes the shortfall: [[Relational Database]]; **avoid** [[A New Database for Every Need]]
                            - **NO** →
                                - **q10. Is it one simple list of at most a few thousand lines, which a few people change and no other system needs?** `datastore.one_simple_list`
                                    - **YES** → No database yet - one shared spreadsheet is enough: [[One Shared Spreadsheet]]
                                    - **NO** → A relational database, with its extra features before another product: [[Relational Database]]; **avoid** [[A New Database for Every Need]]
<!-- END GENERATED -->

## Outcomes

Each leaf above names the knowledge objects to evaluate, or the anti-pattern to avoid. The tree recommends options; the decision itself is recorded as an architecture decision.

## Assumptions

- The tree prefers the database that is already there. That is a judgement: every extra product costs work each month, also when nobody uses it much.
- A test with realistic data is possible before the choice is final.

## Limitations

- "A few thousand lines" is our own estimate. What counts is that it stays one list, and that no other system needs it. When that changes, answer the questions again.
- Does not say how long measurements must be kept; see [[Select Retention and Archiving Approach]].
- Searching by meaning instead of by words is a separate choice; see [[Retrieval from Documents]].
- Does not compare products or prices.
- When reports stay in the relational database, a copy of it can keep them away from daily work.
