# Products

**One knowledge graph, multiple product experiences.** A product is a *manifest*, not a copy of knowledge and not a Git branch:

```text
Knowledge Graph + Metadata + Governance + Product Manifest  →  Product view / capabilities
```

| Product | Purpose | Manifest | Availability |
|---|---|---|---|
| Community | Learn | `community/manifest.yaml` | available (early preview) |
| Professional | Apply | `professional/manifest.yaml` | planned |
| Architect | Design | `architect/manifest.yaml` | planned |
| Team | Collaborate | `team/manifest.yaml` | future |
| Enterprise | Govern | `enterprise/manifest.yaml` | future |
| Platform | Automate | `platform/manifest.yaml` | future |

A manifest declares `content_tiers`, `included_domains`, `included_types` and `capabilities` (vocabulary: `capabilities.yaml`) and `inherits` everything from the tier below. The validator checks manifests (E110) and that no product claims to be available while any of its capabilities is not (E111).

Compute a product view (objects and relationships it exposes) from the same graph:

```bash
python 00-system/validation/dakb.py product professional --out build/products
```

Rationale and commercial terms: `commercial/product-definitions/`.
