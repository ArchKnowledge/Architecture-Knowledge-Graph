# Architecture Knowledge Graph

**Architecture knowledge you can read, query and check: concepts, patterns, principles, decisions, standards and controls for data, information and enterprise architecture, stored as connected objects instead of documents.**

[Website](https://archknowledge.github.io) · [Contribute](CONTRIBUTING.md) · [Open work](https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues) · [Licences](LICENSING.md) · [Privacy](PRIVACY.md)

> **Early preview: everything is a draft.** The knowledge was written with AI assistance. One person, the owner of this project, has given every topic a first review, mostly from a short description and a link, and nothing is approved. The sources were mostly checked by an AI assistant. The [website](https://archknowledge.github.io) shows the current numbers. Use it for ideas and discussion, not as an authority. Every object shows its own status, confidence and sources.

## What it is for

Architecture knowledge is usually spread over documents, diagrams, standards and people's heads. Here, each piece of knowledge is one Markdown file with a fixed ID, structured metadata and typed links to other pieces. That makes it possible to:

- **Read and explore it** on the [website](https://archknowledge.github.io), where you can also answer the questions of a decision, or as an [Obsidian](https://obsidian.md) vault.
- **Ask it questions.** Decision trees, scoring models and rules are data, so a program can walk through them and give its reasons.
- **See how far to trust it.** Status, authority, confidence, sources and approvals are recorded per object.
- **Check it automatically.** Every pull request is validated against the rules of the metamodel.

It is meant for data, information and enterprise architects, data governance professionals, and developers who want structured architecture knowledge.

## Try it

You need Python 3.11 (the version the checks run on) or later.

```bash
git clone https://github.com/ArchKnowledge/Architecture-Knowledge-Graph.git
cd Architecture-Knowledge-Graph
pip install pyyaml
python 00-system/validation/dakb.py advise "Select Historical Data Strategy" \
  --fact history.required=yes --fact history.retroactive_corrections=yes --fact history.reproducibility_required=yes
```

You name a decision and describe your situation: history is needed, corrections can apply to the past and old reports must be reproducible. It answers with ranked options, the reasons and how far to trust them (shortened here):

```text
ADVICE
  Bitemporal history (transaction time may be realized by system versioning)
    1. Bitemporal Data Model [DA-PAT-0001, pattern, proposed]
       because:  Database History Pattern Decision Tree [DA-DTR-0001]; Retroactive Corrections Call for Bitemporal History [DA-RRL-0001]; Historical Requirements Are Explicit [DA-PRI-0010]
       trust:    medium confidence, not reviewed yet, 2 sources
       downside: Complex writes (period splitting) and queries.
```

Leave a fact out and it asks the next question. Answer `unknown` and it goes on: it shows under which answers each option holds, and which open question is most worth finding out. Under `WOULD CHANGE WITH ANOTHER ANSWER` you see which of your answers decide the outcome, and what the advice would be otherwise. If the parts of the knowledge base disagree, the answer says so under `DISAGREEMENT`. Under `GOOD TO KNOW` it says whether a person has reviewed the knowledge behind it.

More commands:

```bash
D="python 00-system/validation/dakb.py"
$D decide "Database History Pattern Decision Tree" --fact history.required=true   # walk a decision tree; asks the next question
$D recommend --fact integration.cross_team=true                                   # recommendation rules that apply to these facts
$D catalogue                                                                      # which decisions are covered, and which come next
$D scenarios --base origin/main                                                   # test the advice; show what your change does to it
$D links                                                                          # do the sources on the web still exist?
$D suspects                                                                       # what may be outdated or contradictory
$D review-sheet "Bitemporal Data Model" --out ../sheet.md                          # one page with which an expert can judge an object
$D questions                                                                      # measure whether search finds what a question needs
$D score "History Strategy Scoring Model" --weight retroactive=5                  # weighted comparison of options
$D export                                                                        # JSON, CSV and RDF in build/
$D check                                                                         # everything CI checks (needs: pip install markdown)
python website/build.py --serve                                                  # the website on http://localhost:8000
```

Add `--adr "../my-project/Keep Claims History.md"` to `advise` to get a draft decision record: your situation, the options with their downsides, the reasons and the version of the graph. The decision and who takes it are left for you to fill in. Keep records about your own organisation out of this repository, because it is public.

`advise`, `decide`, `score` and `recommend` accept `--json` for a structured result. To browse in Obsidian, open the folder as a vault and start at *Knowledge Graph Home*.

### Ask it from an AI assistant

A first version of the MCP server lets an assistant that supports the [Model Context Protocol](https://modelcontextprotocol.io) search the graph, read objects, get the same advice and [check your own architecture](#check-your-own-architecture). It runs on your own computer and cannot change the graph.

1. Install it, in the folder you cloned:

   ```bash
   python3 -m venv .venv                                                     # Windows: py -m venv .venv
   .venv/bin/pip install -r 00-system/validation/requirements-mcp.txt        # Windows: .venv\Scripts\pip
   ```

2. Connect your assistant.

   **Claude Code**, for all your projects:

   ```bash
   claude mcp add --scope user architecture-knowledge -- "$PWD/.venv/bin/python" "$PWD/00-system/validation/mcp_server.py"
   ```

   In PowerShell on Windows, use `"$PWD\.venv\Scripts\python.exe"`. Then start `claude` and type `/mcp`: the list should show `architecture-knowledge` as connected.

   **Claude Desktop and most other assistants** read a JSON settings file. This shows what to put in it, with the paths on your computer:

   ```bash
   .venv/bin/python 00-system/validation/mcp_server.py --settings
   ```

   In Claude Desktop, open that file with *Settings → Developer → Edit Config*. If it already has `mcpServers`, add only the `architecture-knowledge` part. Then quit Claude Desktop completely and start it again.

3. Ask, for example, *"Do we need bitemporal history?"* The assistant should ask you for the missing facts, and name the objects behind its answer. Restart the assistant after updating the repository with `git pull`: the server reads the graph once, when it starts. Each answer names the `graph_version` it rests on. What can go wrong, and what is done about it, is in the [threat model](00-system/MCP-THREAT-MODEL.md).

**Does your assistant guess?** Give it the sheet of this test in a new conversation, without access to this repository, and score its answers. "Guessed" and "wrong" are the results to worry about.

```bash
python 00-system/validation/dakb.py assistant-test --out sheet.md
python 00-system/validation/dakb.py assistant-test --answers answers.json
```

**Optional: search by meaning.** Search looks at words, so it can miss a question that uses other words than the graph. A small language model helps: it raised the questions to explain something from 48 to 55 right, out of 63. Install it once (23 MB, plus about 130 MB of libraries) and restart the assistant. The model runs on your computer and sends nothing anywhere.

```bash
.venv/bin/pip install -r 00-system/validation/requirements-embeddings.txt
.venv/bin/python 00-system/validation/embeddings.py
```

**For programs:** the website serves the graph as [`api/graph.json`](https://archknowledge.github.io/api/graph.json), one JSON file per object, [`api/review.json`](https://archknowledge.github.io/api/review.json) with what needs a review or a check, and [`llms.txt`](https://archknowledge.github.io/llms.txt). Check `status` and `authority` before relying on an object.

## What is in it

<details>
<summary>Number of objects per type</summary>

<!-- BEGIN GENERATED -->
| Type | Objects |
|---|---|
| pattern | 144 |
| concept | 46 |
| decision | 46 |
| technology | 41 |
| decision-tree | 33 |
| scoring-model | 33 |
| anti-pattern | 27 |
| role | 15 |
| standard | 11 |
| assessment-criterion | 10 |
| method | 10 |
| principle | 10 |
| control | 8 |
| governance | 8 |
| architecture-rule | 6 |
| example | 6 |
| reference-architecture | 4 |
| template | 4 |
| assessment | 3 |
| governance-rule | 3 |
| capability | 2 |
| recommendation-rule | 2 |
| framework | 1 |
| process | 1 |
| requirement | 1 |

**475 knowledge objects · 1212 typed relationships · 59 relationship types · 25 domains · 76 validation rules.** Lifecycle: 475 proposed.
<!-- END GENERATED -->

</details>

An object looks like this (shortened):

```yaml
id: DA-PAT-0001                 # never changes
type: pattern
title: Bitemporal Data Model
domain: Data Modeling
status: proposed                # where it is in the lifecycle
authority: unreviewed           # who stands behind it
confidence: high
sources: []                     # empty until a source is verified; never invented
realizes: ["[[Temporal Data Management]]"]        # typed relationships form the graph
alternative-to: ["[[System-Versioned History Table]]"]
```

The text below the metadata explains the object to people. All fields are defined in [`metadata-schema.yaml`](00-system/metadata/metadata-schema.yaml), and all relationship types in [`relationship-types.yaml`](00-system/relationships/relationship-types.yaml).

## How knowledge becomes trusted

`proposed → under-review → validated → approved → published → implemented → deprecated → retired`

- **People approve, AI does not.** AI assistance may draft and link objects, up to the status `proposed`.
- **Approval is a record, not a field.** An object counts as approved only when a governance record shows who decided what, for that exact version. The validator rejects an approved object without one.
- **Several views are needed.** Depending on the object, separate decisions are required on meaning, information model, data architecture and technical form.

Details: [`00-system/governance/`](00-system/governance/) and the [governance page](https://archknowledge.github.io/governance.html).

## Check your own architecture

Early version, tried on a fictitious example and on eight short descriptions of small projects. Describe your systems, sets of data and flows in one small file, and check it against four rules: one owner, one source, every copy comes from the source, and personal data only in approved systems.

```bash
python 00-system/validation/dakb.py conformance 23-examples/architecture-check/web-shop.yaml
```

Copy the example to a place outside this repository to describe your own. The command reads the file on your computer, and stores or sends nothing. You can also describe your architecture to [an AI assistant with the MCP server](#ask-it-from-an-ai-assistant): it runs the same check, and asks for what you did not mention. What you type then goes to the supplier of your assistant. See the [worked example](https://archknowledge.github.io/knowledge/da-exa-0005.html) for the answer it gives.

Three optional answers keep the list of findings short: `owner` at the top of the file when one person or role owns everything, `separate_sources: true` when each source holds its own part, and `supplied_by` for systems that only supply the source.

**Check it on every pull request.** Keep the description in a repository of your own on GitHub, and add this file there as `.github/workflows/architecture.yml`:

```yaml
name: architecture
on:
  pull_request:
    paths: [architecture.yaml]
permissions:
  contents: read   # the check only reads
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v5
      - uses: ArchKnowledge/Architecture-Knowledge-Graph/.github/actions/check-architecture@COMMIT
        with:
          architecture: architecture.yaml
          fail-on-violation: "false"   # "new" stops a pull request that adds a problem; "true" stops it for older problems too
```

Replace `COMMIT` by the full ID of the [latest commit](https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/commits/main). The rules are drafts and can change; with a fixed commit they change only when you choose a newer one. The check then runs on the computers of GitHub, where your repository already is, and sends nothing elsewhere. In a public repository, everybody can read the description and the findings.

The pull request shows only the findings that it adds, each on the line where you can repair it. The summary of the job also lists what was already there and what is no longer found. A finding that you rename or change counts as new, and so does everything when there is no earlier version. Start with warnings. When the findings have been right for a while, choose `"new"`: it stops new problems, and nobody has to repair all the old ones first.

On your own computer, `--since main` makes the same comparison, if the description is in a git repository.

**Before you change data that others use:** `dakb.py impact` says which changes break something, which ones a person must judge, and which systems get the data. An existing open-source tool compares the two versions. See the [worked example](https://archknowledge.github.io/knowledge/da-exa-0006.html).

## Where it is heading: a decision machine

```text
Knowledge graph  →  Trusted knowledge  →  Decision machine  →  MCP server  →  Architecture automation
objects, relations   sources, review       facts → options      questions       checks on real
and validation       and approval          with reasons         answered        architectures
```

The knowledge graph, the first phase, is finished. The project is now in the second phase, trusted knowledge: checking sources and getting the first reviews by people. There are already early versions of the decision machine and the MCP server. The goal is a system that answers architecture questions with reasons and sources, for people on the website and for AI assistants. See the [design](00-system/PLATFORM-EVOLUTION.md), the [roadmap](https://archknowledge.github.io/roadmap.html) and the [issues](https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues).

## Contribute

The most useful help right now:

- **Add a verified source** to an object that has none ([#16](https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/16)).
- **Review a draft** in your own field and say what is wrong or missing.
- **Point out a contradiction** or an unclear definition.

You can [open an issue](https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/new/choose), or use the [feedback form](https://tally.so/r/0QN1YP) if you have no GitHub account. To change something yourself, read [`CONTRIBUTING.md`](CONTRIBUTING.md) and open a pull request. Please follow the [Code of Conduct](CODE_OF_CONDUCT.md), and report security problems as described in [`SECURITY.md`](SECURITY.md).

## Repository structure

```text
├── README · LICENSING · PRIVACY · CONTRIBUTING · CODE_OF_CONDUCT · SECURITY · CITATION.cff · CLAUDE.md · Knowledge Graph Home.md
├── .github/            workflows (ci, governance-check, publish-site), pull request and issue templates, CODEOWNERS
├── 00-system/          the metamodel and engines
│   ├── metadata/       canonical metadata schema (mandatory / optional / conditional fields, allowed values, rules)
│   ├── schemas/        type schemas (YAML) + generated JSON Schemas (schemas/json/)
│   ├── ontology/       generated OWL/RDFS ontology + SKOS schemes, JSON-LD context
│   ├── taxonomy/       domains, object types, layers, epistemic status, decision facts
│   ├── relationships/  controlled relationship vocabulary: inverses, direction rules, acyclic types
│   ├── terminology/    preferred and forbidden terms
│   ├── governance/     lifecycle, roles, decision-rights, approval-rules, review-process, records/, branching strategy
│   ├── validation/     dakb.py + governance, decision and rules engines, MCP server, generators, report, tests
│   ├── templates/      generated authoring templates (one per type) + governance record template
│   ├── roadmap.yaml    phases, rendered on the website
│   └── PLATFORM-EVOLUTION.md   from knowledge graph to decision machine and MCP server
├── 01-foundations/ … 24-standards-regulations/   knowledge by domain
├── 25-decision-intelligence/   decision trees, frameworks, scoring models, assessment models, recommendation and architecture rules
└── website/            static site generated from the graph (pages, static JSON API, llms.txt)
```

The organisation has two more repositories: [`archknowledge.github.io`](https://github.com/ArchKnowledge/archknowledge.github.io) holds the generated website, and [`.github`](https://github.com/ArchKnowledge/.github) holds the deployment workflow and the organisation profile. How the metamodel and engines work is described in [`00-system/README.md`](00-system/README.md).

## Licence

- **Knowledge and documentation:** [CC BY 4.0](LICENSE). Share and adapt it, also commercially, if you give credit.
- **Code:** [Apache 2.0](LICENSE-CODE).

[`LICENSING.md`](LICENSING.md) says which files fall under which licence and how to give credit. Referenced standards belong to their issuing organisations. The content is general information, not professional advice.
