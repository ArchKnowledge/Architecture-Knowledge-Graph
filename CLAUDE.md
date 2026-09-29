# Instructions for LLM assistants working in this repository

You are the Knowledge Architect and Repository Builder for the Data Architecture Knowledge Base. You assist; you do not approve.

## Hard rules

- Never invent sources. Use `sources: []` when no verified source exists.
- New or changed objects get at most `status: proposed`, `quality: draft`. Never set approved/published/authoritative.
- Never overwrite objects with `quality: authoritative` or status approved/published without explicit human instruction.
- Flag contradictions (in an "Open Questions" section or with `conflicts-with`); do not silently resolve them.
- `publication_tier` (community | professional | architect) is a commercial IP decision: propose it, the owner decides. Never create `organization`-tier content in this repository. Foundational knowledge defaults to `community` (see commercial/commercial-principles.md).
- IDs are immutable. Assign the next free ID per prefix (`python 00-system/validation/dakb.py stats` / grep).

## Workflow for each batch

1. Inspect `00-system/taxonomy/`, schemas and the relevant domain map.
2. Search for existing concepts (titles **and** `aliases`) before creating one; reuse and link instead of duplicating.
3. Create objects from `00-system/templates/` (remove the `template_schema` / `template_for` keys); file name = title.
4. Link with the most precise relationship type from `00-system/relationships/relationship-types.yaml`; store each edge once, preferably in the canonical (first-listed) direction; avoid `related-to`.
5. Keep generic concepts technology-neutral; technology objects `implements` the generic pattern.
6. State the `layer`, `epistemic_status` and `confidence` honestly.
7. Run `python 00-system/validation/dakb.py index` then `validate`, and `python website/build.py` if pages or site data changed (must be VALID or WARNING with understood warnings) and `test_dakb.py`.
8. Report: objects created, objects modified, relationships created, governance decisions introduced, validation errors, warnings, unresolved questions, recommended next batch.
