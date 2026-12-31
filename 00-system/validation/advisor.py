"""Advisor: one explained answer for one architecture decision (`dakb.py advise`).

It combines the decision's own logic, found through the relationships `supported-by` / `supports`:

- decision trees decide which options fit the facts; an outcome lists its main option first,
  companions or alternatives after it, and that order is the rank;
- recommendation rules add reasons, or an option of their own;
- a fact may be unknown: the advisor then follows every answer still possible, says under which
  answers each option holds (`only_if`) and which open fact changes the advice most;
- `would_change` says which single answer, if it were different, would lead to other advice;
- scoring models compare options in general. They do not know the facts, so they never change
  the rank; when a model prefers another option, the result says so in `conflicts`.

The advisor only combines what the graph contains. Every option names the objects it rests on.
"""
from __future__ import annotations

import itertools
import json
import random
import sys

import dakb
import reviews
from decision_engine import (UNKNOWN, ask, candidates, combine, condition_text, conditions_on, describe, expected, explore, facts_vocabulary,
                             find_object, first_place, fitting, first_place_text, option_label, option_record, parse_pairs, question, read_facts, ref_record, rule_applies, score, scored_option, targets, weak_on)

LOGIC_TYPES = ("decision-tree", "recommendation-rule", "scoring-model")
APPROVED = {"approved", "published", "implemented"}
CONFIDENCE = ["low", "medium", "high"]


def lookup(g, name: str):
    hits = g.by_stem.get(name.lower()) or []
    return hits[0] if hits and hits[0].is_object else None


def linked_logic(g, decision) -> dict[str, list]:
    """The trees, rules and scoring models of a decision; a link counts in either direction."""
    direct = {t.lower() for t in targets(decision.meta.get("supported-by"))}
    me = decision.stem.lower()
    found = [d for d in g.docs if d.is_object and d.otype in LOGIC_TYPES
             and (d.stem.lower() in direct or me in (t.lower() for t in targets(d.meta.get("supports"))))]
    return {t: [d for d in found if d.otype == t] for t in LOGIC_TYPES}


def advisable(g) -> list:
    """The decisions with a decision tree, by title."""
    return sorted((d for d in g.docs if d.is_object and d.otype == "decision" and linked_logic(g, d)["decision-tree"]), key=lambda d: d.stem)


def logic_facts(logic: dict[str, list]) -> list[str]:
    """Every fact the trees and rules of a decision use, in the order the trees ask them."""
    facts = [n["fact"] for t in logic["decision-tree"] for n in t.meta["decision_logic"]["nodes"].values()]
    facts += [c["fact"] for r in logic["recommendation-rule"] for c in r.meta["rule"]["when"]]
    return list(dict.fromkeys(facts))


def outcome_of(logics: list[dict], rules: list[dict], facts: dict) -> frozenset:
    """What is advised when every fact is known: the tree outcomes, and options that only a rule adds."""
    found = [(i, oid, out) for i, logic in enumerate(logics) for oid, out, _ in explore(logic, facts)[0]["outcomes"]]
    chosen = {n.lower() for _, _, out in found for n in targets(out.get("recommends"))}
    return frozenset([(i, oid) for i, oid, _ in found]
                     + [n for r in rules if rule_applies(r, facts) for n in targets(r["recommend"]) if n.lower() not in chosen])


def influence(logic: dict[str, list], facts: dict) -> dict[str, float]:
    """For every open fact: in which share of the situations still possible its answer changes the advice.

    Situations are the combinations of answers to the other open facts, all counted equally; a fixed
    sample when there are very many.
    """
    logics, rules = [t.meta["decision_logic"] for t in logic["decision-tree"]], [r.meta["rule"] for r in logic["recommendation-rule"]]
    values = {f: candidates(f, conditions_on(f, logics, rules)) for f in logic_facts(logic) if facts.get(f, UNKNOWN) == UNKNOWN}
    res = {}
    for f in values:
        others = [o for o in values if o != f]
        size = 1
        for o in others:
            size *= len(values[o])
        pick = random.Random(0)
        situations = itertools.product(*(values[o] for o in others)) if size <= 256 else ([pick.choice(values[o]) for o in others] for _ in range(256))
        changed = [len({outcome_of(logics, rules, {**facts, **dict(zip(others, s)), f: x}) for x in values[f]}) > 1 for s in situations]
        res[f] = round(sum(changed) / len(changed), 2)
    return res


def turning_points(trees: list, facts: dict) -> list[dict]:
    """For every answer the trees used: what they advise when only that answer is different.

    Only the trees count, because they set the rank. An answer that is not listed does not matter here: the advice stays the same without it. `advice` holds the
    labels of the new outcomes; `asks` holds the question that then comes up, if one has no answer yet. They all hold
    when `together` is true; otherwise it depends on what is unknown.
    """
    res = []
    for tree in trees:
        logic = tree.meta["decision_logic"]
        steps, outcomes, stops = combine(explore(logic, facts))
        if stops:
            continue
        now, before = {o["id"] for o in outcomes}, {s["node"]: s for s in steps}
        for fact in dict.fromkeys(s["fact"] for s in steps):
            for x in candidates(fact, conditions_on(fact, [logic])):
                routes = explore(logic, {**facts, fact: x})
                new_steps, new, new_stops = combine(routes)
                turn = next((s for s in new_steps if s["fact"] == fact and s["node"] in before and before[s["node"]]["answer"] != s["answer"]), None)
                if not turn or (not new_stops and {o["id"] for o in new} == now):
                    continue
                open_nodes = [logic["nodes"][n] for n in new_stops]
                entry = {"node": turn["node"], "fact": fact, "question": turn["question"], "answer": before[turn["node"]]["answer"], "other_answer": turn["answer"],
                         "advice": [o["outcome"]["label"] for o in new], "asks": [question(n["fact"], n.get("test")) for n in open_nodes], "together": len(routes) == 1, "tree": tree.meta["id"]}
                if entry not in res:
                    res.append(entry)
    return res


def turning_text(t: dict) -> str:
    """'<question> → no instead of yes: <new advice>'."""
    then = (" and " if t["together"] else " or ").join([*t["advice"], *(f"one more question: {q}" for q in t["asks"])])
    return f"{t['question']}  → {t['other_answer']} instead of {t['answer']}\n    {then}"


def trust(docs) -> dict:
    """As strong as the weakest object the advice rests on."""
    docs = [d for d in docs if d is not None]
    return {"confidence": min((d.meta["confidence"] for d in docs), key=CONFIDENCE.index),
            "reviewed": all(reviews.is_reviewed(d) for d in docs),
            "approved": all(d.meta.get("status") in APPROVED for d in docs)}


def tell_the_user(g, d, advice: list, question: str | None, certain: bool, conflicts: list, decided_by: list[str]) -> list[str]:
    """What a person must hear with the advice, in whole sentences: an assistant easily leaves out separate fields."""
    out = []
    if question:  # with the question itself: an assistant that only heard "a question is open" made up its own
        out.append(f"{'This is not the final advice' if advice else 'There is no advice yet'}: a question is still open. {question}")
    elif not certain:
        out.append("The advice depends on something that is not known yet.")
    about = "this advice" if advice else "this question"
    names = dict.fromkeys([d.stem, *(a["from"]["title"] for a in advice), *(o["title"] for a in advice for o in a["options"])]
                          if advice else [d.stem, *(t.stem for t in linked_logic(g, d)["decision-tree"])])
    parts = [p for p in (lookup(g, n) for n in names) if p is not None]
    no = [p.stem for p in parts if not reviews.is_reviewed(p)]
    if len(no) == len(parts):
        out.append(f"{about.capitalize()} {'is a draft' if advice else 'comes from a draft'}: no person has reviewed the knowledge it rests on.")
    elif no:
        out.append(f"A person has reviewed part of the knowledge behind {about}, but not: {'; '.join(no)}.")
    else:
        out.append(f"A person has reviewed the knowledge behind {about}" + ("." if all(p.meta["status"] in APPROVED for p in parts) else ", but it has not been approved."))
    low = [p.stem for p in parts if p.meta["confidence"] == "low"]
    if low:
        out.append(f"There is little certainty about: {'; '.join(low)}.")
    if conflicts:
        out.append("Parts of the knowledge disagree about this situation: " + " ".join(c["text"] for c in conflicts))
    if advice:
        out.append(f"This is advice. The decision is taken by {'the ' + ' / '.join(decided_by) if decided_by else 'a person'}, and recorded as an architecture decision.")
    return out


def option(g, name: str, rank: int, tree, fired: list) -> dict:
    """An option with its reasons: the tree (if it chose it) and every fired rule that recommends it."""
    rules = [r for r in fired if name.lower() in (t.lower() for t in targets(r.meta["rule"]["recommend"]))]
    principles = list(dict.fromkeys(n for r in rules for n in targets(r.meta["rule"].get("because"))))
    basis = ([tree] if tree else []) + rules + [lookup(g, n) for n in principles]
    me = lookup(g, name)
    return {"rank": rank, **option_record(g, name), "because": [ref_record(g, d.stem) for d in basis if d],
            "rests_on": [d.meta["id"] for d in [me, *basis] if d],
            "sources": len(me.meta.get("sources") or []) if me else 0, "trust": trust([me, *basis])}


def score_conflicts(advice: list, tree_ids: set, model, ranking: list) -> list[dict]:
    """Options that score higher than the main option of a tree outcome, with the weights the user gave."""
    res = []
    for a in advice:
        if a["from"]["id"] not in tree_ids or not a["options"]:
            continue
        names = [o["title"].lower() for o in a["options"]]
        chosen = [(o, s) for o, s in ranking if o.get("outcome") == a["from"]["outcome"]] or \
                 [(o, s) for o, s in ranking if "outcome" not in o and option_label(o).lower() == names[0]]
        if not chosen:
            continue
        first, mine = chosen[0]
        higher = [(o, s) for o, s in ranking if s > mine]
        if higher:
            listed = ", ".join(f"{option_label(o)} ({s}%{'' if option_label(o).lower() in names else ', not chosen by the tree'})" for o, s in higher)
            res.append({"between": [a["from"]["id"], model.meta["id"]],
                        "text": f"The tree puts {option_label(first)} first ({mine}% with your weights). The scoring model puts higher: "
                                f"{listed}. The tree applies your facts and the model does not, so the tree sets the rank."})
    return res


def advise(g, key: str, facts: dict | None = None, weights: dict | None = None) -> dict:
    """The contract for every consumer (CLI, site, API, MCP server)."""
    facts, weights = read_facts(facts), weights or {}
    d = find_object(g, key)
    logic = linked_logic(g, d)
    if d.otype != "decision" or not (logic["decision-tree"] or logic["recommendation-rule"]):
        raise SystemExit(f"{d.stem} is not a decision with a decision tree or rules. Choose one of: " + "; ".join(o.stem for o in advisable(g)))
    criteria = {c["id"] for m in logic["scoring-model"] for c in m.meta["scoring_model"]["criteria"]}
    if set(weights) - criteria:
        raise SystemExit(f"unknown criteria: {sorted(set(weights) - criteria)}; this decision has: {sorted(criteria) or 'no scoring model'}")

    state = {r.stem: rule_applies(r.meta["rule"], facts) for r in logic["recommendation-rule"]}
    fired = [r for r in logic["recommendation-rule"] if state[r.stem]]
    effect = influence(logic, facts)
    advice, path, missing, used, warned = [], [], {}, set(), set()
    for tree in logic["decision-tree"]:
        nodes = tree.meta["decision_logic"]["nodes"]
        routes = explore(tree.meta["decision_logic"], facts)
        steps, outcomes, stops = combine(routes)
        used |= {s["fact"] for r in routes for s in r["path"]}
        path += [{"tree": tree.meta["id"], **s} for s in steps]
        for o in outcomes:
            avoid = [n for n in targets(o["outcome"].get("avoid")) if n.lower() not in warned]
            if not o["only_if"]:
                warned |= {n.lower() for n in avoid}  # one warning is enough, unless the first holds only under a condition
            advice.append({"label": o["outcome"]["label"], "from": {**ref_record(g, tree.stem), "outcome": o["id"]}, "only_if": o["only_if"],
                           "options": [option(g, n, i, tree, fired) for i, n in enumerate(targets(o["outcome"].get("recommends")), 1)],
                           "avoid": [option_record(g, n) for n in avoid]})
        for stop in stops:
            missing[nodes[stop]["fact"]] = {"required": True, "for": tree.meta["id"]}
    complete = not missing
    tree_ids = {t.meta["id"] for t in logic["decision-tree"]}

    chosen, conflicts = {o["title"].lower() for a in advice for o in a["options"]}, []
    for r in fired:
        extra = [n for n in targets(r.meta["rule"]["recommend"]) if n.lower() not in chosen]
        if not extra:
            continue
        advice.append({"label": r.meta["title"], "from": ref_record(g, r.stem), "only_if": [],
                       "options": [option(g, n, i, None, fired) for i, n in enumerate(extra, 1)], "avoid": []})
        if tree_ids and complete:
            conflicts.append({"between": [*sorted(tree_ids), r.meta["id"]],
                              "text": f"The rule recommends {', '.join(extra)}; the tree does not choose it for these facts. Weigh both reasons."})
    undetermined = []
    for r in logic["recommendation-rule"]:
        rule_facts = list(dict.fromkeys(c["fact"] for c in r.meta["rule"]["when"]))
        used |= set(rule_facts)
        if state[r.stem] is None:
            needs = [f for f in rule_facts if f in effect]
            undetermined.append({**ref_record(g, r.stem), "needs": needs, "recommends": [ref_record(g, n) for n in targets(r.meta["rule"]["recommend"])]})
            for f in needs:
                if f not in facts and effect[f]:
                    missing.setdefault(f, {"required": False, "for": r.meta["id"]})
    missing_facts = sorted(({**ask(f), **m, "changes_advice": effect[f]} for f, m in missing.items()), key=lambda m: (not m["required"], -m["changes_advice"]))
    unknown_facts = sorted(({**ask(f), "changes_advice": e} for f, e in effect.items() if f in facts and f in used), key=lambda m: -m["changes_advice"])

    comparison = []
    for m in logic["scoring-model"] if advice else []:  # without advice, a ranking would be read as the advice
        model = fitting(m.meta["scoring_model"], facts)
        w = {c["id"]: weights.get(c["id"], c["weight"]) for c in model["criteria"]}
        ranking = score(model, w)
        comparison.append({"model": ref_record(g, m.stem), "weights": w, "first_place": first_place(model, w),
                           "ranking": [{**scored_option(g, o), "score": s, "weak_on": weak_on(model, o, w)} for o, s in ranking]})
        if weights:  # the default weights say nothing about this user, so they cannot disagree with the tree
            conflicts += score_conflicts(advice, tree_ids, m, ranking)

    principles = dict.fromkeys(n for o in [d, *logic["decision-tree"]] for n in targets(o.meta.get("depends-on"))
                               if (p := lookup(g, n)) and p.otype == "principle")
    principles |= dict.fromkeys(n for r in fired for n in targets(r.meta["rule"].get("because")))
    certain, people = complete and not any(m["changes_advice"] for m in missing_facts + unknown_facts), targets(d.meta.get("decided-by"))
    question = next((m["question"] for m in missing_facts if m["required"]), None)
    return {"decision": ref_record(g, d.stem), "tell_the_user": tell_the_user(g, d, advice, question, certain, conflicts, people),
            "decided_by": [ref_record(g, n) for n in people], "complete": complete, "certain": certain, "missing_facts": missing_facts,
            "facts": facts, "advice": advice,
            "reasons": {"path": path, "rules": [ref_record(g, r.stem) for r in fired], "undetermined_rules": undetermined,
                        "principles": [ref_record(g, n) for n in principles]},
            "would_change": turning_points(logic["decision-tree"], facts), "comparison": comparison, "conflicts": conflicts,
            "unknown_facts": unknown_facts,
            "unused_facts": sorted(set(facts) - used)}


def trust_text(o: dict) -> str:
    t, n = o["trust"], o["sources"]
    return ", ".join([f"{t['confidence']} confidence", "approved" if t["approved"] else "reviewed" if t["reviewed"] else "not reviewed yet",
                      f"{n} source{'' if n == 1 else 's'}" if n else "no source"])


def cmd_advise(args) -> int:
    g = dakb.load_docs()
    try:
        weights = {k: float(v) for k, v in parse_pairs(args.weight).items()}
    except ValueError:
        raise SystemExit("--weight needs CRITERION=NUMBER")
    r = advise(g, args.decision, parse_pairs(args.fact), weights)
    code = 0 if r["complete"] else 2
    if args.adr:
        import decision_record
        print(decision_record.write(g, r, args.adr) + "\n", file=sys.stderr if args.json else sys.stdout)
    if args.json:
        print(json.dumps(r, indent=2, ensure_ascii=False, default=str))
        return code
    print(f"DECISION  {r['decision']['title']} [{r['decision']['id']}]")
    if r["reasons"]["path"]:
        print("\nYOUR SITUATION")
        lines = []
        for s in r["reasons"]["path"]:
            spec, given = facts_vocabulary()[s["fact"]], r["facts"].get(s["fact"], UNKNOWN)
            number = spec["type"] == "number" and given != UNKNOWN  # several steps may test one number: show it once
            lines.append(f"  {spec['question']}  → {given:g} {spec['unit']}" if number else f"  {s['question']}  → {s['answer']}")
        print("\n".join(dict.fromkeys(lines)))
    if r["advice"]:
        print("\nADVICE" + ("" if r["certain"] else "  (depends on what you do not know yet)" if r["complete"] else "  (provisional: a question is still open)"))
    for a in r["advice"]:
        print(f"  {a['label']}")
        for text in condition_text(a["only_if"]):
            print(f"    {text}")
        for o in a["options"]:
            print(f"    {o['rank']}. {describe(g, o['title'])}")
            print(f"       because:  {'; '.join(f'''{b['title']} [{b['id']}]''' for b in o['because'])}")
            print(f"       trust:    {trust_text(o)}")
            for key, label in (("disadvantages", "downside:"), ("risks", "risk:    ")):
                for text in o.get(key) or []:
                    print(f"       {label} {text}")
            if o["example_products"]:
                print(f"       example products, not a recommendation: {', '.join(p['title'] for p in o['example_products'])}")
        if not a["options"]:
            print(f"    because: {a['from']['title']} [{a['from']['id']}]")
        for o in a["avoid"]:
            print(f"    avoid: {describe(g, o['title'])}")
            for label, key in (("leads to", "consequences"), ("instead", "remediation")):
                for text in o.get(key) or []:
                    print(f"       {label}: {text}")
    if r["would_change"]:
        print("\nWOULD CHANGE WITH ANOTHER ANSWER\n" + "\n".join(f"  {turning_text(t)}" for t in r["would_change"]))
    if r["reasons"]["principles"]:
        print("\nPRINCIPLES\n" + "\n".join(f"  {p['title']} [{p['id']}]" for p in r["reasons"]["principles"]))
    for c in r["comparison"]:
        print(f"\nSCORES  {c['model']['title']} [{c['model']['id']}], {c['model']['confidence']} confidence")
        print("\n".join(f"  {o['score']:5.1f}%  {o.get('label') or o['title']} [{o['id']}]"
                        + (f"  lowest score on: {', '.join(o['weak_on'])}" if o["weak_on"] else "") for o in c["ranking"]))
        print("  " + first_place_text(c["first_place"]))
    if r["conflicts"]:
        print("\nDISAGREEMENT\n" + "\n".join(f"  {' / '.join(c['between'])}: {c['text']}" for c in r["conflicts"]))
    vocab = facts_vocabulary()
    for required, title in ((True, "NEXT QUESTION"), (False, "COULD ALSO MATTER")):
        qs = [q for q in r["missing_facts"] if q["required"] is required]
        if qs:
            print(f"\n{title}\n" + "\n".join(f"  {q['question']}\n    --fact {q['fact']}=<{expected(vocab[q['fact']])}>" for q in qs))
    if r["unknown_facts"]:
        print("\nWORTH FINDING OUT  (share of the situations still possible in which the answer changes the advice)")
        print("\n".join(f"  {q['changes_advice']:4.0%}  {q['question']}" for q in r["unknown_facts"]))
    for u in r["reasons"]["undetermined_rules"]:
        print(f"\nNOT DECIDED  rule {u['title']} [{u['id']}]: needs {', '.join(u['needs'])}")
    if r["unused_facts"]:
        print("\nNOT USED FOR THIS DECISION\n  " + ", ".join(r["unused_facts"]))
    print("\nGOOD TO KNOW\n" + "\n".join(f"  {t}" for t in r["tell_the_user"]))
    return code
