# Release Management

**Status:** proposed.

## Versions

| What | Scheme | Where |
|---|---|---|
| Knowledge object | semantic version per object (`version`) | front matter; governance records approve a specific version |
| Metamodel (schemas, vocabularies, rules) | semantic version | `version` in each `00-system/` YAML file |
| Knowledge graph release | `vYYYY.N` Git tag on `main` (e.g. `v2026.1`) | Git tags, GitHub releases |
| Website | built from the tagged release | `website/` |

Object versions: PATCH = wording, MINOR = content or relationships added, MAJOR = meaning changed (requires semantic governance).

## Release steps

1. `main` is green (all four validation workflows) and `dakb.py generate --check` passes.
2. Publisher selects the objects to publish (status `approved`), creates publication records (`00-system/governance/records/`, kind `publication`) and moves them to `published` in one pull request.
3. Tag the merge commit; generate release notes from the Git log and the governance records added since the previous tag.
4. Build and deploy the website from the tag (manual `workflow_dispatch`).
5. Export the graph (`dakb.py export`) and attach `graph.json`, `graph.ttl` and the per-product views (`dakb.py product <name>`) to the release.

## Branches

`main` is the validated/published knowledge base. Work happens on short-lived branches (`feature/<id>-<name>`, `fix/<id>-<name>`, `schema/…`, `taxonomy/…`, `governance/…`). Product tiers are never branches. See `00-system/governance/branching-strategy.md`.
