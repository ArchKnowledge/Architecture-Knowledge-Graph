# Architecture Knowledge Graph

**Free help with choices about data, systems and architecture.** Answer a few questions about your situation, and get options with the reasons, the downsides and the sources.

### [Open the website](https://archknowledge.github.io) · [Start with a question](https://archknowledge.github.io/decide.html) · [Search](https://archknowledge.github.io/search.html)

> **Early preview: everything is a draft.** The texts were written with AI assistance. One person, the owner of this project, has given every topic a first review, mostly from a short description. Nothing is approved. Use it for ideas and discussion, not as an authority. [How far can you trust it?](#how-far-can-you-trust-it)

## Questions it helps with

- [Should we buy new software, build it, or improve what we have?](https://archknowledge.github.io/decide/da-adr-0027.html)
- [Do we renew our old systems first, or build new things?](https://archknowledge.github.io/decide/da-adr-0048.html)
- [Which kind of database do we need?](https://archknowledge.github.io/decide/da-adr-0023.html)
- [How do we get data from one system to another?](https://archknowledge.github.io/decide/da-adr-0007.html)
- [Who makes the rules for our data?](https://archknowledge.github.io/decide/da-adr-0047.html)
- [How does an AI assistant give right answers about our own data?](https://archknowledge.github.io/decide/da-adr-0019.html)

[See all questions](https://archknowledge.github.io/decide.html). It is made for architects, people who work on data governance, and developers. You do not need to know the technical terms to begin.

## What you can do with it

| You want to | Go to |
|---|---|
| Get help with a choice, or look something up | [The website](https://archknowledge.github.io), nothing to install |
| Ask your questions through an AI assistant | [Connect your assistant](docs/AI-ASSISTANT.md) |
| Check your own systems and data against a few rules | [Check your architecture](docs/CHECK-YOUR-ARCHITECTURE.md) |
| Run it on your own computer, or browse it in Obsidian | [The command line](docs/COMMAND-LINE.md) |
| Use the data in your own program | [The files for programs](docs/AI-ASSISTANT.md#for-programs) |
| Say what is wrong or missing | [Contribute](#contribute) |
| Approve a topic | [The two steps](docs/APPROVE.md) |

## How it works

Each piece of knowledge is one text file: a pattern, a decision, a principle, a common mistake. A file has a fixed ID, says how sure it is, and links to the others by name. An example, shortened:

```yaml
id: DA-PAT-0001                      # never changes
type: pattern
title: Bitemporal Data Model
status: proposed                     # a draft; nobody has approved it
confidence: high                     # how sure the text is
sources:
  - "Kulkarni & Michels, Temporal features in SQL:2011, 2012, ..."
alternative-to:                      # links to other pieces
  - "[[System-Versioned History Table]]"
```

Because the questions and scores are data too, a program can follow them and show **why** it advises something. Every change is checked automatically before it is added.

<details>
<summary>What is in it, in numbers</summary>

<!-- BEGIN GENERATED -->
| Type | Objects |
|---|---|
| pattern | 153 |
| concept | 53 |
| decision | 49 |
| technology | 41 |
| decision-tree | 36 |
| scoring-model | 36 |
| anti-pattern | 29 |
| role | 15 |
| method | 12 |
| standard | 11 |
| assessment-criterion | 10 |
| principle | 10 |
| control | 8 |
| governance | 8 |
| architecture-rule | 6 |
| example | 6 |
| reference-architecture | 5 |
| template | 5 |
| assessment | 3 |
| governance-rule | 3 |
| capability | 2 |
| process | 2 |
| recommendation-rule | 2 |
| framework | 1 |
| requirement | 1 |

**507 knowledge objects · 1278 typed relationships · 59 relationship types · 25 domains · 76 validation rules.** Lifecycle: 506 proposed, 1 validated.
<!-- END GENERATED -->

</details>

## How far can you trust it?

Every page on the website shows its status, its sources and whether a person has reviewed it.

- **Sources are never made up.** When there is none, the page says so. An AI assistant checked most of the sources.
- **People approve, AI does not.** AI may draft a text. It counts as approved only when a record shows who decided that, for that exact version. So far, nothing is approved.
- **Many scores are a judgement, not a measurement.** Use the reasons more than the totals.

More about this: [the rules for sources](00-system/governance/source-policy.md), [how approval works](https://archknowledge.github.io/governance.html) and [what still needs a review](https://archknowledge.github.io/review.html).

## Where it is heading

The goal is a system that answers architecture questions with reasons and sources, for people and for AI assistants.

| Step | State |
|---|---|
| 1. Knowledge graph: the pieces and their links | Finished |
| 2. Trusted knowledge: sources, reviews and approval | **Now** |
| 3. Decision machine: from your situation to options with reasons | Early version |
| 4. MCP server: the same for AI assistants | Early version |
| 5. Automation: checks on real architectures | First trials |

See the [roadmap](https://archknowledge.github.io/roadmap.html), the [design](00-system/PLATFORM-EVOLUTION.md) and the [open work](https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues).

## Contribute

You can help without writing any code:

- **Ask a question** that it cannot answer yet.
- **Review a page** in your own field, and say what is wrong or missing. The [review pages](https://archknowledge.github.io/review.html) guide you.
- **Suggest a better source**, or point out two pages that contradict each other.

[Open an issue](https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/new/choose), or use the [feedback form](https://tally.so/r/0QN1YP) if you have no GitHub account. To change something yourself, read [`CONTRIBUTING.md`](CONTRIBUTING.md). Please follow the [Code of Conduct](CODE_OF_CONDUCT.md), and report security problems as described in [`SECURITY.md`](SECURITY.md).

## Find your way in this repository

| Folder | What is in it |
|---|---|
| `01-foundations/` to `24-standards-regulations/` | The knowledge, by subject |
| `25-decision-intelligence/` | The questions, decision trees and score tables |
| `docs/` | The manuals: AI assistant, architecture check, approval and command line |
| `00-system/` | The rules for the knowledge, and the programs; see [its own README](00-system/README.md) |
| `website/` | The program that makes the website |

There are two more repositories: [`archknowledge.github.io`](https://github.com/ArchKnowledge/archknowledge.github.io) holds the finished website, and [`.github`](https://github.com/ArchKnowledge/.github) publishes it and holds the page of the organisation.

## Licence and privacy

- **Texts:** [CC BY 4.0](LICENSE). Share and adapt them, also commercially, if you give credit.
- **Code:** [Apache 2.0](LICENSE-CODE).
- **Privacy:** [`PRIVACY.md`](PRIVACY.md) says what the website and the form do with your data.

[`LICENSING.md`](LICENSING.md) explains which licence applies to which file. The content is general information, not professional advice.
