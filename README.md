# Data Architecture Knowledge Base (DAKB)

A structured, governed and interconnected **knowledge graph** about data architecture — implemented as Markdown files with YAML front matter in Git, navigable in [Obsidian](https://obsidian.md), validated by a script, and exportable to JSON, CSV and RDF.

> **Release 0.1 — foundation build.** All 139 knowledge objects are status `proposed`, quality `draft`, owner `unassigned`. They were generated with LLM assistance and **have not been approved by a human architect**. Generation is not approval.

## What is in here

| Type | Count | Where |
|---|---|---|
| Concepts | 29 | domain folders `01`–`13` (in `concepts/`, `conceptual/`, `logical/`, … subfolders where applicable) |
| Principles | 10 | `principles/` subfolders of `02`, `06`, `16`; domain roots of `04`, `05`, `07`, `10` |
| Patterns | 16 | `19-architecture-patterns/` |
| Anti-patterns | 6 | `19-architecture-patterns/anti-patterns/` |
| Architecture decisions (ADRs) | 10 | `20-architecture-decisions/records/` (5 about this knowledge base, 5 reusable domain decisions) |
| Decision trees | 5 | `20-architecture-decisions/decision-trees/` |
| Reference architectures | 3 | `18-reference-architectures/` |
| Technologies | 3 | `17-technology/databases/`, `17-technology/integration/` |
| Standards & regulations | 10 | `24-standards-regulations/` |
| Governance models & processes | 8 | `16-architecture-governance/`, `06-data-governance/decision-rights/` |
| Governance roles | 15 | `06-data-governance/roles/` |
| Governance controls | 8 | `06-data-governance/controls/` |
| Assessments + criteria | 2 + 10 | `21-assessments/` |
| Practice templates | 4 | `22-templates/` |
| **Total** | **139** | ~390 typed relationships |

Plus 24 domain maps (`<Domain> Domain.md`), a home page ([Knowledge Graph Home](Knowledge%20Graph%20Home.md)) and 19 authoring templates in `00-system/templates/`.

## How it is built

```text
architecture-knowledge-graph/
├── README.md · LICENSE · CONTRIBUTING.md · CODE_OF_CONDUCT.md · SECURITY.md · CLAUDE.md
├── Knowledge Graph Home.md          entry page (Obsidian)
├── 00-system/                       the knowledge base's own architecture (meta-layer)
│   ├── ontology/                    (reserved) formal metamodel, e.g. RDFS/OWL of object and relationship types
│   ├── taxonomy/                    domains, object types, layers, epistemic status
│   ├── schemas/                     canonical schema per object type (+ common fields)
│   ├── relationships/               controlled relationship vocabulary with inverses
│   ├── metadata/                    (reserved) metadata standards for knowledge objects and data assets
│   ├── governance/                  lifecycle, quality model, repository roles
│   ├── validation/                  dakb.py (validate / index / export / stats), rules.yaml, tests
│   ├── terminology/                 controlled terminology (preferred / forbidden terms)
│   └── templates/                   authoring templates generated from the schemas
├── 01-foundations/        concepts/ principles/ theories/
├── 02-architecture/       concepts/ principles/ viewpoints/ methods/ frameworks/
├── 03-data-modeling/      conceptual/ logical/ physical/ semantic/ patterns/
├── 04-semantic-architecture/  concepts/ ontologies/ vocabularies/ knowledge-graphs/ reasoning/ patterns/
├── 05-metadata/           concepts/ metadata-management/ metadata-models/ metadata-quality/ metadata-platforms/
├── 06-data-governance/    principles/ roles/ decision-rights/ policies/ controls/ processes/
├── 07-data-quality/       dimensions/ measurement/ rules/ monitoring/ remediation/
├── 08-data-platforms/ … 15-security-privacy/
├── 16-architecture-governance/  principles/ decision-making/ architecture-review/ standards/ compliance/
├── 17-technology/         databases/ cloud/ integration/ modeling/ ai/
├── 18-reference-architectures/
├── 19-architecture-patterns/    (anti-patterns/)
├── 20-architecture-decisions/   (records/, decision-trees/)
├── 21-assessments/              (criteria/)
├── 22-templates/
├── 23-examples/
└── 24-standards-regulations/
```

Objects that are cross-cutting for a domain (e.g. *Data Model*, *Temporal Data Management*) stay at the domain root; objects with an obvious sub-area live in its subfolder. Folder placement is for human navigation only — the `domain` field, the `type` field and typed relationships carry the meaning, and wikilinks resolve by title regardless of folder. Empty subfolders are kept with `.gitkeep` until content arrives.

Every knowledge object:

- has an immutable ID (`DA-CON-0001`), a type, a domain, architecture layer(s), lifecycle `status`, `quality`, `confidence`, `epistemic_status`, owner, reviewer, version, dates and `sources` (`[]` when no verified source exists — sources are never invented);
- is named after its title, so `[[Wikilinks]]` resolve in Obsidian;
- stores **typed relationships** as front-matter keys, e.g. `realized-by: ["[[Bitemporal Data Model]]"]`.

Key design decisions are themselves recorded as ADRs in `20-architecture-decisions/records/` (Markdown + Git, title-based file names, relationships as front-matter keys, status vs. quality, epistemic status).

## Using it

**Obsidian:** open the repository folder as a vault. Start at *Knowledge Graph Home*. The graph view is color-grouped by object type folder.

**Validate** (requires Python 3.9+ and PyYAML):

```bash
pip install pyyaml
python 00-system/validation/dakb.py validate                     # VALID | WARNING | BLOCKING ERROR
python 00-system/validation/dakb.py validate --base origin/main  # + lifecycle transition & ID-immutability checks
python 00-system/validation/test_dakb.py                         # validator self-tests
python 00-system/validation/dakb.py index                        # regenerate domain maps and home page tables
python 00-system/validation/dakb.py export                       # build/graph.json, nodes.csv, edges.csv, graph.ttl
python 00-system/validation/dakb.py stats
```

Rules are documented in `00-system/validation/rules.yaml`. CI (`.github/workflows/validate.yml`) runs the tests, validation with transition checks against the base branch, and an up-to-date check of generated indexes.

## Contributing

1. Branch. 2. Copy a template from `00-system/templates/`, assign the next free ID, name the file after the title. 3. Link with precise relationship types. 4. `dakb.py index` and `dakb.py validate`. 5. Pull request → review → approval → merge.

Status changes follow `00-system/governance/lifecycle.yaml`. See *Knowledge Repository Governance* for roles and the human-in-the-loop rules.
