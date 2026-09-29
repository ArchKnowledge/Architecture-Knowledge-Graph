# Contributing

Thank you for helping to build the Data Architecture Knowledge Base. The knowledge base is a **governed knowledge graph**: every contribution passes the same lifecycle, validation and human approval, whether it is written by a person or with LLM assistance.

## Before you start

- Read [Knowledge Repository Governance](16-architecture-governance/Knowledge%20Repository%20Governance.md) and the [Governance Lifecycle](16-architecture-governance/Governance%20Lifecycle.md).
- Search for existing objects — titles **and** `aliases` — before creating a new one. Extend and link rather than duplicate.

## Workflow

```text
Branch → Change → Automated validation → Review → Approval → Merge → Publication
```

1. Create a branch.
2. Copy the matching authoring template from `00-system/templates/` into the right domain folder or subfolder. Remove the `template_schema` and `template_for` keys.
3. Name the file exactly after the `title` and assign the next free ID for its type prefix (IDs are immutable).
4. Fill in all required metadata and sections (see `00-system/schemas/`). Use `sources: []` if you have no verified source — **never invent sources**.
5. Declare `layer`, `epistemic_status` and `confidence` honestly, and propose a `publication_tier` (foundational knowledge is `community`; see `commercial/commercial-principles.md`). The owner confirms tiers.
6. Add relationships as front-matter keys from `00-system/relationships/relationship-types.yaml`. Use the most precise type, store each edge once (preferably in the canonical, first-listed direction), and avoid `related-to`.
7. Run locally:
   ```bash
   pip install pyyaml
   python 00-system/validation/dakb.py index
   python 00-system/validation/dakb.py validate --base origin/main
   python 00-system/validation/test_dakb.py
   ```
8. Open a pull request describing what changed and any contradictions or open questions you found.

## Lifecycle rules

- New content enters as `draft` or `proposed`, quality `draft`.
- Only a reviewer moves content to `validated`; only an approver with decision rights (see [Decision Rights Model](06-data-governance/decision-rights/Decision%20Rights%20Model.md)) moves it to `approved`.
- Changes to `authoritative` knowledge require explicit approval recorded in the pull request.
- Contradictions are flagged (Open Questions section or `conflicts-with`), never silently resolved.

## Changes to `00-system/`

Schemas, vocabularies, lifecycle rules and validation tooling are maintained by the maintainer role. Such changes need maintainer review and must keep `test_dakb.py` passing.

## Style

- Technology-neutral concepts first; technology objects `implements` the generic pattern.
- Structured sections over long narrative.
- Keep facts, standards, common practice, interpretation and recommendations distinguishable.
- Follow the controlled terminology in `00-system/terminology/terminology.yaml`.
