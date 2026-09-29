# Data Architecture Knowledge Base (DAKB)

A structured, governed and interconnected **knowledge graph** about data architecture — implemented as Markdown files with YAML front matter in Git, navigable in [Obsidian](https://obsidian.md), validated by a script, and exportable to JSON, CSV and RDF.

> **Release 0.1 — foundation build.** All 139 knowledge objects are status `proposed`, quality `draft`, owner `unassigned`. They were generated with LLM assistance and **have not been approved by a human architect**. Generation is not approval.

## What is in here

| Type | Count | Where |
|---|---|---|
| Concepts | 29 | domain folders `01`–`13` |
| Principles | 10 | domain folders |
| Patterns | 16 | `19-patterns/` |
| Anti-patterns | 6 | `19-patterns/anti-patterns/` |
| Architecture decisions (ADRs) | 10 | `20-decisions/records/` (5 about this knowledge base, 5 reusable domain decisions) |
| Decision trees | 5 | `20-decisions/decision-trees/` |
| Reference architectures | 3 | `18-reference-architectures/` |
| Technologies | 3 | `17-technologies/` |
| Standards & regulations | 10 | `24-standards/` |
| Governance models & processes | 8 | `16-architecture-governance/` |
| Governance roles | 15 | `16-architecture-governance/roles/` |
| Governance controls | 8 | `16-architecture-governance/controls/` |
| Assessments + criteria | 2 + 10 | `21-assessments/` |
| Practice templates | 4 | `22-templates/` |
| **Total** | **139** | ~390 typed relationships |

Plus 24 domain maps (`<Domain> Domain.md`), a home page ([Knowledge Graph Home](Knowledge%20Graph%20Home.md)) and 19 authoring templates in `_system/templates/`.

## How it is built

```text
_system/
  taxonomy/            domains, object types, layers, epistemic status, controlled terminology
  schemas/             canonical schema per object type (+ common fields)
  relationship-types/  controlled relationship vocabulary with inverses
  governance/          lifecycle (states + allowed transitions), quality model, repository roles
  templates/           authoring templates, generated from the schemas
  validation/          dakb.py (validate / index / export / stats), rules.yaml, tests
01-foundations/ … 24-standards/   knowledge objects by domain / type
```

Every knowledge object:

- has an immutable ID (`DA-CON-0001`), a type, a domain, architecture layer(s), lifecycle `status`, `quality`, `confidence`, `epistemic_status`, owner, reviewer, version, dates and `sources` (`[]` when no verified source exists — sources are never invented);
- is named after its title, so `[[Wikilinks]]` resolve in Obsidian;
- stores **typed relationships** as front-matter keys, e.g. `realized-by: ["[[Bitemporal Data Model]]"]`.

Key design decisions are themselves recorded as ADRs in `20-decisions/records/` (Markdown + Git, title-based file names, relationships as front-matter keys, status vs. quality, epistemic status).

## Using it

**Obsidian:** open the repository folder as a vault. Start at *Knowledge Graph Home*. The graph view is color-grouped by object type folder.

**Validate** (requires Python 3.9+ and PyYAML):

```bash
pip install pyyaml
python _system/validation/dakb.py validate                     # VALID | WARNING | BLOCKING ERROR
python _system/validation/dakb.py validate --base origin/main  # + lifecycle transition & ID-immutability checks
python _system/validation/test_dakb.py                         # validator self-tests
python _system/validation/dakb.py index                        # regenerate domain maps and home page tables
python _system/validation/dakb.py export                       # build/graph.json, nodes.csv, edges.csv, graph.ttl
python _system/validation/dakb.py stats
```

Rules are documented in `_system/validation/rules.yaml`. CI (`.github/workflows/validate.yml`) runs the tests, validation with transition checks against the base branch, and an up-to-date check of generated indexes.

## Contributing

1. Branch. 2. Copy a template from `_system/templates/`, assign the next free ID, name the file after the title. 3. Link with precise relationship types. 4. `dakb.py index` and `dakb.py validate`. 5. Pull request → review → approval → merge.

Status changes follow `_system/governance/lifecycle.yaml`. See *Knowledge Repository Governance* for roles and the human-in-the-loop rules.
