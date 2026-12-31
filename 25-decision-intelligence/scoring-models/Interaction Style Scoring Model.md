---
id: DA-SCM-0016
type: scoring-model
title: Interaction Style Scoring Model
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
summary: Comparison of interaction styles on knowing the result, going on without the receiver, adding receivers, and ease of building and following.
scoring_model:
  scale:
    min: 1
    max: 5
  criteria:
  - id: certainty
    name: The sender soon knows the result
    weight: 1
  - id: independence
    name: The sender goes on when the receiver is down
    weight: 1
  - id: receivers
    name: Easy to add receivers
    weight: 1
  - id: ease
    name: Easy to build
    weight: 1
  - id: overview
    name: Easy to follow and to find errors
    weight: 1
  options:
  - option: '[[Request and Response]]'
    scores:
      certainty: 5
      independence: 1
      receivers: 1
      ease: 5
      overview: 4
    because:
      certainty: "The answer comes in the same call."
      independence: "Without the receiver, the sender stops."
      receivers: "Each receiver needs its own call."
      ease: "Every team knows it."
      overview: "One call, one answer, one error message."
  - option: '[[Asynchronous Request and Reply]]'
    scores:
      certainty: 4
      independence: 3
      receivers: 1
      ease: 3
      overview: 3
    because:
      certainty: "The result comes later, but the sender can see the progress."
      independence: "The receiver must be there for the confirmation, but not during the work."
      receivers: "Made for one sender and one receiver."
      ease: "Progress, results and cleaning up have to be built."
      overview: "The number connects request and result."
  - option: '[[Message Queue]]'
    scores:
      certainty: 1
      independence: 5
      receivers: 2
      ease: 3
      overview: 3
    because:
      certainty: "The sender only knows that the message was saved."
      independence: "The queue keeps the message until the receiver is back."
      receivers: "Each message goes to one receiver."
      ease: "Needs a queue, and receivers that can handle repeats."
      overview: "The length of the queue and the failed messages show problems."
  - option: '[[Event-Driven Integration]]'
    scores:
      certainty: 1
      independence: 5
      receivers: 5
      ease: 2
      overview: 2
    because:
      certainty: "The publisher does not know who reacts."
      independence: "The channel keeps the events."
      receivers: "A new receiver subscribes, and the publisher changes nothing."
      ease: "Needs a channel, agreements on content, and receivers that can handle repeats and another order."
      overview: "No system knows the whole process."
  - option: '[[Webhook]]'
    scores:
      certainty: 2
      independence: 4
      receivers: 3
      ease: 3
      overview: 3
    because:
      certainty: "The sender knows only that the message arrived."
      independence: "The sender tries again later, but not without end."
      receivers: "One more address, one more call."
      ease: "Ordinary web techniques, but signatures and new attempts are needed."
      overview: "The sender sees which calls failed, the receiver does not see what it missed."
  - option: '[[Work List in the Database]]'
    only_when:
    - fact: interaction.table_is_enough
      equals: true
    scores:
      certainty: 1
      independence: 4
      receivers: 1
      ease: 4
      overview: 4
    because:
      certainty: "The sender only knows that the work was saved."
      independence: "The work waits until the program is back, but without the database both stop."
      receivers: "Made for one receiver that uses the same database."
      ease: "One table and a small program."
      overview: "One question shows what is waiting and what failed."
assesses:
- '[[Request and Response]]'
- '[[Asynchronous Request and Reply]]'
- '[[Message Queue]]'
- '[[Event-Driven Integration]]'
- '[[Webhook]]'
- '[[Work List in the Database]]'
supports:
- '[[Select Interaction Style Between Systems]]'
part-of:
- '[[Architecture Decision Framework]]'
---

# Interaction Style Scoring Model

## Purpose

Make the trade-offs between ways in which systems interact explicit. The [[Interaction Style Decision Tree]] chooses for a situation; this model shows what each option costs and gains in general.

## Criteria

<!-- BEGIN GENERATED -->
| Option | The sender soon knows the result (w1) | The sender goes on when the receiver is down (w1) | Easy to add receivers (w1) | Easy to build (w1) | Easy to follow and to find errors (w1) | Weighted |
|---|---|---|---|---|---|---|
| [[Request and Response]] | 5 | 1 | 1 | 5 | 4 | 64.0% |
| [[Asynchronous Request and Reply]] | 4 | 3 | 1 | 3 | 3 | 56.0% |
| [[Message Queue]] | 1 | 5 | 2 | 3 | 3 | 56.0% |
| [[Event-Driven Integration]] | 1 | 5 | 5 | 2 | 2 | 60.0% |
| [[Webhook]] | 2 | 4 | 3 | 3 | 3 | 60.0% |
| [[Work List in the Database]] | 1 | 4 | 1 | 4 | 4 | 56.0% |

Why these scores:

- **[[Request and Response]]**
    - The sender soon knows the result, 5: The answer comes in the same call.
    - The sender goes on when the receiver is down, 1: Without the receiver, the sender stops.
    - Easy to add receivers, 1: Each receiver needs its own call.
    - Easy to build, 5: Every team knows it.
    - Easy to follow and to find errors, 4: One call, one answer, one error message.
- **[[Asynchronous Request and Reply]]**
    - The sender soon knows the result, 4: The result comes later, but the sender can see the progress.
    - The sender goes on when the receiver is down, 3: The receiver must be there for the confirmation, but not during the work.
    - Easy to add receivers, 1: Made for one sender and one receiver.
    - Easy to build, 3: Progress, results and cleaning up have to be built.
    - Easy to follow and to find errors, 3: The number connects request and result.
- **[[Message Queue]]**
    - The sender soon knows the result, 1: The sender only knows that the message was saved.
    - The sender goes on when the receiver is down, 5: The queue keeps the message until the receiver is back.
    - Easy to add receivers, 2: Each message goes to one receiver.
    - Easy to build, 3: Needs a queue, and receivers that can handle repeats.
    - Easy to follow and to find errors, 3: The length of the queue and the failed messages show problems.
- **[[Event-Driven Integration]]**
    - The sender soon knows the result, 1: The publisher does not know who reacts.
    - The sender goes on when the receiver is down, 5: The channel keeps the events.
    - Easy to add receivers, 5: A new receiver subscribes, and the publisher changes nothing.
    - Easy to build, 2: Needs a channel, agreements on content, and receivers that can handle repeats and another order.
    - Easy to follow and to find errors, 2: No system knows the whole process.
- **[[Webhook]]**
    - The sender soon knows the result, 2: The sender knows only that the message arrived.
    - The sender goes on when the receiver is down, 4: The sender tries again later, but not without end.
    - Easy to add receivers, 3: One more address, one more call.
    - Easy to build, 3: Ordinary web techniques, but signatures and new attempts are needed.
    - Easy to follow and to find errors, 3: The sender sees which calls failed, the receiver does not see what it missed.
- **[[Work List in the Database]]**
    - The sender soon knows the result, 1: The sender only knows that the work was saved.
    - The sender goes on when the receiver is down, 4: The work waits until the program is back, but without the database both stop.
    - Easy to add receivers, 1: Made for one receiver that uses the same database.
    - Easy to build, 4: One table and a small program.
    - Easy to follow and to find errors, 4: One question shows what is waiting and what failed.

Only in some situations:

- **[[Work List in the Database]]** takes part only when: Do the sender and the receiver use the same database, and is it at most a few messages per second? → yes

Named by the decision tree, without a score here: [[Idempotent Receiver]], [[Polling for Changes]], [[Transactional Outbox]].

Scale 1–5. Weighted score = Σ(weight × score) / (Σ weights × max).
<!-- END GENERATED -->

## Options

Every score is a judgement on a scale of 1 to 5, with its reason. The scores were drafted with AI assistance from the texts of the options. A review by a person, if there is one, is listed under `evidence`.

## How to Use

All weights start at 1, because the situation decides what matters. Set your own, for example:

`python 00-system/validation/dakb.py score "Interaction Style Scoring Model" --weight certainty=3`

Use the reasons in the discussion rather than the totals, and record the chosen weights in the architecture decision.

## Limitations

Scores are not measurements. An option with a high total can still fail a requirement that the tree asks about.
