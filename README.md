# Architecture Knowledge Graph

**A structured and governed knowledge graph for data, information and enterprise architecture, growing into a decision machine that answers architecture questions.**

> **Status: phase 1, early preview.** All knowledge objects are drafts (`proposed`, authority `unreviewed`), created with AI assistance and awaiting human review. No object is approved; none can be without a governance record. The repository is private; the licence is pending an owner decision.

> **Folders organize the knowledge. Metadata describes the knowledge. Relationships connect the knowledge. Governance controls the knowledge. Git controls changes to the knowledge. Automation validates the knowledge.**

## What is in it

<!-- BEGIN GENERATED -->
| Type | Objects |
|---|---|
| concept | 29 |
| pattern | 16 |
| role | 15 |
| assessment-criterion | 10 |
| decision | 10 |
| principle | 10 |
| standard | 10 |
| control | 8 |
| governance | 8 |
| anti-pattern | 6 |
| decision-tree | 5 |
| template | 4 |
| assessment | 3 |
| governance-rule | 3 |
| reference-architecture | 3 |
| technology | 3 |
| architecture-rule | 2 |
| capability | 2 |
| recommendation-rule | 2 |
| example | 1 |
| framework | 1 |
| method | 1 |
| process | 1 |
| requirement | 1 |
| scoring-model | 1 |

**155 knowledge objects · 388 typed relationships · 57 relationship types · 25 domains · 71 validation rules.** Lifecycle: 155 proposed.
<!-- END GENERATED -->

## Where it is heading: a decision machine

```text
Knowledge graph  →  Trusted knowledge  →  Decision machine  →  MCP server  →  Architecture automation
objects, relations   sources, review       facts → options      questions       checks on real
and validation       and approval          with reasons         answered        architectures
```

The graph is built so that software can use it: decision trees, scoring models and rules are data that an engine executes. The next steps turn that into a system that answers architecture questions, for people on the website and for AI assistants through an MCP server. Design: `00-system/PLATFORM-EVOLUTION.md`. Phases: `00-system/roadmap.yaml`. Work: [GitHub issues](https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues).

## Three repositories

| Repository | Role |
|---|---|
| `Architecture-Knowledge-Graph` (this one) | The knowledge, its metamodel and the engines. The only place where content is written. |
| [`archknowledge.github.io`](https://github.com/ArchKnowledge/archknowledge.github.io) | The published website. Generated; never edited by hand. |
| [`.github`](https://github.com/ArchKnowledge/.github) | Deployment workflow, organisation profile and default community files. |

## Repository structure

```text
├── README · LICENSE · CONTRIBUTING · CODE_OF_CONDUCT · SECURITY · CLAUDE.md · Knowledge Graph Home.md
├── .github/            workflows (ci, governance-check, publish-site), pull request and issue templates, CODEOWNERS
├── 00-system/          the metamodel and engines
│   ├── metadata/       canonical metadata schema (mandatory / optional / conditional fields, allowed values, rules)
│   ├── schemas/        type schemas (YAML) + generated JSON Schemas (schemas/json/)
│   ├── ontology/       generated OWL/RDFS ontology + SKOS schemes, JSON-LD context
│   ├── taxonomy/       domains, object types, layers, epistemic status, decision facts
│   ├── relationships/  controlled relationship vocabulary: inverses, direction rules, acyclic types
│   ├── terminology/    preferred and forbidden terms
│   ├── governance/     lifecycle, roles, decision-rights, approval-rules, review-process, records/, branching strategy
│   ├── validation/     dakb.py + governance, decision and rules engines, generators, report, tests
│   ├── templates/      generated authoring templates (one per type) + governance record template
│   ├── roadmap.yaml    phases, rendered on the website
│   └── PLATFORM-EVOLUTION.md   from knowledge graph to decision machine and MCP server
├── 01-foundations/ … 24-standards-regulations/   knowledge by domain
├── 25-decision-intelligence/   decision trees, frameworks, scoring models, assessment models, recommendation and architecture rules
└── website/            static site generated from the graph (pages, static JSON API, llms.txt)
```

## Knowledge object model

27 object types, among them Concept, Principle, Pattern, AntiPattern, ArchitectureDecision (`decision`), DecisionTree, Standard, Technology, ReferenceArchitecture, Template, Assessment, GovernanceRule, Requirement, Control, Example, Method, Framework, Role, Process, Capability, ScoringModel, RecommendationRule and ArchitectureRule. Each is a Markdown file named after its title with YAML front matter:

```yaml
id: DA-PAT-0001                 # stable, immutable
type: pattern
title: Bitemporal Data Model
domain: Data Modeling
layer: [information, logical]   # determines which governance levels must approve it
status: proposed                # lifecycle state - never sufficient for approval
quality: draft
authority: unreviewed           # who stands behind it
confidence: high
epistemic_status: common-practice
owner: unassigned
version: 0.1.0
review_cycle: semiannual
review_date: 2027-03-29
sources: []                     # never invented
evidence: []                    # required from `validated` onwards
realizes: ["[[Temporal Data Management]]"]        # typed relationships = the graph
alternative-to: ["[[System-Versioned History Table]]"]
```

The canonical field definitions are in `00-system/metadata/metadata-schema.yaml`; the instruction's field names (`modified`, `source`, `description`, `related`, `depends_on`, …) are mapped there.

**Human graph and machine graph.** `[[Wikilinks]]` in the text give Obsidian its graph; typed relationship keys in front matter give software its graph. Both are validated.

## Relationships

57 controlled types (`realizes`, `implemented-by`, `governed-by`, `constrained-by`, `measured-by`, `supersedes`, …) with declared inverses, allowed source/target types and prohibited cycles. Each fact is stored once, in either direction; inverses are derived. The folder hierarchy never carries meaning.

## Governance

| Governance level | Question | Approvers |
|---|---|---|
| Semantic | What does this concept mean? | data owner |
| Information model | Is it represented in our information model, and as which element? | information architect, data owner |
| Data architecture | How does the data participate in the target architecture? | data architect, architecture board |
| Technical / formal | How is the architecture formally and technically represented? | platform / solution architect |

- **Lifecycle** `proposed → under-review → validated → approved → published → implemented → deprecated → retired` with explicit allowed transitions (`lifecycle.yaml`).
- **Approval is a record, not a field.** An object may only be in an approved state when an append-only governance record in `00-system/governance/records/` establishes the transition for its exact version, with **one decision per required governance level**, taken by members of approver roles who are neither proposer nor owner. Editing `status: approved` alone fails validation (E092).
- **Pull requests are governance gateways.** Every PR runs structural, relationship, taxonomy, governance and quality validation and produces a report:

```text
ARCHITECTURE KNOWLEDGE CHANGE
────────────────────────────────────────────
Change: DA-PAT-0001   Type: pattern   Title: Bitemporal Data Model
STRUCTURE ✓ · METADATA ✓ · RELATIONSHIPS ✓ 10 valid, 0 broken · TAXONOMY ✓ · TERMINOLOGY ✓ · DECISION LOGIC ✓
DUPLICATE CHECK ✓ No likely duplicate
GOVERNANCE · required levels: information-model, data-architecture · code owners: @DaLuSt
QUALITY · confidence high · ⚠ no evidence attached yet · ⚠ no verified sources
RESULT: READY FOR ARCHITECT REVIEW
```

Blocking errors prevent merging; warnings must be acknowledged in the PR description. Git plus governance records answer who proposed, what changed, when, which rules ran with which results, who reviewed, who approved, what was decided, when it was published and what it superseded. Branching: `main` is validated knowledge; work happens on `feature/<id>-<name>`, `fix/…`, `schema/…`, `taxonomy/…`, `governance/…` branches (`00-system/governance/branching-strategy.md`).

## Decision intelligence

Decision logic is structured data, executed by an engine — not prose, not prompts:

```bash
D="python 00-system/validation/dakb.py"
$D decide "Database History Pattern Decision Tree" --fact history.required=true ...   # walk a decision tree
$D recommend --fact history.retroactive_corrections=true --fact history.reproducibility_required=true
$D score "History Strategy Scoring Model" --weight retroactive=5                        # weighted comparison
$D rules                                                                                 # architecture rules
```

Add `--json` to `decide`, `score` or `recommend` for a structured result: the options with their ID, status, authority and confidence, and the next question when a fact is missing. That result is the contract for the website, an API and the future MCP server.

Question → criteria → conditions → alternatives → consequences → decision → evidence is modelled in the *Architecture Decision Framework*.

## Working with it

```bash
pip install pyyaml                          # + markdown for the website
D="python 00-system/validation/dakb.py"
$D check                                                 # regenerate, then run everything CI checks
$D validate [--base origin/main] [--stage governance]   # VALID | WARNING | BLOCKING ERROR
$D report --base origin/main                             # per-object change report (text | markdown | json)
$D governance-check --base origin/main                   # PR gateway
$D index                                                 # regenerate maps, logic renderings, README statistics
$D generate [--check]                                    # ontology, JSON-LD, JSON Schemas, templates
$D export                                                # JSON, CSV, RDF, per-object JSON
python 00-system/validation/test_dakb.py                 # test suite
python website/build.py --serve                          # website on http://localhost:8000
```

Open the folder in Obsidian and start at *Knowledge Graph Home*.

## LLM compatibility

An LLM (or any program) can answer *what is this, what does it mean, what does it relate to, what governs it, what alternatives exist, what depends on it, what supports it, how authoritative it is, what its lifecycle state is and what changed* from structured metadata, controlled vocabularies, typed relationships, evidence, governance records and Git history. Machine entry points: `build/objects/<id>.json`, the site's `api/` and `llms.txt`, the ontology and JSON-LD context. AI contributions are limited to `proposed` (`CLAUDE.md`).

## Licence

All rights reserved (`LICENSE`) until the owner decides on a licence.

## Status

The metamodel, validation, governance gateway, decision engine and website work and are checked on every pull request. The knowledge itself is a draft: every object is `proposed`, none has been reviewed by a human architect, and most still lack a verified source. Open work is tracked in the [issues](https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues).
