# Product Model

**Status:** proposed.

## One graph, multiple product experiences

```text
                         Knowledge Graph (one source of truth)
                     Markdown + YAML + typed relationships in Git
                                        │
          content tier:  community │ professional │ architect │ (organization: per customer, separate store)
                                        │
   ┌───────────┬──────────────┬─────────┴─┬──────────┬────────────┬────────────┐
Community   Professional    Architect    Team     Enterprise    Platform
 Learn        Apply          Design    Collaborate   Govern      Automate
```

A product is defined by two things:

1. **Which content tiers it can see** (cumulative).
2. **Which capabilities it adds** (tools, collaboration, governance, integration, automation).

| Product | Content tiers visible | Capability layer added |
|---|---|---|
| Community | community | read, navigate, export open content |
| Professional | + professional | decision tools, assessments, templates, checklists |
| Architect | + architect | advanced frameworks, decision intelligence, advanced assessments |
| Team | + own organization content | shared workspace, team standards, workflows, collaboration |
| Enterprise | + own organization content | organisational governance, decision rights, audit, integration, IAM, API |
| Platform | all of the above | validation engine, decision engine, architecture-as-code, artifact generation |

No product has its own copy of knowledge. A Team or Enterprise customer's extensions are **added** to the graph (same schemas, separate namespace and storage), not merged into shared content.

## Implementation: product manifests

Each product is `products/<name>/manifest.yaml`: `content_tiers`, `included_domains`, `included_types`, `capabilities` (vocabulary `products/capabilities.yaml`, each with availability) and `inherits`. `python 00-system/validation/dakb.py product <name>` computes the view; the validator rejects inconsistent manifests (E110) and products claiming more availability than their capabilities have (E111).

## Knowledge-to-product architecture

```text
                    Knowledge Graph (Git)
                         │  dakb.py validate / export
              ┌──────────┼──────────┐
              │          │          │
            GitHub     Website      API (planned)
              │          │          │
           Obsidian    Search      SaaS (planned)
              │          │          │
              └──────────┼──────────┘
                         │
                AI / decision engines (long-term)
```

| Consumer | Reads | Status |
|---|---|---|
| Obsidian / Git | Markdown files | available |
| Validator & exporters | Markdown → JSON, CSV, RDF Turtle | available |
| Website | build-time read of the graph (community tier) | available (first version, not yet deployed) |
| Search | generated index from export | planned |
| API | served from export / graph store | planned |
| SaaS | graph store loaded from Git, with tier and tenant filtering | long-term |
| AI agents | export + object pages as grounding, with human approval workflow | long-term |

## Why this structure (design rationale)

- **Tier as metadata, not as location.** Moving an object between tiers is a one-field change with a reviewable diff; nothing is duplicated.
- **Content tiers stop at `architect`.** Beyond that, value is capability and the customer's own content. This prevents slicing shared knowledge into ever finer paywalls (principle 6).
- **Build-time consumption.** The website and future API consume exports, so the storage technology can change (e.g. to a graph database) without changing products.

## Strategic tests

**From 100 to 100,000 objects — does the architecture still make sense?**

- *Holds:* immutable IDs, schemas, typed relationships, tier metadata, exports and build-time generation are all O(n) and technology-independent. A graph database can be loaded from the export when query needs exceed files.
- *Needs change at scale (flagged):*
  1. **Unique titles as file names** (ADR "Use Title-Based File Names") will collide at tens of thousands of objects. Mitigation: domain-qualified titles, or switch storage to ID-based file names with titles in metadata; IDs already make this migration non-breaking for consumers.
  2. **One repository** becomes heavy; split into a core open repository plus private tier repositories and per-customer extension repositories, all sharing `00-system/`.
  3. **Human review** throughput becomes the bottleneck; governance must support delegated domain owners (already modelled in the repository roles).
  4. **Website builds** should become incremental and graph visualisations must stay subset-based (the current site already renders only neighbourhoods and samples).

**If the website becomes a SaaS platform, can the knowledge model remain the source of truth?** Yes, provided the SaaS treats Git (or a store loaded from it) as the system of record for shared knowledge, writes changes back through the same governance lifecycle, and keeps customer extensions in the same schema. Nothing in the current model depends on the website.

**Can the same knowledge be consumed by humans, websites, APIs and AI agents?** Yes: humans via Obsidian/GitHub/website; machines via JSON/CSV/RDF exports with stable IDs, typed relationships and explicit epistemic status — the latter matters for AI agents, which must distinguish facts from recommendations.
