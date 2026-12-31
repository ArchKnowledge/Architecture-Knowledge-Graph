# How to approve a topic

[Back to the README](../README.md)

Approved means: two people have looked at it, and the second one stands behind it. It takes two pull requests. Nothing has been approved yet, so say it when a step is unclear.

## You need

- **The owner of the topic**, who answers for its content.
- **A reviewer**, who may be the same person. The reviewer is listed under `reviewer` in [`roles.yaml`](../00-system/governance/roles.yaml).
- **A second person who decides.** This is never the owner, nor the one who proposed the change. Only the owner of the repository gives people a role, and AI never decides.

Which role the second person needs depends on `layer` in the topic:

| Layer | The question | Role in `roles.yaml` |
|---|---|---|
| business, conceptual, semantic | Does it say what the word means? | `data-owner` |
| information | Is this how we describe it? | `information-architect` or `data-owner` |
| logical, cross-layer | Does it fit in the architecture? | `data-architect` or `architecture-board` |
| physical, technical | Is it technically right? | `platform-architect` or `solution-architect` |

A topic with layers from two rows needs two decisions. For a topic without a layer, a technology belongs to the last row, and the rest to the third. **Begin with topics that need one**, such as [Taxonomy](https://archknowledge.github.io/knowledge/da-con-0014.html).

## Step 1: reviewed and ready

First make sure that the second person has the role: the owner of the repository adds their GitHub name to `roles.yaml`.

The reviewer reads the whole page and its sources. Then one pull request changes the file of the topic:

```yaml
status: validated
owner: "@name-of-the-owner"
reviewer: "@name-of-the-reviewer"
```

The review itself must be in `evidence`, for the version as it is now; see [Reviews](../CONTRIBUTING.md#reviews). The checks refuse `validated` without it.

## Step 2: approved

The second person reads the page and decides. Then one pull request does two things.

1. **It changes the topic:**

   ```yaml
   status: approved
   authority: domain-owner
   ```

2. **It adds the decision** as a new file, for example `00-system/governance/records/GR-0001.yaml`:

   ```yaml
   id: GR-0001                        # the same as the file name; take the next number
   kind: approval
   object: DA-CON-0014
   object_version: 0.3.0              # exactly the version in the topic
   transition: {from: validated, to: approved}
   date: 2027-01-15
   proposed_by: "@name-of-the-owner"
   change_ref: "PR #000"
   reviewers: ["@name-of-the-reviewer"]
   decisions:                         # one for each role that is needed
     - level: semantic                # semantic, information-model, data-architecture or technical
       decision: approved             # or approved-with-conditions, rejected
       role: data-owner
       decided_by: "@name-of-the-second-person"
       rationale: "Why this is right."
   ```

The checks tell you when a decision is missing, or when somebody may not take it. The owner of the repository merges it.

## Afterwards

- **A later change of the topic needs a new approval**, so approve what you expect to stay the same for a while.
- A decision is never changed or removed. A new record corrects an old one.
- When the second person says no, the topic goes back to `under-review`, and the reason goes into the pull request.
