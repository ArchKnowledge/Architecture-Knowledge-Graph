# Architecture Knowledge Graph

**A structured and governed knowledge graph for data, information and enterprise architecture — for understanding, designing, governing and eventually automating architecture.**

> **Status: phase 1, early preview.** All 139 knowledge objects are drafts (`proposed`), generated with AI assistance and awaiting review by a human architect. The repository is private; licences and public release are pending owner decisions. No products are for sale.

---

## 1. What it is

The Architecture Knowledge Graph stores architecture knowledge as **connected objects** rather than documents: concepts, principles, patterns, anti-patterns, architecture decisions, decision trees, standards, technologies, reference architectures, governance models, roles, controls, assessments and templates. Each object has an immutable ID, typed metadata, a lifecycle status and explicit, typed relationships to other objects.

| Type | Count | | Type | Count |
|---|---|---|---|---|
| Concepts | 29 | | Standards & regulations | 10 |
| Principles | 10 | | Technologies | 3 |
| Patterns | 16 | | Governance models & processes | 8 |
| Anti-patterns | 6 | | Roles | 15 |
| Architecture decisions | 10 | | Controls | 8 |
| Decision trees | 5 | | Assessments + criteria | 2 + 10 |
| Reference architectures | 3 | | Templates | 4 |

**139 objects, 335 typed relationships, 57 relationship types, 24 domains.**

## 2. Why it exists

Architecture knowledge is fragmented across documents, diagrams, spreadsheets, standards, project repositories and individual experts. The same questions are answered again in every project, answers are inconsistent, and decisions cannot be traced to the knowledge they rest on.

Treating knowledge as governed, connected objects makes it reusable, traceable, checkable by software, and — eventually — executable:

```text
Architecture Knowledge → Structured Knowledge → Knowledge Graph → Decision Support
→ Architecture Governance → Automated Validation → Architecture Intelligence → Architecture Automation
                                  ▲ we are here
```

## 3. Repository structure

```text
architecture-knowledge-graph/
├── README.md · LICENSE · CONTRIBUTING.md · CODE_OF_CONDUCT.md · SECURITY.md · CLAUDE.md
├── Knowledge Graph Home.md          entry page for Obsidian
├── 00-system/                       the knowledge base's own architecture (meta-layer)
│   ├── taxonomy/                    domains, object types, layers, epistemic status, publication tiers
│   ├── schemas/                     canonical schema per object type
│   ├── relationships/               controlled relationship vocabulary with inverses
│   ├── terminology/                 preferred / forbidden terms
│   ├── governance/                  lifecycle, quality model, repository roles
│   ├── validation/                  dakb.py (validate / index / export / stats), rules, tests
│   ├── templates/                   authoring templates generated from the schemas
│   ├── ontology/, metadata/         reserved for the formal metamodel and metadata standards
├── 01-foundations/ … 15-security-privacy/     knowledge by domain (with subfolders)
├── 16-architecture-governance/                governance models and principles
├── 17-technology/  18-reference-architectures/  19-architecture-patterns/
├── 20-architecture-decisions/  21-assessments/  22-templates/  23-examples/  24-standards-regulations/
├── commercial/                      commercial principles, product model, tiers, licensing, roadmap
└── website/                         static website generated from the knowledge graph
```

Folder placement is for human navigation; meaning is carried by metadata (`type`, `domain`, `layer`) and relationships. Links resolve by title, so objects can move between folders without breaking anything.

## 4. How the knowledge graph works

Every object is a Markdown file named after its title, with YAML front matter:

```yaml
id: DA-PAT-0001                  # immutable
type: pattern
title: Bitemporal Data Model
domain: Data Modeling
layer: [information, logical]    # business · conceptual · semantic · information · logical · physical · technical
status: proposed                 # governance lifecycle
quality: draft                   # knowledge quality
confidence: high
epistemic_status: common-practice   # fact · standard · practice · interpretation · recommendation · hypothesis
publication_tier: community      # commercial boundary: community · professional · architect
sources: []                      # never invented; empty when no verified source exists
realizes: ["[[Temporal Data Management]]"]       # typed relationships, one key per relationship type
alternative-to: ["[[System-Versioned History Table]]"]
```

- **Relationships are first-class knowledge:** 57 controlled types (`realizes`, `governed-by`, `constrained-by`, `alternative-to`, …) with declared inverses. Each fact is stored once; inverses are derived.
- **Layers are kept apart:** meaning (semantic), representation (information/logical), realization (physical) and technology are separate, with separate decision rights.
- **Portable:** the same files are read by people (Obsidian, GitHub), by the validator, by the website, and by exporters producing JSON, CSV and RDF Turtle.

```bash
pip install pyyaml
python 00-system/validation/dakb.py validate            # VALID | WARNING | BLOCKING ERROR
python 00-system/validation/dakb.py export              # build/graph.json, nodes.csv, edges.csv, graph.ttl
python 00-system/validation/dakb.py stats
```

Open the folder as an Obsidian vault and start at *Knowledge Graph Home*.

## 5. How governance works

The knowledge itself is governed:

```text
draft → proposed → under-review → validated → approved → published → deprecated → retired
```

- **Automated validation** (50 rules in `00-system/validation/rules.yaml`) runs in CI on every change: IDs, required metadata, controlled values, relationship targets, duplicate facts, terminology, lifecycle transitions (`--base`), immutable IDs, and the commercial boundary (`--public`).
- **Human governance:** AI may discover, extract, propose, classify, link and validate. Only people review, approve, mark knowledge authoritative, take architecture decisions and decide on commercial IP. LLM-generated content enters as `proposed`.
- **Decision rights by layer:** semantic governance defines meaning → information model governance defines representation → data architecture governance defines realization → technical governance defines implementation.

See `16-architecture-governance/` (Governance Lifecycle, Knowledge Repository Governance, Knowledge Quality Model) and `06-data-governance/decision-rights/`.

## 6. How to contribute

See [CONTRIBUTING.md](CONTRIBUTING.md). In short: branch → copy a template from `00-system/templates/` → link with precise relationship types → `dakb.py index` and `validate` → pull request → review → approval → merge. Never invent sources. Contributions are welcome once the repository is public; contributor terms will be defined first (see `commercial/licensing-model.md`).

## 7. The commercial ecosystem

**Principle:** make architecture knowledge broadly accessible while creating commercial value through curation, depth, tooling, decision support, governance, collaboration and automation. Basic knowledge is not paywalled.

**One knowledge graph, multiple product experiences.** Every object exists once with one content tier (`community`, `professional`, `architect`); products are views plus capabilities:

| Product | Purpose | Availability |
|---|---|---|
| Community | Learn | available now (early preview) |
| Professional | Apply | planned |
| Architect | Design | planned |
| Team | Collaborate | long-term vision |
| Enterprise | Govern | long-term vision |
| Platform | Automate | long-term vision |

No prices have been set. Details: [commercial principles](commercial/commercial-principles.md), [product model](commercial/product-model.md), [product tiers](commercial/product-tiers.md), [licensing model](commercial/licensing-model.md), [roadmap](commercial/roadmap.md).

## Website

A static website generated from this repository lives in `website/`:

```bash
pip install -r website/requirements.txt
python website/build.py --serve     # http://localhost:8000
```

It publishes only `community`-tier objects, labels every draft as draft, and deploys to any static host. See [website/README.md](website/README.md).

## Licence

Currently **all rights reserved** (placeholder, see [LICENSE](LICENSE)). The intended model — an open licence for community content, proprietary terms for professional and architect content, and a separate decision for software — is described in [commercial/licensing-model.md](commercial/licensing-model.md) and awaits the owner's decision. Referenced standards and regulations belong to their issuing organisations.
