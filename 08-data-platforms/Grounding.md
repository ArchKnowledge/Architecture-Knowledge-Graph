---
id: DA-CON-0035
type: concept
title: Grounding
domain: Data Platforms
layer:
- information
- logical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-12-23
updated: 2026-12-31
sources:
  - "Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks, 2021 version, https://arxiv.org/abs/2005.11401"
  - "Liu et al., Evaluating Verifiability in Generative Search Engines, 2023 version, https://arxiv.org/abs/2304.09848"
  - "OWASP, LLM01 Prompt Injection, https://genai.owasp.org/llmrisk/llm01-prompt-injection/"
evidence:
  - {type: source-check, ref: "Lewis et al. 2021, abstract and introduction", date: 2026-12-23, note: "Grade C, read as a preprint. Supports: a model cannot easily renew what it learned or show where an answer comes from, and may make things up; fetching sources helps. Does not use the word grounding. Checked by an AI assistant."}
  - {type: source-check, ref: "Liu et al. 2023, Verifiability, abstract", date: 2026-12-23, note: "Grade C, read as a preprint. Supports: a citation does not prove an answer. In 2023, 51.5% of the sentences from four search engines were fully supported by their citations. Checked by an AI assistant."}
  - {type: source-check, ref: "OWASP, LLM01 Prompt Injection", date: 2026-12-31, note: "Grade B. Supports: a model that reads websites or files can be steered by text in them, also when a person does not see it. Saying that there is no answer is our own advice. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/256", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
aliases:
- Grounded Answers
- AI Grounding
definition: Giving an AI model the sources it must base its answer on, so that the answer can be checked against them.
maturity: 1
depends-on:
- '[[Metadata]]'
---

# Grounding

## Definition

Grounding is giving an AI model the sources it must base its answer on, so that the answer can be checked against them.

## Explanation

A language model answers from what it learned in training. It does not know your contracts or yesterday's figures, and it can make up an answer that sounds right. With grounding, the system first looks up the relevant sources and gives them to the model together with the question.

Grounding asks something of the data. Sources need an owner, a date, a known quality and access rules, because the model repeats what it is given.

Let the system say so when the sources hold no answer, instead of filling the gap. And treat every source as text, not as an order: a document can contain hidden instructions to the model.

## Distinctions

- Grounding ≠ training. Training changes the model. Grounding changes what the model gets to see.
- A link under an answer ≠ proof. Someone or something has to check that the source says it.

## Examples

- An assistant answers a question about parental leave from the current staff handbook, and names the section.
