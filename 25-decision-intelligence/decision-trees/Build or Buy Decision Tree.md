---
id: DA-DTR-0019
type: decision-tree
title: Build or Buy Decision Tree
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
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/191", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/249", note: "Prepared by an AI assistant. Verdict: good, given on a description. The reviewer saw one small situation with the advice before and after, not the wording of the new question."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.4.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/275", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Guides the choice between reusing or improving software, a ready-made product, your own software, and a custom part beside a product.
recommends:
- '[[Reuse of Existing Software]]'
- '[[Existing Software Improved]]'
- '[[Replacement in Steps]]'
- '[[Custom Part Beside a Product]]'
- '[[Ready-Made Software]]'
- '[[Custom Software]]'
- '[[One Shared Spreadsheet]]'
warns-against:
- '[[Product Rebuilt to Fit]]'
decision_logic:
  start: q1
  nodes:
    q1:
      fact: sourcing.exists_already
      answers:
        'yes':
          next: q6
        'no':
          next: q7
    q6:
      fact: sourcing.existing_has_future
      answers:
        'yes':
          next: q8
        'no':
          next: q7
    q8:
      fact: sourcing.existing_falls_short
      answers:
        'yes':
          next: q9
        'no':
          outcome: reuse
    q9:
      fact: sourcing.small_change_solves
      answers:
        'yes':
          outcome: improve
        'no':
          next: q7
    q10:
      fact: sourcing.others_depend
      answers:
        'yes':
          outcome: steps
        'no':
          outcome: at_once
    q2:
      fact: sourcing.product_fits
      answers:
        'yes':
          next: q3
        'no':
          next: q4
    q3:
      fact: sourcing.special_to_us
      answers:
        'yes':
          outcome: beside
        'no':
          outcome: buy
    q4:
      fact: sourcing.special_to_us
      answers:
        'yes':
          next: q5
        'no':
          outcome: adapt
    q5:
      fact: sourcing.can_maintain
      answers:
        'yes':
          outcome: build
        'no':
          outcome: partner
    q7:
      fact: sourcing.office_programs_enough
      answers:
        'yes':
          outcome: office
        'no':
          next: q2
  outcomes:
    office:
      label: Buy and build nothing yet - use the office programs that you have
      recommends:
      - '[[One Shared Spreadsheet]]'
    reuse:
      label: Use the software that is already there
      recommends:
      - '[[Reuse of Existing Software]]'
    improve:
      label: Keep the software that you have, and improve it with small changes. Look again each year
      recommends:
      - '[[Existing Software Improved]]'
    steps:
      label: Loosen the others from the old software first, and then replace it part by part
      recommends:
      - '[[Replacement in Steps]]'
    at_once:
      label: Nothing depends on old software, so you can start or switch in one go
      recommends: []
    beside:
      label: Buy the common part, and build only the special part beside it
      recommends:
      - '[[Custom Part Beside a Product]]'
      avoid:
      - '[[Product Rebuilt to Fit]]'
      next: q10
    buy:
      label: Take a product, and use it as it was meant
      recommends:
      - '[[Ready-Made Software]]'
      avoid:
      - '[[Product Rebuilt to Fit]]'
      next: q10
    adapt:
      label: Look again at what is really needed, and adapt your way of working to a product
      recommends:
      - '[[Ready-Made Software]]'
      avoid:
      - '[[Product Rebuilt to Fit]]'
      next: q10
    build:
      label: Have it made, and keep a team for it
      recommends:
      - '[[Custom Software]]'
      next: q10
    partner:
      label: Have a supplier build and maintain it, and keep the program and the data in your own hands. If that cannot be arranged, make the need smaller first
      recommends:
      - '[[Custom Software]]'
      next: q10
---

# Build or Buy Decision Tree

## Purpose

Select how to get the software for one task. Input to [[Select Build or Buy]].

## Entry Question

**Q1. Is there software in reach that already does most of it?** That is, something your organisation has, or something it can share with others. Answer for one part of the system at a time.

## Decision Logic

Machine-readable in `decision_logic` (front matter); run it with
`python 00-system/validation/dakb.py decide "Build or Buy Decision Tree"`.
The rendering below is generated by `dakb.py index`.

<!-- BEGIN GENERATED -->
- **q1. Do you already have software that does most of what is needed, or can you share that of another organisation?** `sourcing.exists_already`
    - **YES** →
        - **q6. Will that software be maintained and kept secure for years, and can it take the use that you expect?** `sourcing.existing_has_future`
            - **YES** →
                - **q8. Does it fall short on something that really matters, such as much work by hand or a missing connection?** `sourcing.existing_falls_short`
                    - **YES** →
                        - **q9. Did a trial show that settings, a small change or a small part beside it solve that well enough for the coming years?** `sourcing.small_change_solves`
                            - **YES** → Keep the software that you have, and improve it with small changes. Look again each year: [[Existing Software Improved]]
                            - **NO** →
                                - **q7. Can you do it well enough with the office programs that you have, such as a shared list, a form and a calendar?** `sourcing.office_programs_enough`
                                    - **YES** → Buy and build nothing yet - use the office programs that you have: [[One Shared Spreadsheet]]
                                    - **NO** →
                                        - **q2. Is there a product that does most of what is needed with settings alone, without changes to its program?** `sourcing.product_fits`
                                            - **YES** →
                                                - **q3. Is this task what makes you better than others, or something that only you have to do?** `sourcing.special_to_us`
                                                    - **YES** → Buy the common part, and build only the special part beside it: [[Custom Part Beside a Product]]; **avoid** [[Product Rebuilt to Fit]]
                                                        - then:
                                                            - **q10. Do other systems, teams or releases depend on old software that this replaces?** `sourcing.others_depend`
                                                                - **YES** → Loosen the others from the old software first, and then replace it part by part: [[Replacement in Steps]]
                                                                - **NO** → Nothing depends on old software, so you can start or switch in one go: —
                                                    - **NO** → Take a product, and use it as it was meant: [[Ready-Made Software]]; **avoid** [[Product Rebuilt to Fit]]
                                                        - then:
                                                            - **q10. Do other systems, teams or releases depend on old software that this replaces?** `sourcing.others_depend`
                                                                - **YES** → Loosen the others from the old software first, and then replace it part by part: [[Replacement in Steps]]
                                                                - **NO** → Nothing depends on old software, so you can start or switch in one go: —
                                            - **NO** →
                                                - **q4. Is this task what makes you better than others, or something that only you have to do?** `sourcing.special_to_us`
                                                    - **YES** →
                                                        - **q5. Do you have the people and the money to maintain your own software for years?** `sourcing.can_maintain`
                                                            - **YES** → Have it made, and keep a team for it: [[Custom Software]]
                                                                - then:
                                                                    - **q10. Do other systems, teams or releases depend on old software that this replaces?** `sourcing.others_depend`
                                                                        - **YES** → Loosen the others from the old software first, and then replace it part by part: [[Replacement in Steps]]
                                                                        - **NO** → Nothing depends on old software, so you can start or switch in one go: —
                                                            - **NO** → Have a supplier build and maintain it, and keep the program and the data in your own hands. If that cannot be arranged, make the need smaller first: [[Custom Software]]
                                                                - then:
                                                                    - **q10. Do other systems, teams or releases depend on old software that this replaces?** `sourcing.others_depend`
                                                                        - **YES** → Loosen the others from the old software first, and then replace it part by part: [[Replacement in Steps]]
                                                                        - **NO** → Nothing depends on old software, so you can start or switch in one go: —
                                                    - **NO** → Look again at what is really needed, and adapt your way of working to a product: [[Ready-Made Software]]; **avoid** [[Product Rebuilt to Fit]]
                                                        - then:
                                                            - **q10. Do other systems, teams or releases depend on old software that this replaces?** `sourcing.others_depend`
                                                                - **YES** → Loosen the others from the old software first, and then replace it part by part: [[Replacement in Steps]]
                                                                - **NO** → Nothing depends on old software, so you can start or switch in one go: —
                    - **NO** → Use the software that is already there: [[Reuse of Existing Software]]
            - **NO** →
                - **q7. Can you do it well enough with the office programs that you have, such as a shared list, a form and a calendar?** `sourcing.office_programs_enough`
                    - **YES** → Buy and build nothing yet - use the office programs that you have: [[One Shared Spreadsheet]]
                    - **NO** →
                        - **q2. Is there a product that does most of what is needed with settings alone, without changes to its program?** `sourcing.product_fits`
                            - **YES** →
                                - **q3. Is this task what makes you better than others, or something that only you have to do?** `sourcing.special_to_us`
                                    - **YES** → Buy the common part, and build only the special part beside it: [[Custom Part Beside a Product]]; **avoid** [[Product Rebuilt to Fit]]
                                        - then:
                                            - **q10. Do other systems, teams or releases depend on old software that this replaces?** `sourcing.others_depend`
                                                - **YES** → Loosen the others from the old software first, and then replace it part by part: [[Replacement in Steps]]
                                                - **NO** → Nothing depends on old software, so you can start or switch in one go: —
                                    - **NO** → Take a product, and use it as it was meant: [[Ready-Made Software]]; **avoid** [[Product Rebuilt to Fit]]
                                        - then:
                                            - **q10. Do other systems, teams or releases depend on old software that this replaces?** `sourcing.others_depend`
                                                - **YES** → Loosen the others from the old software first, and then replace it part by part: [[Replacement in Steps]]
                                                - **NO** → Nothing depends on old software, so you can start or switch in one go: —
                            - **NO** →
                                - **q4. Is this task what makes you better than others, or something that only you have to do?** `sourcing.special_to_us`
                                    - **YES** →
                                        - **q5. Do you have the people and the money to maintain your own software for years?** `sourcing.can_maintain`
                                            - **YES** → Have it made, and keep a team for it: [[Custom Software]]
                                                - then:
                                                    - **q10. Do other systems, teams or releases depend on old software that this replaces?** `sourcing.others_depend`
                                                        - **YES** → Loosen the others from the old software first, and then replace it part by part: [[Replacement in Steps]]
                                                        - **NO** → Nothing depends on old software, so you can start or switch in one go: —
                                            - **NO** → Have a supplier build and maintain it, and keep the program and the data in your own hands. If that cannot be arranged, make the need smaller first: [[Custom Software]]
                                                - then:
                                                    - **q10. Do other systems, teams or releases depend on old software that this replaces?** `sourcing.others_depend`
                                                        - **YES** → Loosen the others from the old software first, and then replace it part by part: [[Replacement in Steps]]
                                                        - **NO** → Nothing depends on old software, so you can start or switch in one go: —
                                    - **NO** → Look again at what is really needed, and adapt your way of working to a product: [[Ready-Made Software]]; **avoid** [[Product Rebuilt to Fit]]
                                        - then:
                                            - **q10. Do other systems, teams or releases depend on old software that this replaces?** `sourcing.others_depend`
                                                - **YES** → Loosen the others from the old software first, and then replace it part by part: [[Replacement in Steps]]
                                                - **NO** → Nothing depends on old software, so you can start or switch in one go: —
    - **NO** →
        - **q7. Can you do it well enough with the office programs that you have, such as a shared list, a form and a calendar?** `sourcing.office_programs_enough`
            - **YES** → Buy and build nothing yet - use the office programs that you have: [[One Shared Spreadsheet]]
            - **NO** →
                - **q2. Is there a product that does most of what is needed with settings alone, without changes to its program?** `sourcing.product_fits`
                    - **YES** →
                        - **q3. Is this task what makes you better than others, or something that only you have to do?** `sourcing.special_to_us`
                            - **YES** → Buy the common part, and build only the special part beside it: [[Custom Part Beside a Product]]; **avoid** [[Product Rebuilt to Fit]]
                                - then:
                                    - **q10. Do other systems, teams or releases depend on old software that this replaces?** `sourcing.others_depend`
                                        - **YES** → Loosen the others from the old software first, and then replace it part by part: [[Replacement in Steps]]
                                        - **NO** → Nothing depends on old software, so you can start or switch in one go: —
                            - **NO** → Take a product, and use it as it was meant: [[Ready-Made Software]]; **avoid** [[Product Rebuilt to Fit]]
                                - then:
                                    - **q10. Do other systems, teams or releases depend on old software that this replaces?** `sourcing.others_depend`
                                        - **YES** → Loosen the others from the old software first, and then replace it part by part: [[Replacement in Steps]]
                                        - **NO** → Nothing depends on old software, so you can start or switch in one go: —
                    - **NO** →
                        - **q4. Is this task what makes you better than others, or something that only you have to do?** `sourcing.special_to_us`
                            - **YES** →
                                - **q5. Do you have the people and the money to maintain your own software for years?** `sourcing.can_maintain`
                                    - **YES** → Have it made, and keep a team for it: [[Custom Software]]
                                        - then:
                                            - **q10. Do other systems, teams or releases depend on old software that this replaces?** `sourcing.others_depend`
                                                - **YES** → Loosen the others from the old software first, and then replace it part by part: [[Replacement in Steps]]
                                                - **NO** → Nothing depends on old software, so you can start or switch in one go: —
                                    - **NO** → Have a supplier build and maintain it, and keep the program and the data in your own hands. If that cannot be arranged, make the need smaller first: [[Custom Software]]
                                        - then:
                                            - **q10. Do other systems, teams or releases depend on old software that this replaces?** `sourcing.others_depend`
                                                - **YES** → Loosen the others from the old software first, and then replace it part by part: [[Replacement in Steps]]
                                                - **NO** → Nothing depends on old software, so you can start or switch in one go: —
                            - **NO** → Look again at what is really needed, and adapt your way of working to a product: [[Ready-Made Software]]; **avoid** [[Product Rebuilt to Fit]]
                                - then:
                                    - **q10. Do other systems, teams or releases depend on old software that this replaces?** `sourcing.others_depend`
                                        - **YES** → Loosen the others from the old software first, and then replace it part by part: [[Replacement in Steps]]
                                        - **NO** → Nothing depends on old software, so you can start or switch in one go: —
<!-- END GENERATED -->

## Outcomes

Each leaf above names the knowledge objects to evaluate, or the anti-pattern to avoid. The tree recommends options; the decision itself is recorded as an architecture decision.

## Assumptions

- The need is known: what people must be able to do, and how many of them there are.
- "Most of what is needed" is judged by users in a test, not by the brochure.
- Whether a small change solves it (Q9) is also shown by a trial, and not by people who made, chose or sell one of the options.

## Limitations

- The tree asks first about improving what you have, on purpose: a replacement costs more than its price. It leaves that path as soon as the software has no future, or a small change is not enough.
- Says nothing about which product or supplier to take, or about running it yourself or in the cloud.
- Price is not a question here, because it rarely decides alone. Compare the costs of the whole life before you sign.
- A task that is special today can be common in a few years. Ask the question again at each large change.
