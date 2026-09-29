# Contributing

The repository is a **governed knowledge graph**. Every change — by a person or with AI assistance — is a pull request that passes automated validation and human governance. A pull request is *a proposed change to the governed Architecture Knowledge Graph*.

## Before you start

- Read *Knowledge Repository Governance* (`16-architecture-governance/`) and the *Governance Lifecycle*.
- Search for existing objects — titles **and** `aliases` — before creating one. Extend and link rather than duplicate (the validator flags likely duplicates).

## Workflow

```text
branch → change → automated validation → review → governance decisions per level → record → merge → publication
```

1. **Branch** from `main`: `feature/<id>-<name>`, `fix/<id>-<name>`, `schema/<change>`, `taxonomy/<change>` or `governance/<change>` (`00-system/governance/branching-strategy.md`). Never branch per product tier.
2. **Create or edit** objects from `00-system/templates/` (remove `template_schema`/`template_for`). Name the file after the title; assign the next free ID for the type prefix; IDs are immutable.
3. Fill every mandatory field of `00-system/metadata/metadata-schema.yaml`. Use `sources: []` and `evidence: []` if nothing is verified — **never invent sources**. Declare `layer`, `authority`, `confidence` and `epistemic_status` honestly and propose a `publication_tier` (the owner confirms tiers).
4. **Link** with precise relationship types from `00-system/relationships/relationship-types.yaml`; store each fact once; avoid `related-to`. Use `[[Wikilinks]]` in the text for readers.
5. **Machine-readable logic** (decision trees, scoring models, rules) goes in front matter; `dakb.py index` renders it into the text.
6. **Check locally:**
   ```bash
   pip install pyyaml markdown
   python 00-system/validation/dakb.py index
   python 00-system/validation/dakb.py validate --base origin/main
   python 00-system/validation/dakb.py report --base origin/main
   python 00-system/validation/test_dakb.py
   ```
7. **Open the pull request** with the template. Tick the acknowledgement box if the report lists warnings. Disclose AI assistance.

## Status changes and approval

- Contributors may move their objects between `draft` and `proposed`. Reviewers move objects to `under-review` and `validated` (evidence required from `validated`).
- **Approval is never a field edit.** Moving an object to `approved`, `published`, `implemented`, `deprecated` or `retired` requires a governance record in `00-system/governance/records/` added in the same pull request, with one decision per governance level required by the object's layers, by members of approver roles (`roles.yaml`, `decision-rights.yaml`) who are neither the proposer nor the owner. Records are append-only.
- Code owners review every pull request (`.github/CODEOWNERS`).

## Changes to `00-system/`

Maintainer review is required. Run `dakb.py generate` after schema or vocabulary changes; keep the test suite green; document new rule codes in `rules.yaml`.
