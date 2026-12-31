---
id: DA-EXA-0002
type: example
title: Growing Web Shop Example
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
summary: Fictitious worked example of a web shop with one team that keeps its architecture simple while it grows, in five decisions.
consumes:
- '[[Select One Application or Separate Services]]'
- '[[Select Data Store]]'
- '[[Select Identifier Strategy]]'
- '[[Select Interaction Style Between Systems]]'
- '[[Select Vector Search Placement]]'
steps:
- decision: '[[Select One Application or Separate Services]]'
  situation: "There is one team, and no part needs anything special."
  facts: {division.teams_wait: false, division.part_differs: false}
  advice: [One Application with Modules]
- decision: '[[Select Data Store]]'
  situation: "Orders, customers and products are records. Nobody has tested whether a normal database is too slow."
  facts: {datastore.large_files: false, datastore.measurements: false, modeling.for_analysis: false, datastore.proven_shortfall: false, datastore.one_simple_list: false}
  advice: [Relational Database]
- decision: '[[Select Identifier Strategy]]'
  situation: "Orders are also made at a market without a connection. Customers see the order number in a web address, and read it out on the phone."
  facts: {identifier.recognised_code: false, identifier.several_places: true, identifier.seen_outside: true, identifier.typed_by_people: true}
  advice: [Time-Ordered UUID, Separate Public Identifier, Check Digit]
- decision: '[[Select Interaction Style Between Systems]]'
  situation: "After an order, both the warehouse and the bookkeeping have to act. The customer does not have to wait for that. No saved order may be missed."
  facts: {interaction.result_needed: false, interaction.outside_receiver: false, interaction.several_receivers: true, interaction.saves_and_sends: true}
  advice: [Event-Driven Integration, Transactional Outbox]
- decision: '[[Select Vector Search Placement]]'
  situation: "Customers search for products. The team has not tested how often search on words fails."
  facts: {vector.words_miss_too_much: false}
  advice: [Search Index]
---

# Growing Web Shop Example

## Context

**Fictitious.** A web shop for garden furniture has one team of five people. It grows fast, and also sells at markets, where the connection is often bad. The team has read a lot about microservices, special databases and AI search, and wonders what it needs. No real organisation, data or outcome is described.

## Illustration

Each step takes one decision. The answers come from the situation, and the advice from the decision tree. A test runs every step again after each change of this knowledge base.

<!-- BEGIN GENERATED -->
1. **[[Select One Application or Separate Services]]**. There is one team, and no part needs anything special.
    - Do several teams regularly wait for each other to release their work? **No**
    - Does one part need something very different from the rest, such as much more load or stricter security? **No**
    - Advice: [[One Application with Modules]]
2. **[[Select Data Store]]**. Orders, customers and products are records. Nobody has tested whether a normal database is too slow.
    - Is this about large files, such as photos, scans or videos? **No**
    - Is this about a steady stream of measurements with a time, such as from sensors? **No**
    - Is the model mainly for reports and analysis? **No**
    - Is there proof, such as a test with realistic data, that a relational database is not enough for this? **No**
    - Is it one simple list of at most a few thousand lines, which a few people change and no other system needs? **No**
    - Advice: [[Relational Database]]
3. **[[Select Identifier Strategy]]**. Orders are also made at a market without a connection. Customers see the order number in a web address, and read it out on the phone.
    - Does a recognised body already give every item a code that never changes and is never reused, such as a country code? **No**
    - Are records created in several places that cannot ask one database for a number, such as offline apps or several systems? **Yes**
    - Will people outside the organisation see the identifier, for example in a web address? **Yes**
    - Do people type the number or read it out, for example on the phone? **Yes**
    - Advice: [[Time-Ordered UUID]], [[Separate Public Identifier]], [[Check Digit]]
4. **[[Select Interaction Style Between Systems]]**. After an order, both the warehouse and the bookkeeping have to act. The customer does not have to wait for that. No saved order may be missed.
    - Does the sender need the result before the process can go on? **No**
    - Is the receiver another organisation, connected over the internet? **No**
    - Must several systems react to the same message, now or later? **Yes**
    - Does the sender also save something itself, and must that never disagree with the message? **Yes**
    - Advice: [[Event-Driven Integration]], [[Transactional Outbox]]
5. **[[Select Vector Search Placement]]**. Customers search for products. The team has not tested how often search on words fails.
    - Did a test with real questions show that search on words misses too much, or are you searching pictures or sound? **No**
    - Advice: [[Search Index]]
<!-- END GENERATED -->

## Lessons

- Three of the five answers are simply the most ordinary option. The team saves its time for the shop itself.
- The market is the exception: working without a connection asks for another kind of number. One special need does not make the rest special.
- Two answers rest on "nobody has tested it". A test can change them later, so write down when to look again.
