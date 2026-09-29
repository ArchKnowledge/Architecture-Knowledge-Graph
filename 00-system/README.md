# 00-system — the knowledge base's own architecture

This folder is the meta-layer of the knowledge graph. It is governed by the **maintainer** role; changes here affect validation of every object.

| Folder | Contents | Machine-readable |
|---|---|---|
| `ontology/` | reserved: formal metamodel of the knowledge base (object types as classes, relationship types as properties), e.g. RDFS/OWL. The Turtle export already uses the `dakb:` namespace. | planned |
| `taxonomy/` | 24 domains, object types and ID prefixes, 7 architecture layers, epistemic statuses and publication tiers | yes |
| `schemas/` | `common.schema.yaml` + one schema per object type: required fields, enums, required body sections | yes |
| `relationships/` | controlled relationship vocabulary (57 types) with inverses and categories; first of each pair is canonical | yes |
| `metadata/` | reserved: metadata standards for knowledge objects and data assets beyond the schemas (e.g. metadata element definitions per ISO/IEC 11179) | planned |
| `governance/` | lifecycle states and allowed transitions, knowledge quality model, repository roles | yes |
| `terminology/` | controlled terminology: preferred, synonym and forbidden terms linked to concepts (validator warns on forbidden terms) | yes |
| `templates/` | authoring templates, generated from the schemas (front matter `template_schema` references the schema) | — |
| `validation/` | `dakb.py` (validate, index, export, stats), `rules.yaml`, `test_dakb.py` | — |

Human-readable explanations live as knowledge objects in `16-architecture-governance/` (e.g. Governance Lifecycle, Knowledge Quality Model, Knowledge Repository Governance), so they are part of the graph.

## Changing the meta-layer

- Adding a relationship type, domain, layer or object type is a maintainer change that must be reviewed like any other.
- IDs are immutable. Renaming a title requires renaming the file and all links (Obsidian does this automatically when "Automatically update internal links" is on; it is enabled in `.obsidian/app.json`).
- Regenerate authoring templates when a schema changes (they are derived from schemas).
