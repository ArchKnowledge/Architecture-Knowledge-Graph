# Release Management

**Status:** proposed.

## Versions

| What | Scheme | Where |
|---|---|---|
| Knowledge object | semantic version per object (`version`) | front matter; governance records approve a specific version |
| Metamodel (schemas, vocabularies, rules) | semantic version | `version` in each `00-system/` YAML file |
| Knowledge graph release | `vYYYY.N` Git tag on `main` (e.g. `v2026.1`) | Git tags, GitHub releases |
| Website | built from `main` after every merge | `website/` |

Object versions: PATCH = wording, MINOR = content or relationships added, MAJOR = meaning changed (requires semantic governance).

## Release steps

1. `main` is green and `dakb.py generate --check` passes.
2. Publisher selects the objects to publish (status `approved`), creates publication records (`00-system/governance/records/`, kind `publication`) and moves them to `published` in one pull request.
3. Tag the merge commit; generate release notes from the Git log and the governance records added since the previous tag.
4. Check that the website shows the release: the workflow `publish-site` publishes `main` after every merge.
5. Export the graph (`dakb.py export`) and attach `graph.json` and `graph.ttl` to the release.

## Branches

`main` contains everything that passed the checks, approved or not; the `status` of an object says which. Work happens on short-lived branches (`feature/<id>-<name>`, `fix/<id>-<name>`, `schema/…`, `taxonomy/…`, `governance/…`). See `00-system/governance/branching-strategy.md`.
