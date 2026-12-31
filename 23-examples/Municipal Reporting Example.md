---
id: DA-EXA-0004
type: example
title: Municipal Reporting Example
domain: Examples & Case Studies
status: proposed
quality: draft
confidence: medium
epistemic_status: hypothesis
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.1
created: 2026-12-24
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/264", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Fictitious worked example of a municipality with a small data team that sets up reliable reports, in seven decisions.
consumes:
- '[[Select Metadata Catalogue Approach]]'
- '[[Select Data Ownership Model]]'
- '[[Select Data Platform Architecture]]'
- '[[Select Data Processing Style]]'
- '[[Select Pipeline Orchestration]]'
- '[[Select Where Data Quality Is Checked]]'
- '[[Select Where Metrics Are Defined]]'
steps:
- decision: '[[Select Metadata Catalogue Approach]]'
  situation: "Colleagues ask every week which data exists, and what it means. There are about forty data sets that seldom change."
  facts: {metadata.question_known: true, metadata.others_search: true, metadata.own_catalogues: false, metadata.many_or_changing: false}
  advice: [Shared List of Data Sets]
- decision: '[[Select Data Ownership Model]]'
  situation: "The data team keeps up with the questions."
  facts: {ownership.central_bottleneck: false, ownership.little_work: false, ownership.central_knows_data: true}
  advice: [Central Data Team]
- decision: '[[Select Data Platform Architecture]]'
  situation: "Reports compare ten years, while the systems keep two. The data consists of tables, may be copied, and is read by one product. A test shows that one ordinary database is fast enough."
  facts: {integration.copy_allowed: true, platform.large_or_historical: true, platform.not_in_tables: false, platform.open_storage: false, platform.one_database_enough: true}
  advice: [Reporting Database]
- decision: '[[Select Data Processing Style]]'
  situation: "Figures of yesterday are early enough."
  facts: {processing.max_delay_minutes: 1440}
  advice: [Batch Extract-Transform-Load]
- decision: '[[Select Pipeline Orchestration]]'
  situation: "The steps need each other's results, and all run on the new platform. Each step can safely run again. The data is ready at fixed times."
  facts: {pipeline.steps_repeatable: true, pipeline.arrival_unpredictable: false, pipeline.steps_depend: true, pipeline.several_tools: false}
  advice: [Workflow Inside the Platform]
- decision: '[[Select Where Data Quality Is Checked]]'
  situation: "Mistakes come from old systems that the municipality cannot change. A wrong record is annoying in a report, but not harmful."
  facts: {quality.preventable_at_entry: false, quality.harmful_if_used: false}
  advice: [Data Quality Monitoring]
- decision: '[[Select Where Metrics Are Defined]]'
  situation: "There is one reporting tool."
  facts: {metrics.several_tools: false}
  advice: [Metrics in the Reporting Tool]
---

# Municipal Reporting Example

## Context

**Fictitious.** A municipality has forty data sets in ten systems, and a data team of four people. Managers get different figures for the same question. The team may set up a new reporting environment. No real organisation, data or outcome is described.

## Illustration

Each step takes one decision. The answers come from the situation, and the advice from the decision tree. A test runs every step again after each change of this knowledge base.

<!-- BEGIN GENERATED -->
1. **[[Select Metadata Catalogue Approach]]**. Colleagues ask every week which data exists, and what it means. There are about forty data sets that seldom change.
    - Do you know which questions people have about data that they cannot answer now? **Yes**
    - Do people outside the team that makes the data search for it? **Yes**
    - Do several parts already have their own catalogue, which will remain? **No**
    - Are there more than about fifty data sets, or do they change nearly every week? **No**
    - Advice: [[Shared List of Data Sets]]
2. **[[Select Data Ownership Model]]**. The data team keeps up with the questions.
    - Do people wait too long because one central team does all data work? **No**
    - Is there so little data work that one or two people can do it beside their other work? **No**
    - Does the central team know the data of the departments well enough to deliver it right? **Yes**
    - Advice: [[Central Data Team]]
3. **[[Select Data Platform Architecture]]**. Reports compare ten years, while the systems keep two. The data consists of tables, may be copied, and is read by one product. A test shows that one ordinary database is fast enough.
    - May the data be physically copied to the consumer's environment? **Yes**
    - Do the analyses read large amounts of data, or need history that the sources do not keep? **Yes**
    - Must the platform hold data that is not in tables, such as documents, images or sensor files? **No**
    - Must several engines or products read the same stored data directly, in an open format? **No**
    - Can one ordinary database hold all this data and answer the questions fast enough, now and in the coming years? **Yes**
    - Advice: [[Reporting Database]]
4. **[[Select Data Processing Style]]**. Figures of yesterday are early enough.
    - How old may the data or the result be at most? **1440**
    - Advice: [[Batch Extract-Transform-Load]]
5. **[[Select Pipeline Orchestration]]**. The steps need each other's results, and all run on the new platform. Each step can safely run again. The data is ready at fixed times.
    - Can each step run again after a failure, without leaving double or half data? **Yes**
    - Does the data arrive at changing moments, or when another team is ready? **No**
    - Do steps need the result of other steps? **Yes**
    - Do the steps run in several tools or systems? **No**
    - Advice: [[Workflow Inside the Platform]]
6. **[[Select Where Data Quality Is Checked]]**. Mistakes come from old systems that the municipality cannot change. A wrong record is annoying in a report, but not harmful.
    - Can the mistake be prevented where the data is created, for example with a check in a form of a system that you can change? **No**
    - Does wrong data do so much harm that older or incomplete data is better? **No**
    - Advice: [[Data Quality Monitoring]]
7. **[[Select Where Metrics Are Defined]]**. There is one reporting tool.
    - Are the same metrics needed in more than one tool, now or soon, such as two reporting tools, an application or an AI assistant? **No**
    - Advice: [[Metrics in the Reporting Tool]]
<!-- END GENERATED -->

## Lessons

- Nearly every time, the small team gets the option with the least to look after. That is a strategy as well.
- The different figures are not solved by the platform. That takes one definition per figure, with an owner.
- Three answers change when the municipality grows: more data sets, a second reporting tool, or a team that cannot keep up. Look at them again once a year.
