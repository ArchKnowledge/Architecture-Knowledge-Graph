"""Decision engine: machine-readable decision trees, scoring models and recommendation rules.

Decision logic lives in the front matter of knowledge objects (not in prompts),
so it can be validated, executed, rendered and exported:

decision tree (`decision_logic`)
    start: q1
    nodes:    {q1: {fact: history.required, answers: {yes: {next: q2}, no: {outcome: none}}}}
    outcomes: {none: {label: ..., recommends: ["[[X]]"], avoid: ["[[Anti-pattern]]"]?, next: q9?}}
    `recommends` lists the main option first; companions or alternatives follow (`advise` ranks in this order)

scoring model (`scoring_model`)
    scale: {min: 1, max: 5}
    criteria: [{id, name, weight}]
    options:  [{option: "[[X]]", scores: {criterion-id: n}}]

recommendation rule (`rule`)
    when:      [{fact: history.retroactive_corrections, equals: true}, ...]
    recommend: ["[[X]]"]
    because:   ["[[Principle]]"]
"""
from __future__ import annotations

import functools
import json
import re
import sys

import dakb

OPERATORS = {"equals", "not_equals", "in"}


@functools.lru_cache(maxsize=1)
def facts_vocabulary() -> dict:
    return dakb.load_yaml(dakb.SYSTEM / "taxonomy" / "decision-facts.yaml")["facts"]


def parse_value(raw: str):
    low = raw.strip().lower()
    if low in ("true", "yes", "y"):
        return True
    if low in ("false", "no", "n"):
        return False
    try:
        return float(raw) if "." in raw else int(raw)
    except ValueError:
        return raw


def answer_key(value) -> str:
    return "yes" if value is True else "no" if value is False else str(value)


def answers_of(node: dict) -> dict:
    """Answer keys normalised to strings (YAML 1.1 reads bare yes/no as booleans)."""
    return {answer_key(k) if isinstance(k, bool) else str(k): v for k, v in (node.get("answers") or {}).items()}


def targets(items) -> list[str]:
    return [n for it in (items or []) for n in dakb.link_targets(it)]


# --------------------------------------------------------------------------- validation
def check(v, objs) -> None:
    facts = facts_vocabulary()
    for d in objs:
        m = d.meta
        check_no_anti_pattern(v, d)
        if d.otype == "decision-tree" and m.get("decision_logic") is not None:
            check_tree(v, d, m["decision_logic"], facts)
        if d.otype == "scoring-model":
            check_scoring(v, d, m.get("scoring_model"))
        if d.otype == "recommendation-rule":
            check_rule(v, d, m.get("rule"), facts)
        if d.otype == "framework" and m.get("stages") is not None:
            if not isinstance(m["stages"], list) or not all(isinstance(s, dict) and s.get("id") and s.get("name") for s in m["stages"]):
                v.err("E101-decision-logic", d, "stages must be a list of {id, name, ...}")


def check_no_anti_pattern(v, d) -> None:
    """Software takes a recommendation as advice, so nothing may recommend an anti-pattern."""
    m = d.meta
    logic, rule, model = (m.get(k) if isinstance(m.get(k), dict) else {} for k in ("decision_logic", "rule", "scoring_model"))
    places = [("`recommends`", m.get("recommends")), ("rule", rule.get("recommend")),
              ("scoring model", [o.get("option") for o in model.get("options") or [] if isinstance(o, dict)])]
    places += [(f"outcome '{oid}'", out.get("recommends")) for oid, out in (logic.get("outcomes") or {}).items() if isinstance(out, dict)]
    for where, items in places:
        for name in targets(items):
            tgt = v.resolve(name)
            if tgt is not None and tgt.is_object and tgt.otype == "anti-pattern":
                v.err("E105-recommends-anti-pattern", d, f"{where} recommends the anti-pattern [[{name}]]; use `avoid` / `warns-against`")
    if d.otype == "anti-pattern" and m.get("recommended-by"):
        v.err("E105-recommends-anti-pattern", d, "an anti-pattern cannot be `recommended-by` anything; use `warned-against-by`")


def check_tree(v, d, logic, facts) -> None:
    def bad(msg):
        v.err("E101-decision-logic", d, msg)
    if not isinstance(logic, dict) or "start" not in logic or not isinstance(logic.get("nodes"), dict):
        return bad("decision_logic needs start, nodes and outcomes")
    nodes, outcomes = logic["nodes"], logic.get("outcomes") or {}
    if logic["start"] not in nodes:
        bad(f"start node '{logic['start']}' does not exist")
    edges = {}
    for nid, node in nodes.items():
        if node.get("fact") not in facts:
            bad(f"node '{nid}': fact '{node.get('fact')}' is not in 00-system/taxonomy/decision-facts.yaml")
        answers = answers_of(node)
        if not answers:
            bad(f"node '{nid}' has no answers")
        succ = []
        for ans, tgt in answers.items():
            if not isinstance(tgt, dict) or len({"next", "outcome"} & set(tgt)) != 1:
                bad(f"node '{nid}' answer '{ans}' needs exactly one of next / outcome")
                continue
            if "next" in tgt:
                if tgt["next"] not in nodes:
                    bad(f"node '{nid}' answer '{ans}': next node '{tgt['next']}' does not exist")
                succ.append(("n", tgt["next"]))
            else:
                if tgt["outcome"] not in outcomes:
                    bad(f"node '{nid}' answer '{ans}': outcome '{tgt['outcome']}' does not exist")
                succ.append(("o", tgt["outcome"]))
        edges[("n", nid)] = succ
    for oid, out in outcomes.items():
        if not isinstance(out, dict) or not out.get("label"):
            bad(f"outcome '{oid}' needs a label")
            continue
        for key, rel in (("recommends", "recommends"), ("avoid", "warns-against")):
            linked = {t.lower() for t in targets(d.meta.get(rel))}
            for name in targets(out.get(key)):
                tgt = v.resolve(name)
                if tgt is None or not tgt.is_object:
                    bad(f"outcome '{oid}' {key} [[{name}]] which is not a knowledge object")
                elif key == "avoid" and tgt.otype != "anti-pattern":
                    bad(f"outcome '{oid}' avoid [[{name}]]: only anti-patterns can be avoided, not type '{tgt.otype}'")
                elif name.lower() not in linked:
                    v.warn("W101-logic-not-in-graph", d, f"outcome '{oid}' {key} [[{name}]] but the object has no `{rel}` relationship to it")
        if out.get("next"):
            if out["next"] not in nodes:
                bad(f"outcome '{oid}': next node '{out['next']}' does not exist")
            edges[("o", oid)] = [("n", out["next"])]
    # reachability and cycles
    seen, stack = set(), set()
    def walk(n):
        if n in stack:
            bad(f"decision logic contains a cycle at {n[1]}")
            return
        if n in seen:
            return
        seen.add(n); stack.add(n)
        for s in edges.get(n, []):
            walk(s)
        stack.discard(n)
    walk(("n", logic["start"]))
    for nid in nodes:
        if ("n", nid) not in seen:
            bad(f"node '{nid}' is unreachable from start")
    for oid in outcomes:
        if ("o", oid) not in seen:
            bad(f"outcome '{oid}' is unreachable from start")


def check_scoring(v, d, model) -> None:
    def bad(msg):
        v.err("E102-scoring-model", d, msg)
    if not isinstance(model, dict):
        return bad("scoring_model is required: scale, criteria, options")
    scale = model.get("scale") or {}
    lo, hi = scale.get("min"), scale.get("max")
    if not isinstance(lo, (int, float)) or not isinstance(hi, (int, float)) or lo >= hi:
        bad("scale needs numeric min < max")
    crit = model.get("criteria") or []
    ids = [c.get("id") for c in crit]
    if not crit or len(set(ids)) != len(ids):
        bad("criteria must be a non-empty list with unique ids")
    for c in crit:
        if not isinstance(c.get("weight"), (int, float)) or c["weight"] <= 0 or not c.get("name"):
            bad(f"criterion {c.get('id')} needs a name and a positive weight")
    for o in model.get("options") or []:
        names = targets([o.get("option")])
        if len(names) != 1 or v.resolve(names[0]) is None:
            bad(f"option {o.get('option')!r} must be a wikilink to an existing object")
        sc = o.get("scores") or {}
        if set(sc) != set(ids):
            bad(f"option {o.get('option')} must score exactly the criteria {ids}")
        for k, val in sc.items():
            if not isinstance(val, (int, float)) or (isinstance(lo, (int, float)) and not lo <= val <= hi):
                bad(f"option {o.get('option')} score {k}={val} outside scale")


def check_rule(v, d, rule, facts) -> None:
    def bad(msg):
        v.err("E103-recommendation-rule", d, msg)
    if not isinstance(rule, dict) or not rule.get("when") or not rule.get("recommend"):
        return bad("rule needs when (conditions) and recommend")
    for c in rule["when"]:
        if c.get("fact") not in facts:
            bad(f"condition fact '{c.get('fact')}' not in decision-facts.yaml")
        if len(OPERATORS & set(c)) != 1:
            bad(f"condition {c!r} needs exactly one operator of {sorted(OPERATORS)}")
    for name in targets(rule["recommend"]) + targets(rule.get("because")):
        if v.resolve(name) is None:
            bad(f"[[{name}]] does not resolve")


# --------------------------------------------------------------------------- evaluation
def find_object(g, key: str):
    key_l = key.lower()
    for d in g.docs:
        if d.is_object and (str(d.meta.get("id", "")).lower() == key_l or d.stem.lower() == key_l):
            return d
    raise SystemExit(f"no knowledge object with id or title '{key}'")


def describe(g, name: str) -> str:
    hits = g.by_stem.get(name.lower()) or []
    if not hits or not hits[0].is_object:
        return name
    m = hits[0].meta
    return f"{m['title']} [{m['id']}, {m['type']}, {m['status']}]"


def parse_pairs(pairs) -> dict:
    out = {}
    for p in pairs or []:
        k, _, val = p.partition("=")
        out[k.strip()] = parse_value(val)
    return out


def run_tree(logic: dict, facts: dict, answers: dict):
    """Walk the tree. Returns (path, recommendations, missing_node_or_None)."""
    path, recs, node_id = [], [], logic["start"]
    while node_id:
        node = logic["nodes"][node_id]
        if node_id in answers:
            val = answers[node_id]
        elif node["fact"] in facts:
            val = facts[node["fact"]]
        else:
            return path, recs, (node_id, node)
        key = answer_key(val)
        options = answers_of(node)
        if key not in options:
            raise SystemExit(f"answer '{key}' not valid for {node_id}; options: {list(options)}")
        path.append((node_id, node, key))
        tgt = options[key]
        if "next" in tgt:
            node_id = tgt["next"]
            continue
        out = logic["outcomes"][tgt["outcome"]]
        recs.append((tgt["outcome"], out))
        node_id = out.get("next")
    return path, recs, None


def ref_record(g, name: str) -> dict:
    """What a consumer needs to judge a referenced object, including how far it can be trusted."""
    hits = g.by_stem.get(name.lower()) or []
    if not hits or not hits[0].is_object:
        return {"title": name}
    m = hits[0].meta
    return {k: m.get(k) for k in ("id", "title", "type", "status", "authority", "confidence")}


def section_items(d, heading: str) -> list[str]:
    """The bullet points of a `## heading` section as plain text (wikilinks become their label)."""
    m = re.search(rf"^## {re.escape(heading)}[ \t]*\n(.*?)(?=^## |\Z)", d.body, re.M | re.S)
    items = re.findall(r"^[-*] (.+)", m[1], re.M) if m else []
    return [re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", i).strip() for i in items]


# what an option costs or an anti-pattern causes: result key -> section of the object's text
CONSEQUENCES = {"anti-pattern": {"consequences": "Consequences", "remediation": "Remediation"}}
OPTION_CONSEQUENCES = {"disadvantages": "Disadvantages", "risks": "Risks"}


def option_record(g, name: str) -> dict:
    """ref_record plus the consequences of choosing (or, for an anti-pattern, of falling into) it."""
    rec = ref_record(g, name)
    hits = g.by_stem.get(name.lower()) or []
    if not hits or not hits[0].is_object:
        return rec
    d = hits[0]
    for key, heading in CONSEQUENCES.get(d.otype, OPTION_CONSEQUENCES).items():
        rec[key] = section_items(d, heading)
    mitigations = targets(d.meta.get("mitigated-by"))
    mitigations += [o.stem for o in g.docs if o.is_object and d.stem.lower() in (t.lower() for t in targets(o.meta.get("mitigates")))]
    rec["mitigated_by"] = [ref_record(g, n) for n in dict.fromkeys(mitigations)]
    return rec


def decide(g, key: str, facts: dict | None = None, answers: dict | None = None) -> dict:
    """Walk a decision tree. The result is the contract for every consumer (CLI, site, API, MCP server)."""
    d = find_object(g, key)
    logic = d.meta.get("decision_logic")
    if d.otype != "decision-tree" or not logic:
        raise SystemExit(f"{d.stem} has no machine-readable decision_logic")
    vocab = facts_vocabulary()
    path, recs, missing = run_tree(logic, facts or {}, answers or {})
    res = {"tree": ref_record(g, d.stem), "complete": missing is None,
           "path": [{"node": n, "fact": node["fact"], "question": vocab[node["fact"]]["question"], "answer": a} for n, node, a in path],
           "outcomes": [{"id": oid, "label": out["label"], "evaluate": [option_record(g, n) for n in targets(out.get("recommends"))],
                         "avoid": [option_record(g, n) for n in targets(out.get("avoid"))]}
                        for oid, out in recs],
           "next_question": None}
    if missing:
        nid, node = missing
        res["next_question"] = {"node": nid, "fact": node["fact"], "question": vocab[node["fact"]]["question"],
                                "answers": list(answers_of(node))}
    return res


def cmd_decide(args) -> int:
    g = dakb.load_docs()
    r = decide(g, args.tree, parse_pairs(args.fact), parse_pairs(args.answer))
    if args.json:
        print(json.dumps(r, indent=2, ensure_ascii=False, default=str))
        return 0 if r["complete"] else 2
    print(f"DECISION TREE  {r['tree']['title']} [{r['tree']['id']}]")
    for step in r["path"]:
        print(f"  {step['node']}: {step['question']}  → {step['answer']}")
    if not r["complete"]:
        q = r["next_question"]
        print(f"\nNEXT QUESTION  {q['node']}: {q['question']}")
        print(f"  answer with --answer {q['node']}=<{'|'.join(q['answers'])}>  or  --fact {q['fact']}=<true|false>")
        return 2
    print("\nOUTCOME")
    for out in r["outcomes"]:
        print(f"  • {out['label']}")
        for o in out["evaluate"]:
            print(f"      evaluate: {describe(g, o['title'])}")
            for text in o.get("risks") or []:
                print(f"        risk: {text}")
        for o in out["avoid"]:
            print(f"      avoid:    {describe(g, o['title'])}")
            for label, key in (("leads to", "consequences"), ("instead", "remediation")):
                for text in o.get(key) or []:
                    print(f"        {label}: {text}")
    print("\nThe tree recommends options to evaluate; the decision itself is recorded as an architecture decision.")
    return 0


def score(model: dict, weights: dict | None = None) -> list[tuple[str, float]]:
    crit = model["criteria"]
    w = {c["id"]: float((weights or {}).get(c["id"], c["weight"])) for c in crit}
    total = sum(w.values()) or 1
    hi = model["scale"]["max"]
    res = []
    for o in model["options"]:
        s = sum(w[c] * o["scores"][c] for c in w) / (total * hi)
        res.append((targets([o["option"]])[0], round(100 * s, 1)))
    return sorted(res, key=lambda x: -x[1])


def cmd_score(args) -> int:
    g = dakb.load_docs()
    d = find_object(g, args.model)
    model = d.meta.get("scoring_model")
    if not model:
        raise SystemExit(f"{d.stem} has no scoring_model")
    weights = {k: float(v) for k, v in parse_pairs(args.weight).items()}
    if args.json:
        print(json.dumps({"model": ref_record(g, d.stem), "epistemic_status": d.meta.get("epistemic_status"),
                          "weights": {c["id"]: weights.get(c["id"], c["weight"]) for c in model["criteria"]},
                          "ranking": [{**ref_record(g, n), "score": pct} for n, pct in score(model, weights)]},
                         indent=2, ensure_ascii=False, default=str))
        return 0
    print(f"SCORING MODEL  {d.meta['title']} [{d.meta['id']}]  (confidence: {d.meta.get('confidence')}, {d.meta.get('epistemic_status')})")
    print("  weights: " + ", ".join(f"{c['id']}={weights.get(c['id'], c['weight'])}" for c in model["criteria"]))
    for name, pct in score(model, weights):
        print(f"  {pct:5.1f}%  {describe(g, name)}")
    print("Scores are expert judgement; adjust weights with --weight CRITERION=W to reflect your context.")
    return 0


def rule_applies(rule: dict, facts: dict) -> bool | None:
    """True or False; None when no known condition fails but a fact is still missing."""
    res = True
    for c in rule.get("when") or []:
        val = facts.get(c["fact"])
        if val is None:
            res = None
        elif not (val == c["equals"] if "equals" in c else val != c["not_equals"] if "not_equals" in c else val in c["in"]):
            return False
    return res


def evaluate_rules(g, facts: dict) -> list:
    return [d for d in g.docs if d.is_object and d.otype == "recommendation-rule" and rule_applies(d.meta.get("rule") or {}, facts)]


def cmd_recommend(args) -> int:
    g = dakb.load_docs()
    facts = parse_pairs(args.fact)
    unknown = set(facts) - set(facts_vocabulary())
    if unknown:
        raise SystemExit(f"unknown facts: {sorted(unknown)} (see 00-system/taxonomy/decision-facts.yaml)")
    fired = evaluate_rules(g, facts)
    if args.json:
        print(json.dumps({"facts": facts, "recommendations": [
            {"rule": ref_record(g, d.stem), "recommend": [ref_record(g, n) for n in targets(d.meta["rule"]["recommend"])],
             "because": [ref_record(g, n) for n in targets(d.meta["rule"].get("because"))]} for d in fired]},
            indent=2, ensure_ascii=False, default=str))
        return 0
    print("RECOMMENDATIONS")
    if not fired:
        print("  no recommendation rule applies to these facts")
    for d in fired:
        rule = d.meta["rule"]
        print(f"  • {d.meta['title']} [{d.meta['id']}, status {d.meta['status']}]")
        for name in targets(rule["recommend"]):
            print(f"      recommend: {describe(g, name)}")
        for name in targets(rule.get("because")):
            print(f"      because:   {describe(g, name)}")
    return 0


def render_markdown(d) -> str | None:
    """Human-readable rendering of machine-readable logic (inserted by `dakb.py index`)."""
    m = d.meta
    vocab = facts_vocabulary()
    if d.otype == "decision-tree" and m.get("decision_logic"):
        logic = m["decision_logic"]
        lines = []
        def node_md(nid, level, seen):
            node = logic["nodes"][nid]
            ind = "    " * level  # 4 spaces per level: CommonMark / Python-Markdown / Obsidian nesting
            lines.append(f"{ind}- **{nid}. {vocab[node['fact']]['question']}** `{node['fact']}`")
            for ans, tgt in answers_of(node).items():
                if "next" in tgt:
                    lines.append(f"{ind}    - **{ans.upper()}** →")
                    if tgt["next"] not in seen:
                        node_md(tgt["next"], level + 2, seen | {tgt["next"]})
                else:
                    out = logic["outcomes"][tgt["outcome"]]
                    recs = ", ".join(f"[[{n}]]" for n in targets(out.get("recommends")))
                    avoid = ", ".join(f"[[{n}]]" for n in targets(out.get("avoid")))
                    recs = "; ".join(x for x in (recs, avoid and f"**avoid** {avoid}") if x) or "—"
                    lines.append(f"{ind}    - **{ans.upper()}** → {out['label']}: {recs}")
                    if out.get("next"):
                        lines.append(f"{ind}        - then:")
                        node_md(out["next"], level + 3, seen | {out["next"]})
        node_md(logic["start"], 0, {logic["start"]})
        return "\n".join(lines) + "\n"
    if d.otype == "scoring-model" and m.get("scoring_model"):
        model = m["scoring_model"]
        crit = model["criteria"]
        head = "| Option | " + " | ".join(f"{c['name']} (w{c['weight']})" for c in crit) + " | Weighted |"
        sep = "|---|" + "---|" * len(crit) + "---|"
        ranking = dict(score(model))
        rows = [f"| [[{targets([o['option']])[0]}]] | " + " | ".join(str(o["scores"][c["id"]]) for c in crit)
                + f" | {ranking[targets([o['option']])[0]]}% |" for o in model["options"]]
        return "\n".join([head, sep] + rows) + f"\n\nScale {model['scale']['min']}–{model['scale']['max']}. Weighted score = Σ(weight × score) / (Σ weights × max).\n"
    if d.otype == "recommendation-rule" and m.get("rule"):
        rule = m["rule"]
        conds = "\n".join(f"  - `{c['fact']}` {next(k for k in OPERATORS if k in c).replace('_', ' ')} `{c.get('equals', c.get('not_equals', c.get('in')))}`" for c in rule["when"])
        recs = ", ".join(f"[[{n}]]" for n in targets(rule["recommend"]))
        because = ", ".join(f"[[{n}]]" for n in targets(rule.get("because"))) or "—"
        return f"- **IF** all of:\n{conds}\n- **THEN** recommend: {recs}\n- **BECAUSE**: {because}\n"
    if d.otype == "framework" and m.get("stages"):
        return "\n".join(f"{i}. **{s['name']}** — {s.get('question', '')}" + (f" *(output: {s['output']})*" if s.get("output") else "")
                         for i, s in enumerate(m["stages"], 1)) + "\n"
    if d.otype == "assessment" and m.get("levels"):
        return "\n".join(f"| {l['level']} | **{l['name']}** | {l['description']} |" for l in m["levels"]).join(
            ["| Level | Name | Description |\n|---|---|---|\n", "\n"])
    return None


if __name__ == "__main__":
    sys.exit("use dakb.py advise | decide | score | recommend")
