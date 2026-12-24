"""Rules engine: machine-checkable architecture rules.

An architecture rule (type `architecture-rule`) carries a `rule` block:

    rule:
      scope: knowledge-graph          # what it is evaluated against today
      for_type: technology            # objects the rule applies to
      assert:
        relationship: implements      # seen from the object (inverse names allowed)
        min: 1
        target_types: [pattern]       # optional
      severity: warning               # warning | error

These rules are evaluated against this knowledge graph itself. Rules with `scope: architecture`
check the described architecture of an organisation instead: see conformance.py.
"""
from __future__ import annotations

from collections import defaultdict

import conformance
import dakb

SEVERITIES = {"warning", "error"}


def neighbours(cfg, graph) -> dict:
    """For every object: list of (relationship name from its perspective, other object)."""
    out = defaultdict(list)
    for s, r, t in graph.edges:
        out[s.rel].append((r, t))
        out[t.rel].append((cfg.relationships[r]["inverse"], s))
    return out


def rules(graph) -> list:
    """The rules about this graph itself."""
    return [d for d in graph.docs if d.is_object and d.otype == "architecture-rule" and (d.meta.get("rule") or {}).get("scope") != "architecture"]


def evaluate(v) -> list[tuple]:
    """Returns (rule doc, subject doc, message, severity) for every violation."""
    cfg, g = v.cfg, v.g
    nb = neighbours(cfg, g)
    violations = []
    for rd in rules(g):
        rule = rd.meta.get("rule") or {}
        a = rule.get("assert") or {}
        for d in g.docs:
            if not (d.is_object and d.otype == rule.get("for_type")):
                continue
            hits = [o for r, o in nb[d.rel] if r == a.get("relationship")
                    and (not a.get("target_types") or o.otype in a["target_types"])]
            if len(hits) < int(a.get("min", 1)):
                what = f"{a.get('relationship')} → {'/'.join(a.get('target_types') or ['any'])}"
                violations.append((rd, d, f"violates architecture rule [[{rd.stem}]] ({rd.meta['id']}): needs ≥{a.get('min', 1)} {what}, has {len(hits)}",
                                   rule.get("severity", "warning")))
    return violations


def check(v) -> None:
    cfg = v.cfg
    for rd in conformance.rules(v.g):
        wrong = conformance.rule_problem(rd.meta["rule"])
        if wrong:
            v.err("E100-architecture-rule", rd, wrong)
    for rd in rules(v.g):
        rule = rd.meta.get("rule")
        a = (rule or {}).get("assert") or {}
        if not isinstance(rule, dict) or rule.get("for_type") not in cfg.types or a.get("relationship") not in cfg.relationships \
                or rule.get("severity", "warning") not in SEVERITIES \
                or any(t not in cfg.types for t in a.get("target_types") or []):
            v.err("E100-architecture-rule", rd, "rule needs for_type (object type), assert.relationship (vocabulary), optional target_types (types), severity warning|error")
            return
    for rd, d, msg, sev in evaluate(v):
        (v.err if sev == "error" else v.warn)("E100-architecture-rule" if sev == "error" else "W100-architecture-rule", d, msg)


def cmd_rules(args) -> int:
    cfg, g = dakb.Config(), dakb.load_docs()
    v = dakb.Validator(cfg, g, None, dakb.dt.date.today())
    v.run()
    rs = rules(g)
    viol = evaluate(v)
    print(f"ARCHITECTURE RULES  {len(rs)} rules evaluated against the knowledge graph")
    for rd in rs:
        mine = [x for x in viol if x[0] is rd]
        print(f"  {'✓' if not mine else '✗'} {rd.meta['id']}  {rd.meta['title']}  ({len(mine)} violation(s))")
        for _, d, msg, sev in mine:
            print(f"      {sev.upper()}: {d.meta['title']} — {msg}")
    return 1 if any(s == "error" for *_, s in viol) else 0
