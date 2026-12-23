"""Advisor: one explained answer for one architecture decision (`dakb.py advise`).

It combines the decision's own logic, found through the relationships `supported-by` / `supports`:

- decision trees decide which options fit the facts; an outcome lists its main option first,
  companions or alternatives after it, and that order is the rank;
- recommendation rules add reasons, or an option of their own;
- scoring models compare options in general. They do not know the facts, so they never change
  the rank; when a model prefers another option, the result says so in `conflicts`.

The advisor only combines what the graph contains. Every option names the objects it rests on.
"""
from __future__ import annotations

import json

import dakb
from decision_engine import (answers_of, describe, facts_vocabulary, find_object, option_record, parse_pairs, ref_record,
                             rule_applies, run_tree, score, targets)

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


def check_facts(facts: dict, vocab: dict) -> None:
    unknown = sorted(set(facts) - set(vocab))
    if unknown:
        raise SystemExit(f"unknown facts: {unknown} (see 00-system/taxonomy/decision-facts.yaml)")
    for k, val in facts.items():
        if vocab[k].get("type") == "boolean" and not isinstance(val, bool):
            raise SystemExit(f"fact {k} needs yes or no, not '{val}'")


def trust(docs) -> dict:
    """As strong as the weakest object the advice rests on."""
    docs = [d for d in docs if d is not None]
    return {"confidence": min((d.meta["confidence"] for d in docs), key=CONFIDENCE.index),
            "reviewed": all(d.meta.get("authority") != "unreviewed" for d in docs),
            "approved": all(d.meta.get("status") in APPROVED for d in docs)}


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
    """Options the model scores higher than the main option of a tree outcome."""
    points, res = {n.lower(): s for n, s in ranking}, []
    for a in advice:
        if a["from"]["id"] not in tree_ids or not a["options"]:
            continue
        names = [o["title"].lower() for o in a["options"]]
        mine = points.get(names[0])
        higher = [(n, s) for n, s in ranking if mine is not None and s > mine]
        if higher:
            listed = ", ".join(f"{n} ({s}%{'' if n.lower() in names else ', not chosen by the tree'})" for n, s in higher)
            res.append({"between": [a["from"]["id"], model.meta["id"]],
                        "text": f"The tree puts {a['options'][0]['title']} first ({mine}% in the scoring model). The model scores higher: "
                                f"{listed}. The tree applies your facts and the model does not, so the tree sets the rank."})
    return res


def advise(g, key: str, facts: dict | None = None, weights: dict | None = None) -> dict:
    """The contract for every consumer (CLI, site, API, MCP server)."""
    facts, weights, vocab = facts or {}, weights or {}, facts_vocabulary()
    d = find_object(g, key)
    logic = linked_logic(g, d)
    if d.otype != "decision" or not (logic["decision-tree"] or logic["recommendation-rule"]):
        raise SystemExit(f"{d.stem} is not a decision with a decision tree or rules. Choose one of: " + "; ".join(o.stem for o in advisable(g)))
    check_facts(facts, vocab)
    criteria = {c["id"] for m in logic["scoring-model"] for c in m.meta["scoring_model"]["criteria"]}
    if set(weights) - criteria:
        raise SystemExit(f"unknown criteria: {sorted(set(weights) - criteria)}; this decision has: {sorted(criteria) or 'no scoring model'}")

    state = {r.stem: rule_applies(r.meta["rule"], facts) for r in logic["recommendation-rule"]}
    fired = [r for r in logic["recommendation-rule"] if state[r.stem]]
    advice, path, missing, used = [], [], {}, set()
    for tree in logic["decision-tree"]:
        steps, outcomes, stop = run_tree(tree.meta["decision_logic"], facts, {})
        used |= {node["fact"] for _, node, _ in steps}
        path += [{"tree": tree.meta["id"], "node": n, "fact": node["fact"], "question": vocab[node["fact"]]["question"], "answer": a}
                 for n, node, a in steps]
        for oid, out in outcomes:
            advice.append({"label": out["label"], "from": {**ref_record(g, tree.stem), "outcome": oid},
                           "options": [option(g, n, i, tree, fired) for i, n in enumerate(targets(out.get("recommends")), 1)],
                           "avoid": [option_record(g, n) for n in targets(out.get("avoid"))]})
        if stop:
            missing[stop[1]["fact"]] = {"required": True, "for": tree.meta["id"], "answers": list(answers_of(stop[1]))}
    complete = not missing
    tree_ids = {t.meta["id"] for t in logic["decision-tree"]}

    chosen, conflicts = {o["title"].lower() for a in advice for o in a["options"]}, []
    for r in fired:
        extra = [n for n in targets(r.meta["rule"]["recommend"]) if n.lower() not in chosen]
        if not extra:
            continue
        advice.append({"label": r.meta["title"], "from": ref_record(g, r.stem),
                       "options": [option(g, n, i, None, fired) for i, n in enumerate(extra, 1)], "avoid": []})
        if tree_ids and complete:
            conflicts.append({"between": [*sorted(tree_ids), r.meta["id"]],
                              "text": f"The rule recommends {', '.join(extra)}; the tree does not choose it for these facts. Weigh both reasons."})
    for r in logic["recommendation-rule"]:
        rule_facts = [c["fact"] for c in r.meta["rule"]["when"]]
        used |= set(rule_facts)
        if state[r.stem] is None:
            for f in rule_facts:
                if f not in facts:
                    missing.setdefault(f, {"required": False, "for": r.meta["id"], "answers": ["yes", "no"]})

    comparison = []
    for m in logic["scoring-model"]:
        model = m.meta["scoring_model"]
        w = {c["id"]: weights.get(c["id"], c["weight"]) for c in model["criteria"]}
        ranking = score(model, w)
        comparison.append({"model": ref_record(g, m.stem), "weights": w, "ranking": [{**ref_record(g, n), "score": s} for n, s in ranking]})
        conflicts += score_conflicts(advice, tree_ids, m, ranking)

    principles = dict.fromkeys(n for o in [d, *logic["decision-tree"]] for n in targets(o.meta.get("depends-on"))
                               if (p := lookup(g, n)) and p.otype == "principle")
    principles |= dict.fromkeys(n for r in fired for n in targets(r.meta["rule"].get("because")))
    return {"decision": ref_record(g, d.stem), "decided_by": [ref_record(g, n) for n in targets(d.meta.get("decided-by"))],
            "complete": complete, "facts": facts, "advice": advice,
            "reasons": {"path": path, "rules": [ref_record(g, r.stem) for r in fired], "principles": [ref_record(g, n) for n in principles]},
            "comparison": comparison, "conflicts": conflicts,
            "missing_facts": [{"fact": f, "question": vocab[f]["question"], **m} for f, m in missing.items()],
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
    if args.json:
        print(json.dumps(r, indent=2, ensure_ascii=False, default=str))
        return code
    print(f"DECISION  {r['decision']['title']} [{r['decision']['id']}]")
    if r["reasons"]["path"]:
        print("\nYOUR SITUATION")
        for s in r["reasons"]["path"]:
            print(f"  {s['question']}  → {s['answer']}")
    if r["advice"]:
        print("\nADVICE" + ("" if r["complete"] else "  (provisional: a question is still open)"))
    for a in r["advice"]:
        print(f"  {a['label']}")
        for o in a["options"]:
            print(f"    {o['rank']}. {describe(g, o['title'])}")
            print(f"       because:  {'; '.join(f'''{b['title']} [{b['id']}]''' for b in o['because'])}")
            print(f"       trust:    {trust_text(o)}")
            for key, label in (("disadvantages", "downside:"), ("risks", "risk:    ")):
                for text in o.get(key) or []:
                    print(f"       {label} {text}")
        if not a["options"]:
            print(f"    because: {a['from']['title']} [{a['from']['id']}]")
        for o in a["avoid"]:
            print(f"    avoid: {describe(g, o['title'])}")
            for label, key in (("leads to", "consequences"), ("instead", "remediation")):
                for text in o.get(key) or []:
                    print(f"       {label}: {text}")
    if r["reasons"]["principles"]:
        print("\nPRINCIPLES\n" + "\n".join(f"  {p['title']} [{p['id']}]" for p in r["reasons"]["principles"]))
    for c in r["comparison"] if r["advice"] else []:
        print(f"\nSCORES  {c['model']['title']} [{c['model']['id']}], {c['model']['confidence']} confidence")
        print("\n".join(f"  {o['score']:5.1f}%  {o['title']} [{o['id']}]" for o in c["ranking"]))
    if r["conflicts"]:
        print("\nDISAGREEMENT\n" + "\n".join(f"  {' / '.join(c['between'])}: {c['text']}" for c in r["conflicts"]))
    for required, title in ((True, "NEXT QUESTION"), (False, "COULD ALSO MATTER")):
        qs = [q for q in r["missing_facts"] if q["required"] is required]
        if qs:
            print(f"\n{title}\n" + "\n".join(f"  {q['question']}\n    --fact {q['fact']}=<{'|'.join(q['answers'])}>" for q in qs))
    if r["unused_facts"]:
        print("\nNOT USED FOR THIS DECISION\n  " + ", ".join(r["unused_facts"]))
    who = " / ".join(p["title"] for p in r["decided_by"]) or "a person"
    print(f"\nThis is advice. The decision is taken by the {who} and recorded as an architecture decision.")
    return code
