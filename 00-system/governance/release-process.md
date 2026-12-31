# Versions and releases

**Status:** proposed. The release steps have not been used yet, because nothing is approved.

## Versions

| What | Version | Where |
|---|---|---|
| A topic | three numbers, such as `0.2.1` | `version` in the file; an approval holds for one exact version |
| The rules in `00-system/` | three numbers | `version` in each YAML file |
| A release of the whole graph | `v2026.1` | a Git tag on `main` |

When you change a topic, raise:

- the **last** number (PATCH) for wording only;
- the **middle** number (MINOR) for other content or links; the topic then needs a new look by a person;
- the **first** number (MAJOR) when the meaning changes.

## Make a release

1. Choose the topics that are `approved`. In one pull request, the publisher moves them to `published` and adds a publication record for each.
2. After the merge, put a tag on it, and write what is new since the previous one.
3. Run `dakb.py export`, and add `graph.json` and `graph.ttl` to the release.

The website follows every merge by itself, so it does not wait for a release.
