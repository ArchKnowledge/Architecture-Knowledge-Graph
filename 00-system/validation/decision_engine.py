"""Decision engine: machine-readable decision trees, scoring models and recommendation rules.

Decision logic lives in the front matter of knowledge objects (not in prompts),
so it can be validated, executed, rendered and exported:

decision tree (`decision_logic`)
    start: q1
    nodes:    {q1: {fact: history.required, answers: {yes: {next: q2}, no: {outcome: none}}}}
    outcomes: {none: {label: ..., recommends: ["[[X]]"], avoid: ["[[Anti-pattern]]"]?, next: q9?}}
    `recommends` lists the main option first; companions or alternatives follow (`advise` ranks in this order)
    A node on a yes/no fact has the answers yes and no; on a choice, one answer per allowed value. A node on a
    number needs a test and has the answers yes and no: {fact: x.minutes, test: {at_most: 15}, answers: {yes: ..., no: ...}}.
    A test may also group the values of a choice: test: {in: [a, b]}.

scoring model (`scoring_model`)
    scale: {min: 1, max: 5}
    criteria: [{id, name, weight}]
    options:  [{option: "[[X]]", scores: {criterion-id: n}, because: {criterion-id: "one line"}, label: ...?, outcome: ...?, only_when: ...?}]
    `label` names a variant of an object, for example a style; `outcome` is the outcome of the tree that chooses it
    `only_when` holds conditions, as in a rule: without them the option would win a comparison that it has no place in

recommendation rule (`rule`)
    when:      [{fact: history.retroactive_corrections, equals: true}, ...]
    recommend: ["[[X]]"]
    because:   ["[[Principle]]"]
    operators: equals, not_equals, in (any fact); at_least, at_most (numbers)

Facts are declared in 00-system/taxonomy/decision-facts.yaml. Any fact may also be answered "unknown": the
engine then follows every answer that is still possible and says what each one would lead to.
"""
from __future__ import annotations

import functools
import json
import math
import re
import sys

import dakb

OPERATORS = {"equals", "not_equals", "in", "at_least", "at_most"}
NUMBER_OPERATORS = {"at_least", "at_most"}
UNKNOWN = "unknown"
FACTS_FILE = "00-system/taxonomy/decision-facts.yaml"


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


# --------------------------------------------------------------------------- facts
def allowed_answers(spec: dict) -> list[str]:
    """The answers to choose from; empty for a number."""
    return ["yes", "no"] if spec["type"] == "boolean" else [str(k) for k in spec.get("values") or {}]


def expected(spec: dict) -> str:
    """What a valid value looks like, for messages and prompts."""
    if spec["type"] != "number":
        return "|".join([*allowed_answers(spec), UNKNOWN])
    limits = [f"{word} {spec[k]}" for k, word in (("min", "from"), ("max", "to")) if k in spec]
    return f"a number of {' '.join([spec['unit'], *limits])}|{UNKNOWN}"


def read_value(fact: str, spec: dict, value):
    """A value as the engine uses it: bool, number, one of the allowed values, or UNKNOWN."""
    if value is None or str(value).strip().lower() == UNKNOWN:
        return UNKNOWN
    parsed = parse_value(value) if isinstance(value, str) else value
    if spec["type"] == "boolean" and isinstance(parsed, bool):
        return parsed
    if spec["type"] == "number" and isinstance(parsed, (int, float)) and not isinstance(parsed, bool) and math.isfinite(parsed) \
            and spec.get("min", parsed) <= parsed <= spec.get("max", parsed):
        return parsed
    if spec["type"] == "choice" and str(value).strip().lower() in allowed_answers(spec):
        return str(value).strip().lower()
    raise SystemExit(f"fact {fact} needs {expected(spec)}, not '{value}'")


def read_facts(facts: dict | None) -> dict:
    vocab = facts_vocabulary()
    unknown = sorted(set(facts or {}) - set(vocab))
    if unknown:
        raise SystemExit(f"unknown facts: {unknown} (see {FACTS_FILE})")
    return {k: read_value(k, vocab[k], val) for k, val in (facts or {}).items()}


def holds(cond: dict, value) -> bool | None:
    """Whether a condition holds for a value; None if the value is missing or unknown."""
    if value is None or value == UNKNOWN:
        return None
    op = next(k for k in cond if k in OPERATORS)
    return {"equals": lambda x: value == x, "not_equals": lambda x: value != x, "in": lambda x: value in x,
            "at_least": lambda x: value >= x, "at_most": lambda x: value <= x}[op](cond[op])


def question(fact: str, test: dict | None = None) -> str:
    """The question to ask; with a test, the question a tree node asks about it: '... (at most 15 minutes)'."""
    spec = facts_vocabulary()[fact]
    if not test:
        return spec["question"]
    op = next(k for k in test if k in OPERATORS)
    values = test[op] if isinstance(test[op], list) else [test[op]]
    names = " or ".join(str((spec.get("values") or {}).get(x, answer_key(x))) for x in values)
    return f"{spec['question']} ({'' if op in ('equals', 'in') else op.replace('_', ' ') + ' '}{names}{' ' + spec['unit'] if spec['type'] == 'number' else ''})"


def answer_label(fact: str, test: dict | None, answer: str) -> str:
    return answer if test else str((facts_vocabulary()[fact].get("values") or {}).get(answer, answer))


# --------------------------------------------------------------------------- validation
def check_vocabulary(v, facts: dict) -> None:
    for name, spec in facts.items():
        def bad(msg):
            v.err("E106-decision-facts", FACTS_FILE, f"fact '{name}': {msg}")
        kind = spec.get("type") if isinstance(spec, dict) else None
        if kind not in ("boolean", "choice", "number"):
            bad("type must be boolean, choice or number")
            continue
        if not spec.get("question"):
            bad("needs a question")
        if kind == "choice":
            values = spec.get("values")
            if not isinstance(values, dict) or len(values) < 2:
                bad("a choice needs values: at least two, each with a label")
            elif [k for k in values if not isinstance(k, str) or k != k.lower() or not isinstance(parse_value(k), str) or k == UNKNOWN]:
                bad("the values of a choice are lower-case words, not yes, no, a number or unknown")
        if kind == "number":
            if not spec.get("unit"):
                bad("a number needs a unit")
            if not spec.get("min", -math.inf) < spec.get("max", math.inf):
                bad("min must be below max")


def check_condition(cond: dict, spec: dict) -> str | None:
    """What is wrong with a condition on a declared fact, if anything."""
    ops = OPERATORS & set(cond)
    if len(ops) != 1:
        return f"needs exactly one operator of {sorted(OPERATORS)}"
    op = ops.pop()
    if op in NUMBER_OPERATORS and spec["type"] != "number":
        return f"{op} is for numbers only"
    if (op == "in") != isinstance(cond[op], list):
        return "`in` needs a list" if op == "in" else f"{op} needs one value"
    for x in cond[op] if op == "in" else [cond[op]]:
        fits = {"boolean": isinstance(x, bool), "choice": x in allowed_answers(spec),
                "number": isinstance(x, (int, float)) and not isinstance(x, bool)}[spec["type"]]
        if not fits:
            return f"'{x}' is not a value of this fact"
    return None


def check(v, objs) -> None:
    facts = facts_vocabulary()
    check_vocabulary(v, facts)
    facts = {k: s for k, s in facts.items() if isinstance(s, dict) and s.get("type") in ("boolean", "choice", "number")}
    for d in objs:
        m = d.meta
        check_no_anti_pattern(v, d)
        if d.otype == "decision-tree" and m.get("decision_logic") is not None:
            check_tree(v, d, m["decision_logic"], facts)
        if d.otype == "scoring-model":
            check_scoring(v, d, m.get("scoring_model"), facts)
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
            bad(f"node '{nid}': fact '{node.get('fact')}' is not in {FACTS_FILE}")
        answers = answers_of(node)
        if not answers:
            bad(f"node '{nid}' has no answers")
        elif node.get("fact") in facts:
            spec, test = facts[node["fact"]], node.get("test")
            wrong = check_condition(test, spec) if isinstance(test, dict) else "a number needs a test" if test or spec["type"] == "number" else None
            if wrong:
                bad(f"node '{nid}': {wrong}")
            wanted = ["yes", "no"] if test else allowed_answers(spec)
            if wanted and set(answers) != set(wanted):
                bad(f"node '{nid}' must have exactly the answers {wanted}")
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


def option_label(o: dict) -> str:
    """The name of a scored option: its label, for example a style of a pattern, or the title of its object."""
    return o.get("label") or next(iter(targets([o.get("option")])), "")


def check_scoring(v, d, model, facts) -> None:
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
    labels = [option_label(o) for o in model.get("options") or []]
    if len(set(labels)) != len(labels):
        bad("options for the same object need a different `label` each")
    for o in model.get("options") or []:
        names = targets([o.get("option")])
        because = o.get("because") or {}
        if silent := [c for c in ids if not str(because.get(c) or "").strip()]:
            bad(f"option {o.get('option')} needs a reason in `because` for the scores on {silent}")
        if extra := sorted(set(because) - set(ids)):
            bad(f"option {o.get('option')} gives reasons for unknown criteria {extra}")
        if len(names) != 1 or v.resolve(names[0]) is None:
            bad(f"option {o.get('option')!r} must be a wikilink to an existing object")
        sc = o.get("scores") or {}
        if set(sc) != set(ids):
            bad(f"option {o.get('option')} must score exactly the criteria {ids}")
        for k, val in sc.items():
            if not isinstance(val, (int, float)) or (isinstance(lo, (int, float)) and not lo <= val <= hi):
                bad(f"option {o.get('option')} score {k}={val} outside scale")
        for c in o.get("only_when") or []:
            if c.get("fact") not in facts:
                bad(f"option {o.get('option')}: `only_when` fact '{c.get('fact')}' not in decision-facts.yaml")
            elif wrong := check_condition(c, facts[c["fact"]]):
                bad(f"option {o.get('option')}: `only_when` {c!r}: {wrong}")


def check_rule(v, d, rule, facts) -> None:
    def bad(msg):
        v.err("E103-recommendation-rule", d, msg)
    if not isinstance(rule, dict) or not rule.get("when") or not rule.get("recommend"):
        return bad("rule needs when (conditions) and recommend")
    for c in rule["when"]:
        if c.get("fact") not in facts:
            bad(f"condition fact '{c.get('fact')}' not in decision-facts.yaml")
        elif wrong := check_condition(c, facts[c["fact"]]):
            bad(f"condition {c!r}: {wrong}")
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


def candidates(fact: str, conditions: list[dict]) -> list:
    """Values that stand for everything a fact can be. For a number: one per range that the conditions tell apart."""
    spec = facts_vocabulary()[fact]
    if spec["type"] != "number":
        return [True, False] if spec["type"] == "boolean" else allowed_answers(spec)
    limits = sorted({x for c in conditions for op in OPERATORS & set(c) for x in (c[op] if isinstance(c[op], list) else [c[op]])})
    if not limits:
        return [spec.get("min", 0)]
    points = [limits[0] - 1, *limits, *((a + b) / 2 for a, b in zip(limits, limits[1:])), limits[-1] + 1]
    return sorted({min(max(p, spec.get("min", p)), spec.get("max", p)) for p in points})


def conditions_on(fact: str, logics: list[dict], rules: list[dict] = ()) -> list[dict]:
    return [n["test"] for logic in logics for n in logic["nodes"].values() if n["fact"] == fact and n.get("test")] \
        + [c for r in rules for c in r["when"] if c["fact"] == fact]


def explore(logic: dict, facts: dict, answers: dict | None = None) -> list[dict]:
    """Walk the tree along every route the facts allow: one route, or more where a fact is unknown.

    A route: path [{node, fact, test, answer, assumed}], outcomes [(id, outcome, steps before it)] and
    stop: the node whose fact has not been given (None at the end of the tree).
    """
    def walk(node_id, facts, answers, assumed, path, found) -> list[dict]:
        while node_id:
            node = logic["nodes"][node_id]
            fact, test = node["fact"], node.get("test")
            value, given = facts.get(fact), answer_key(answers.get(node_id, ""))
            if value == UNKNOWN and not given or given == UNKNOWN:
                routes, rest = {}, {k: a for k, a in answers.items() if k != node_id}
                for x in candidates(fact, conditions_on(fact, [logic])):
                    for r in walk(node_id, {**facts, fact: x}, rest, assumed | {fact}, path, found):
                        routes.setdefault(tuple((s["node"], s["answer"]) for s in r["path"]), r)
                return list(routes.values())
            if value is None and not given:
                return [{"path": path, "outcomes": found, "stop": node_id}]
            key, options = given or answer_key(holds(test, value) if test else value), answers_of(node)
            if key not in options:
                raise SystemExit(f"answer '{key}' not valid for {node_id}; options: {[*options, UNKNOWN]}")
            path = [*path, {"node": node_id, "fact": fact, "test": test, "answer": key, "assumed": fact in assumed}]
            node_id = options[key].get("next")
            if "outcome" in options[key]:
                out = logic["outcomes"][options[key]["outcome"]]
                found = [*found, (options[key]["outcome"], out, len(path))]
                node_id = out.get("next")
        return [{"path": path, "outcomes": found, "stop": None}]

    return walk(logic["start"], facts, answers or {}, frozenset(), [], [])


def step_record(step: dict) -> dict:
    return {"fact": step["fact"], "question": question(step["fact"], step["test"]), "answer": answer_label(step["fact"], step["test"], step["answer"])}


def combine(routes: list[dict]) -> tuple[list[dict], list[dict], list[str]]:
    """What the routes have in common: the given answers, the outcomes and the nodes that still need an answer.

    `only_if` of an outcome is empty when it holds whatever the unknown facts are; otherwise it lists the
    alternative sets of answers that lead to it.
    """
    path, outcomes = {}, {}
    for r in routes:
        for s in r["path"]:
            if not s["assumed"]:
                path.setdefault(s["node"], {"node": s["node"], **step_record(s)})
        for oid, out, steps in r["outcomes"]:
            o = outcomes.setdefault(oid, {"id": oid, "outcome": out, "routes": 0, "only_if": []})
            o["routes"] += 1
            needs = [step_record(s) for s in r["path"][:steps] if s["assumed"]]
            if needs not in o["only_if"]:
                o["only_if"].append(needs)
    for o in outcomes.values():
        if o.pop("routes") == len(routes):
            o["only_if"] = []
    return list(path.values()), list(outcomes.values()), list(dict.fromkeys(r["stop"] for r in routes if r["stop"]))


def ask(fact: str, test: dict | None = None) -> dict:
    """A fact as a question to put to the user."""
    spec = facts_vocabulary()[fact]
    return {"fact": fact, "question": spec["question"], "type": spec["type"],
            **({k: spec[k] for k in ("unit", "min", "max") if k in spec} if spec["type"] == "number" else {"answers": allowed_answers(spec)}),
            **({"values": spec["values"]} if spec["type"] == "choice" else {})}


def longest_path(logic: dict) -> int:
    """The most questions a visitor can get: every fact is asked once."""
    return max(len({s["fact"] for s in r["path"]}) for r in explore(logic, {n["fact"]: UNKNOWN for n in logic["nodes"].values()}))


def portable_logic(logic: dict) -> dict:
    """A tree with everything needed to run it elsewhere: questions, answer labels and the values a fact can take.

    The website runs this in the browser (website/src/assets/decide.js).
    """
    return {"start": logic["start"],
            "facts": {f: {**ask(f), "candidates": candidates(f, conditions_on(f, [logic]))} for f in dict.fromkeys(n["fact"] for n in logic["nodes"].values())},
            "nodes": {nid: {"fact": n["fact"], "question": question(n["fact"], n.get("test")), "test": n.get("test"),
                            "answers": {a: {"label": answer_label(n["fact"], n.get("test"), a), **t} for a, t in answers_of(n).items()}}
                      for nid, n in logic["nodes"].items()},
            "outcomes": {oid: {"label": o["label"], "next": o.get("next")} for oid, o in logic["outcomes"].items()}}


def condition_text(only_if: list[list[dict]]) -> list[str]:
    """'only if ...' / 'or if ...' lines for an outcome that depends on unknown facts."""
    return [("only if " if i == 0 else "or if ") + " and ".join(f"{s['question']} → {s['answer']}" for s in needs) for i, needs in enumerate(only_if)]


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
    rec["example_products"] = [ref_record(g, o.stem) for o in g.docs if o.is_object and o.otype == "technology" and o.meta.get("lifecycle_status") != "end-of-support"
                               and d.stem.lower() in (t.lower() for t in targets(o.meta.get("implements")))]
    if d.meta.get("no_example_product"):
        rec["no_example_product"] = d.meta["no_example_product"]
    return rec


def decide(g, key: str, facts: dict | None = None, answers: dict | None = None) -> dict:
    """Walk a decision tree. The result is the contract for every consumer (CLI, site, API, MCP server)."""
    d = find_object(g, key)
    logic = d.meta.get("decision_logic")
    if d.otype != "decision-tree" or not logic:
        raise SystemExit(f"{d.stem} has no machine-readable decision_logic")
    path, outcomes, stops = combine(explore(logic, read_facts(facts), answers))
    return {"tree": ref_record(g, d.stem), "complete": not stops, "path": path,
            "outcomes": [{"id": o["id"], "label": o["outcome"]["label"], "only_if": o["only_if"],
                          "evaluate": [option_record(g, n) for n in targets(o["outcome"].get("recommends"))],
                          "avoid": [option_record(g, n) for n in targets(o["outcome"].get("avoid"))]} for o in outcomes],
            "next_question": {"node": stops[0], **ask(logic["nodes"][stops[0]]["fact"])} if stops else None}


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
        print(f"  answer with --fact {q['fact']}=<{expected(facts_vocabulary()[q['fact']])}>")
        return 2
    print("\nOUTCOME")
    for out in r["outcomes"]:
        print(f"  • {out['label']}")
        for text in condition_text(out["only_if"]):
            print(f"      {text}")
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


def score(model: dict, weights: dict | None = None) -> list[tuple[dict, float]]:
    """The options of a scoring model with their score in percent, highest first."""
    crit = model["criteria"]
    w = {c["id"]: float((weights or {}).get(c["id"], c["weight"])) for c in crit}
    total = sum(w.values()) or 1
    hi = model["scale"]["max"]
    res = []
    for o in model["options"]:
        s = sum(w[c] * o["scores"][c] for c in w) / (total * hi)
        res.append((o, round(100 * s, 1)))
    return sorted(res, key=lambda x: -x[1])


def fitting(model: dict, facts: dict | None = None) -> dict:
    """The model without the options that have no place in this situation: a condition is not met, or nobody asked about it."""
    facts = facts or {}
    return {**model, "options": [o for o in model["options"] if all(facts.get(c["fact"]) == UNKNOWN or holds(c, facts.get(c["fact"]))
                                                                   for c in o.get("only_when") or [])]}


def only_when_text(o: dict) -> str:
    """'<question> → yes' for an option that takes part under a condition, otherwise nothing."""
    vocab = facts_vocabulary()
    return " and ".join(f"{vocab[c['fact']]['question']} → {({True: 'yes', False: 'no'}.get(c[op], c[op]))}"
                        for c in o.get("only_when") or [] for op in sorted(OPERATORS & set(c)))


def weak_on(model: dict, o: dict, weights: dict) -> list[str]:
    """Criteria that count and on which the option has the lowest score there is. A total hides these."""
    return [c["name"] for c in model["criteria"] if o["scores"][c["id"]] == model["scale"]["min"] and weights[c["id"]] > 0]


def first_place(model: dict, weights: dict) -> dict:
    """Which options come first, and which criteria would change that if they counted twice as much."""
    def first(w: dict) -> list[str]:
        ranking = score(model, w)
        return sorted(option_label(o) for o, s in ranking if s == ranking[0][1])
    now = first(weights)
    doubled = {c["name"]: first({**weights, c["id"]: 2 * weights[c["id"]]}) for c in model["criteria"]}
    return {"options": now, "changes_if_doubled": [{"criterion": n, "options": f} for n, f in doubled.items() if f != now]}


def first_place_text(f: dict) -> str:
    changes = "; ".join(f"{' and '.join(c['options'])} if '{c['criterion']}' counts double" for c in f["changes_if_doubled"])
    return f"First: {' and '.join(f['options'])}." + (f" This changes to: {changes}." if changes else " Doubling any one criterion does not change this.")


def scored_option(g, o: dict) -> dict:
    """What a consumer needs to know about a scored option, including why it got its scores."""
    return {**ref_record(g, targets([o["option"]])[0]), **({"label": o["label"]} if o.get("label") else {}),
            "scores": o["scores"], "because": o["because"], **({"only_when": only_when_text(o)} if o.get("only_when") else {})}


def cmd_score(args) -> int:
    g = dakb.load_docs()
    d = find_object(g, args.model)
    model = d.meta.get("scoring_model")
    if not model:
        raise SystemExit(f"{d.stem} has no scoring_model")
    weights = {k: float(v) for k, v in parse_pairs(args.weight).items()}
    used = {c["id"]: weights.get(c["id"], c["weight"]) for c in model["criteria"]}
    if args.json:
        print(json.dumps({"model": ref_record(g, d.stem), "epistemic_status": d.meta.get("epistemic_status"),
                          "weights": {c["id"]: weights.get(c["id"], c["weight"]) for c in model["criteria"]},
                          "ranking": [{**scored_option(g, o), "score": pct, "weak_on": weak_on(model, o, used)} for o, pct in score(model, weights)],
                          "first_place": first_place(fitting(model), used)},
                         indent=2, ensure_ascii=False, default=str))
        return 0
    print(f"SCORING MODEL  {d.meta['title']} [{d.meta['id']}]  (confidence: {d.meta.get('confidence')}, {d.meta.get('epistemic_status')})")
    print("  weights: " + ", ".join(f"{c['id']}={weights.get(c['id'], c['weight'])}" for c in model["criteria"]))
    names = {c["id"]: c["name"] for c in model["criteria"]}
    for o, pct in score(model, weights):
        print(f"  {pct:5.1f}%  {o['label'] + ': ' if o.get('label') else ''}{describe(g, targets([o['option']])[0])}")
        if o.get("only_when"):
            print(f"            only when: {only_when_text(o)}")
        print("\n".join(f"            {o['scores'][c]} {names[c]}: {o['because'][c]}" for c in names))
    print(first_place_text(first_place(fitting(model), used)))
    print("Scores are expert judgement; adjust weights with --weight CRITERION=W to reflect your context.")
    return 0


def rule_applies(rule: dict, facts: dict) -> bool | None:
    """True or False; None when no known condition fails but a fact is still missing."""
    res = True
    for c in rule.get("when") or []:
        ok = holds(c, facts.get(c["fact"]))
        if ok is False:
            return False
        res = res if ok else None
    return res


def evaluate_rules(g, facts: dict) -> list:
    return [d for d in g.docs if d.is_object and d.otype == "recommendation-rule" and rule_applies(d.meta.get("rule") or {}, facts)]


def cmd_recommend(args) -> int:
    g = dakb.load_docs()
    facts = read_facts(parse_pairs(args.fact))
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


def without_score(d, by_title: dict) -> list[str]:
    """What the decision tree of the same decision names, but this scoring model does not compare. So a new option is never left out unnoticed."""
    trees = {t for a in targets(d.meta.get("supports")) if a in by_title for t in targets(by_title[a].meta.get("supported-by"))
             if t in by_title and by_title[t].otype == "decision-tree"}
    scored = {n for o in d.meta["scoring_model"]["options"] for n in targets([o.get("option")])}
    return sorted({n for t in trees for n in targets(by_title[t].meta.get("recommends")) if n in by_title and by_title[n].otype == "pattern"} - scored)


def render_markdown(d, by_title: dict | None = None) -> str | None:
    """Human-readable rendering of machine-readable logic (inserted by `dakb.py index`)."""
    m = d.meta
    if d.otype == "decision-tree" and m.get("decision_logic"):
        logic = m["decision_logic"]
        lines = []
        def node_md(nid, level, seen):
            node = logic["nodes"][nid]
            ind = "    " * level  # 4 spaces per level: CommonMark / Python-Markdown / Obsidian nesting
            lines.append(f"{ind}- **{nid}. {question(node['fact'], node.get('test'))}** `{node['fact']}`")
            for ans, tgt in answers_of(node).items():
                ans = answer_label(node["fact"], node.get("test"), ans)
                ans = ans.upper() if ans in ("yes", "no") else ans
                if "next" in tgt:
                    lines.append(f"{ind}    - **{ans}** →")
                    if tgt["next"] not in seen:
                        node_md(tgt["next"], level + 2, seen | {tgt["next"]})
                else:
                    out = logic["outcomes"][tgt["outcome"]]
                    recs = ", ".join(f"[[{n}]]" for n in targets(out.get("recommends")))
                    avoid = ", ".join(f"[[{n}]]" for n in targets(out.get("avoid")))
                    recs = "; ".join(x for x in (recs, avoid and f"**avoid** {avoid}") if x) or "—"
                    lines.append(f"{ind}    - **{ans}** → {out['label']}: {recs}")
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
        ranking = {option_label(o): pct for o, pct in score(model)}
        name = {option_label(o): f"{o['label']} ([[{targets([o['option']])[0]}]])" if o.get("label") else f"[[{targets([o['option']])[0]}]]" for o in model["options"]}
        rows = [f"| {name[option_label(o)]} | " + " | ".join(str(o["scores"][c["id"]]) for c in crit) + f" | {ranking[option_label(o)]}% |" for o in model["options"]]
        why = ["", "Why these scores:", ""] + [x for o in model["options"] for x in
               [f"- **{name[option_label(o)]}**", *(f"    - {c['name']}, {o['scores'][c['id']]}: {o['because'][c['id']]}" for c in crit)]]
        if special := [o for o in model["options"] if o.get("only_when")]:
            why += ["", "Only in some situations:", ""] + [f"- **{name[option_label(o)]}** takes part only when: {only_when_text(o)}" for o in special]
        if more := without_score(d, by_title or {}):
            why += ["", "Named by the decision tree, without a score here: " + ", ".join(f"[[{n}]]" for n in more) + "."]
        return "\n".join([head, sep] + rows + why) + f"\n\nScale {model['scale']['min']}–{model['scale']['max']}. Weighted score = Σ(weight × score) / (Σ weights × max).\n"
    if d.otype == "recommendation-rule" and m.get("rule"):
        rule = m["rule"]
        conds = "\n".join(f"  - `{c['fact']}` {op.replace('_', ' ')} `{c[op]}`" for c in rule["when"] for op in OPERATORS & set(c))
        recs = ", ".join(f"[[{n}]]" for n in targets(rule["recommend"]))
        because = ", ".join(f"[[{n}]]" for n in targets(rule.get("because"))) or "—"
        return f"- **IF** all of:\n{conds}\n- **THEN** recommend: {recs}\n- **BECAUSE**: {because}\n"
    if d.otype == "framework" and m.get("stages"):
        return "\n".join(f"{i}. **{s['name']}** — {s.get('question', '')}" + (f" *(output: {s['output']})*" if s.get("output") else "")
                         for i, s in enumerate(m["stages"], 1)) + "\n"
    if d.otype == "example" and m.get("steps"):
        lines = []
        for i, s in enumerate(m["steps"], 1):
            lines += [f"{i}. **[[{targets([s['decision']])[0]}]]**. {s['situation']}",
                      *(f"    - {question(f)} **{ {True: 'Yes', False: 'No'}.get(v, v) }**" for f, v in s["facts"].items()),
                      f"    - Advice: {', '.join(f'[[{a}]]' for a in s['advice']) or 'none yet'}"]
        return "\n".join(lines) + "\n"
    if d.otype == "assessment" and m.get("levels"):
        return "\n".join(f"| {l['level']} | **{l['name']}** | {l['description']} |" for l in m["levels"]).join(
            ["| Level | Name | Description |\n|---|---|---|\n", "\n"])
    return None


if __name__ == "__main__":
    sys.exit("use dakb.py advise | decide | score | recommend")
