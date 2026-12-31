# Check your own architecture

[Back to the README](../README.md)

Early version, tried on a fictitious example and on eight short descriptions of small projects. Describe your systems, sets of data and flows in one small file, and check it against four rules: one owner, one source, every copy comes from the source, and personal data only in approved systems.

It needs Python and the graph on your computer; see [the command line](COMMAND-LINE.md).

```bash
python 00-system/validation/dakb.py conformance 23-examples/architecture-check/web-shop.yaml
```

Copy the example to a place outside this repository to describe your own. The command reads the file on your computer, and stores or sends nothing. You can also describe your architecture to [an AI assistant with the MCP server](AI-ASSISTANT.md): it runs the same check, and asks for what you did not mention. What you type then goes to the supplier of your assistant. See the [worked example](https://archknowledge.github.io/knowledge/da-exa-0005.html) for the answer it gives.

Three optional answers keep the list of findings short: `owner` at the top of the file when one person or role owns everything, `separate_sources: true` when each source holds its own part, and `supplied_by` for systems that only supply the source.

## Check it on every pull request

Keep the description in a repository of your own on GitHub, and add this file there as `.github/workflows/architecture.yml`:

```yaml
name: architecture
on:
  pull_request:
    paths: [architecture.yaml]
permissions:
  contents: read   # the check only reads
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v5
      - uses: ArchKnowledge/Architecture-Knowledge-Graph/.github/actions/check-architecture@COMMIT
        with:
          architecture: architecture.yaml
          fail-on-violation: "false"   # "new" stops a pull request that adds a problem; "true" stops it for older problems too
```

Replace `COMMIT` by the full ID of the [latest commit](https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/commits/main). The rules are drafts and can change; with a fixed commit they change only when you choose a newer one. The check then runs on the computers of GitHub, where your repository already is, and sends nothing elsewhere. In a public repository, everybody can read the description and the findings.

The pull request shows only the findings that it adds, each on the line where you can repair it. The summary of the job also lists what was already there and what is no longer found. A finding that you rename or change counts as new, and so does everything when there is no earlier version. Start with warnings. When the findings have been right for a while, choose `"new"`: it stops new problems, and nobody has to repair all the old ones first.

On your own computer, `--since main` makes the same comparison, if the description is in a git repository.

## Before you change data that others use

`dakb.py impact` says which changes break something, which ones a person must judge, and which systems get the data. An existing open-source tool compares the two versions. See the [worked example](https://archknowledge.github.io/knowledge/da-exa-0006.html).
