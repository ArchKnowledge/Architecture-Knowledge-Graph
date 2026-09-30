# 00-system — the metamodel and engines

The knowledge base's own architecture. Governed by the **maintainer** role (CODEOWNERS); changes here affect every object.

> Folders organize the knowledge. Metadata describes the knowledge. Relationships connect the knowledge. Governance controls the knowledge. Git controls changes to the knowledge. Automation validates the knowledge.

| Folder | Contents | Source or generated |
|---|---|---|
| `metadata/` | `metadata-schema.yaml`: canonical common fields — mandatory / optional / conditional, datatypes, allowed values, enforcing rule, mapping to alternative field names | source |
| `schemas/` | one YAML schema per object type (type-specific fields and required sections); `json/` JSON Schemas | YAML source; JSON generated |
| `ontology/` | `akg-ontology.ttl` (OWL/RDFS classes and properties, SKOS schemes for lifecycle, layers, domains, tiers, governance levels, quality), `context.jsonld` | generated |
| `taxonomy/` | domains, object types and ID prefixes, architecture layers, epistemic status, content tiers, decision facts | source |
| `relationships/` | relationship vocabulary: inverses, categories, allowed source/target types, acyclic types | source |
| `terminology/` | preferred, synonym and forbidden terms | source |
| `governance/` | `lifecycle.yaml`, `roles.yaml`, `decision-rights.yaml`, `approval-rules.yaml`, `review-process.yaml`, `quality-model.yaml`, `records/` (append-only governance records), `branching-strategy.md` | source |
| `validation/` | engines and tests (below), `rules.yaml` (every rule code, level and stage) | source |
| `templates/` | authoring template per type + governance record template | generated |
| `PLATFORM-EVOLUTION.md` | how the repository becomes a platform | — |

## Engines (`validation/`)

| Module | Future platform component | Commands |
|---|---|---|
| `dakb.py` | Knowledge engine | `validate`, `index`, `export`, `stats` |
| `governance_engine.py` | Governance engine | `governance-check`; record checks in `validate` |
| `decision_engine.py` | Decision engine | `decide`, `score`, `recommend` |
| `rules_engine.py` | Validation engine (architecture rules) | `rules` |
| `products.py` | Product/tenant views | `product` |
| `generators.py` | Metamodel artifacts | `generate [--check]` |
| `report.py` | Change reports | `report` |
| `test_dakb.py` | Test suite | — |

## Changing the metamodel

- Edit the YAML source, run `dakb.py generate` and `dakb.py index`, then `test_dakb.py`. CI fails if generated artifacts are stale.
- Every new rule code must be documented in `validation/rules.yaml` (enforced by the test suite).
- IDs are immutable; titles may change only by renaming file and links together.
