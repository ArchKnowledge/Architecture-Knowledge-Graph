# What an advice says, and how sure it is

This is the contract for the result of `dakb.py advise --json` and the MCP tool `decide`. The website shows the main parts. A test compares the field names below with a real result.

## No single number for certainty

A percentage would mix things that have nothing to do with each other: a missing answer, a text that nobody has reviewed, and two options that are close. The result keeps them apart, because the user can do something different about each.

| What may be uncertain | Where it shows | What the user can do |
|---|---|---|
| The situation is not known well enough | `complete`, `certain`, `missing_facts`, `unknown_facts` | Answer the question, or find out |
| The knowledge itself is weak or not reviewed | `trust` of each option, `tell_the_user` | Read the sources, or ask an expert |
| Parts of the knowledge disagree | `conflicts` | Weigh both reasons |
| The advice depends on one answer | `would_change` | Check that answer first |

`trust` is as strong as the weakest object that the option rests on. An average would hide a weak part.

Scores are percentages in `comparison` only. The website shows them as an order with bars, because a percentage looks more exact than our judgement is. They compare options in general and do not know the situation, so they never set the rank. `first_place` says whether the same option stays first when one criterion counts double. The reasons are in the decision "Rank Options With a Weighted Sum and Show What It Hides".

## Four parts that explain an advice

An architect has to be able to defend or reject an advice. The result has four parts for that. Show them in this order:

1. **Because you said …** (`reasons.path`): the questions and the answers that led here.
2. **This is the advice, and this is its price** (`advice`): the options in order, with their disadvantages and risks.
3. **It would be different if …** (`would_change`): the answers that decide the outcome.
4. **You can trust it this far** (`tell_the_user`): whole sentences, to be passed on as they are.

## Fields of the result

| Field | Meaning |
|---|---|
| `decision` | The architecture decision that this is about |
| `tell_the_user` | What a person must hear with the advice, in whole sentences. Without advice: the question that is still open |
| `decided_by` | The roles that take the decision; the advice does not take it |
| `complete` | `false` when a question is still open that the decision tree needs. The advice, if any, is then provisional |
| `certain` | `true` when the advice is complete and no open or unknown fact can change it |
| `facts` | The answers that were given |
| `advice` | The outcomes that fit the answers. See below |
| `reasons` | `path`: questions and answers in order. `rules`: rules that applied. `undetermined_rules`: rules that need a fact which is not known. `principles`: the principles behind it |
| `would_change` | For every answer that matters: the other answer, and the advice or question that then follows |
| `comparison` | Per scoring model: the weights, the ranking, and how firm the first place is. An option that only fits some situations takes part when the answers allow it. Empty while there is no advice |
| `conflicts` | Where the tree, the rules and the scores with the user's own weights disagree |
| `missing_facts` | Questions without an answer. Ask those with `required: true` first |
| `unknown_facts` | Facts that the user does not know. `changes_advice` is the share of the situations still possible in which the answer matters: 0 means never, 1 means always |
| `unused_facts` | Answers that play no part in this decision |

Each entry of `advice`:

| Field | Meaning |
|---|---|
| `label` | The outcome in a few words |
| `from` | The tree or rule that it comes from |
| `only_if` | The answers under which it holds, when something is unknown |
| `options` | What to choose, the first choice first |
| `avoid` | Anti-patterns to stay away from, with what they lead to and what to do instead. Each is given once, unless the first one holds only under a condition |

An option has a `rank`, its `disadvantages` and `risks`, the objects it is chosen `because` of, every object that it `rests_on`, the number of its `sources`, and its `trust`. An option that needs no product says so in `no_example_product`; `example_products` are examples, not recommendations.

## What is not known yet

- No architect has tried these forms of explanation. Issue 50 asks for that.
- Whether people understand the sentences in `tell_the_user` has not been tested (issue 52).
