#!/usr/bin/env python3
"""Tests for the dakb tooling.

Run: python 00-system/validation/test_dakb.py

1. Seeded-fault cases: each fixture must trigger the expected rule code.
2. Clean cases: correct fixtures must NOT trigger the listed codes (guards against over-blocking).
3. Engine tests against the real repository (decision engine, rules engine, generators, website).
4. Meta-test: every rule code the code can emit is documented in rules.yaml.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import textwrap
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml

HERE = Path(__file__).resolve()
sys.path.insert(0, str(HERE.parent))
REPO = HERE.parents[2]
TOOL = HERE.parent / "dakb.py"

BASE = """\
---
id: {id}
type: {type}
title: {title}
domain: Foundations
layer: {layer}
status: {status}
quality: {quality}
confidence: high
epistemic_status: common-practice
maturity: 1
owner: {owner}
reviewer: {owner}
authority: {authority}
version: 0.1.0
created: 2026-01-01
updated: 2026-01-01
review_cycle: semiannual
review_date: 2026-06-01
sources: []
evidence: {evidence}
definition: A test concept.
summary: A test object.
{extra}
---
## Definition
x
## Explanation
{body}
## Distinctions
x
## Examples
x
"""


def obj(title, id, status="proposed", quality="draft", owner="unassigned", extra="", body="x",
        type="concept", layer="[conceptual]", authority="unreviewed", evidence="[]"):
    text = BASE.format(title=title, id=id, status=status, quality=quality, owner=owner, extra=extra, body=body,
                       type=type, layer=layer, authority=authority, evidence=evidence)
    if type != "concept":
        text = text.replace("definition: A test concept.\n", "").replace("maturity: 1\n", "")
    else:
        text = text.replace("summary: A test object.\n", "")
    return title, text


APPROVED = dict(status="approved", owner="carol", authority="domain-owner", evidence='[{type: review, ref: "PR 1"}]')


def record(obj_id="DA-CON-9001", decisions=None, proposed="@alice", to="approved", frm="validated", kind="approval"):
    decisions = decisions if decisions is not None else [{"level": "semantic", "decision": "approved", "role": "data-owner", "decided_by": "@bob"}]
    return ("records/GR-0001.yaml", yaml.safe_dump({
        "id": "GR-0001", "kind": kind, "object": obj_id, "object_version": "0.1.0",
        "transition": {"from": frm, "to": to}, "date": "2026-01-02", "proposed_by": proposed,
        "change_ref": "PR 1", "decisions": decisions}))


ROLES_WITH_BOB = ("roles", {"data-owner": ["bob"], "data-architect": ["dave"]})

TREE = """decision_logic:
  start: q1
  nodes:
    q1: {{fact: {fact}, answers: {{"yes": {{outcome: a}}, "no": {{outcome: b}}}}}}
  outcomes:
    a: {{label: A, recommends: ["[[B]]"]}}
    b: {{label: B, recommends: []}}
recommends: ["[[B]]"]"""

CASES = {
    # structure / metadata / taxonomy
    "E046-broken-link": [obj("A", "DA-CON-9001", body="see [[Nowhere]]")],
    "E041-broken-relationship": [obj("A", "DA-CON-9001", extra='related-to: ["[[Nowhere]]"]')],
    "E011-duplicate-id": [obj("A", "DA-CON-9001"), obj("B", "DA-CON-9001")],
    "E023-id-prefix": [obj("A", "DA-PAT-9001")],
    "E021-no-id": [obj("A", "")],
    "E028-invalid-value": [obj("A", "DA-CON-9001", status="done")],
    "E032-unknown-key": [obj("A", "DA-CON-9001", extra='relates: ["[[B]]"]'), obj("B", "DA-CON-9002")],
    "E026-title-filename": [("A", obj("Other", "DA-CON-9001")[1])],
    "E031-sources-format": [obj("A", "DA-CON-9001", evidence="[{type: rumour}]")],
    # relationships
    "E048-relationship-direction": [obj("A", "DA-CON-9001", extra='owned-by: ["[[B]]"]'), obj("B", "DA-CON-9002")],
    "E049-relationship-cycle": [obj("A", "DA-CON-9001", extra='specializes: ["[[B]]"]'), obj("B", "DA-CON-9002", extra='specializes: ["[[A]]"]')],
    "W041-orphan": [obj("A", "DA-CON-9001")],
    "W043-parallel-edges": [obj("A", "DA-CON-9001", extra='constrained-by: ["[[B]]"]'), obj("B", "DA-CON-9002", extra='applies-to: ["[[A]]"]')],
    # terminology / quality
    "W050-forbidden-term": [obj("A", "DA-CON-9001", body="We call it meta-data here.")],
    "W011-label-collision": [obj("A", "DA-CON-9001", extra="aliases: [B]"), obj("B", "DA-CON-9002", extra='related-to: ["[[A]]"]')],
    "W012-likely-duplicate": [obj("Data Quality Rules", "DA-CON-9001", extra='related-to: ["[[Data Quality Rule]]"]'), obj("Data Quality Rule", "DA-CON-9002")],
    "W031-review-cycle": [("A", obj("A", "DA-CON-9001")[1].replace("review_cycle: semiannual", "review_cycle: quarterly"))],
    # governance
    "E060-no-owner": [obj("A", "DA-CON-9001", status="under-review")],
    "E070-quality-status": [obj("A", "DA-CON-9001", quality="authoritative", owner="Jane")],
    "E092-unapproved-status": [obj("A", "DA-CON-9001", **APPROVED)],
    "E093-authority": [obj("A", "DA-CON-9001", **{**APPROVED, "authority": "unreviewed"}), record(), ROLES_WITH_BOB],
    "E094-no-evidence": [obj("A", "DA-CON-9001", status="validated", owner="carol")],
    "E095-missing-level-decision": [obj("A", "DA-CON-9001", layer="[conceptual, logical]", **APPROVED), record(), ROLES_WITH_BOB],
    "E096-separation-of-duties": [obj("A", "DA-CON-9001", **APPROVED), record(proposed="@bob"), ROLES_WITH_BOB],
    "E097-decision-rights": [obj("A", "DA-CON-9001", **APPROVED), record()],
    "E099-invalid-record": [obj("A", "DA-CON-9001"), record(obj_id="DA-CON-9999")],
    "E104-governance-rule-ref": [obj("R", "DA-GRL-9001", type="governance-rule", extra="rule_ref: AR-999")],
    # decision logic
    "E101-decision-logic": [obj("T", "DA-DTR-9001", type="decision-tree", extra=TREE.format(fact="no.such.fact")), obj("B", "DA-CON-9002")],
    "W101-logic-not-in-graph": [obj("T", "DA-DTR-9001", type="decision-tree", extra=TREE.format(fact="history.required").replace('recommends: ["[[B]]"]\n', "").rsplit("\n", 1)[0] + '\nrelated-to: ["[[B]]"]'), obj("B", "DA-CON-9002")],
    "E105-recommends-anti-pattern": [obj("T", "DA-DTR-9001", type="decision-tree", extra=TREE.format(fact="history.required")), obj("B", "DA-APT-9002", type="anti-pattern")],
    "only anti-patterns can be avoided": [obj("T", "DA-DTR-9001", type="decision-tree", extra=TREE.format(fact="history.required").replace("recommends: []", 'recommends: [], avoid: ["[[B]]"]')), obj("B", "DA-CON-9002")],
    "E102-scoring-model": [obj("S", "DA-SCM-9001", type="scoring-model", extra='scoring_model: {scale: {min: 1, max: 5}, criteria: [{id: c, name: C, weight: 1}], options: [{option: "[[B]]", scores: {}}]}\nassesses: ["[[B]]"]'), obj("B", "DA-CON-9002")],
    "E103-recommendation-rule": [obj("R", "DA-RRL-9001", type="recommendation-rule", extra='rule: {when: [{fact: nope, equals: true}], recommend: ["[[B]]"]}\nrecommends: ["[[B]]"]'), obj("B", "DA-CON-9002")],
    "W100-architecture-rule": [obj("R", "DA-ARL-9001", type="architecture-rule", extra='rule: {for_type: concept, assert: {relationship: implemented-by, min: 1}, severity: warning}\nrelated-to: ["[[B]]"]'), obj("B", "DA-CON-9002")],
}

CLEAN = {
    "valid approval record": ([obj("A", "DA-CON-9001", **APPROVED), record(), ROLES_WITH_BOB],
                              ["E092", "E093", "E094", "E095", "E096", "E097", "E099"]),
    "valid decision tree": ([obj("T", "DA-DTR-9001", type="decision-tree", extra=TREE.format(fact="history.required")), obj("B", "DA-CON-9002")],
                            ["E101", "E105", "W101"]),
    "tree that warns against an anti-pattern": ([obj("T", "DA-DTR-9001", type="decision-tree", extra=TREE.format(fact="history.required").replace('recommends: ["[[B]]"]', 'avoid: ["[[B]]"]', 1).replace('\nrecommends:', '\nwarns-against:')), obj("B", "DA-APT-9002", type="anti-pattern")],
                                                ["E048", "E101", "E105", "W101"]),
}


def build_fixture(files) -> Path:
    tmp = Path(tempfile.mkdtemp())
    shutil.copytree(REPO / "00-system", tmp / "00-system", ignore=shutil.ignore_patterns("records", "__pycache__"))
    (tmp / "00-system/governance/records").mkdir()
    shutil.copytree(REPO / "00-system/templates", tmp / "00-system/templates", dirs_exist_ok=True)
    stubs = tmp / "stubs"
    stubs.mkdir()
    for t in yaml.safe_load(open(tmp / "00-system/terminology/terminology.yaml"))["terms"]:
        name = t["concept"].strip('"[]')
        (stubs / f"{name}.md").write_text(f"# {name}\n")
    (tmp / "fx").mkdir()
    for name, text in files:
        if name == "roles":
            roles = yaml.safe_load(open(tmp / "00-system/governance/roles.yaml"))
            for role, members in text.items():
                roles["governance_roles"][role]["members"] = members
            yaml.safe_dump(roles, open(tmp / "00-system/governance/roles.yaml", "w"))
        elif name.startswith("records/"):
            (tmp / "00-system/governance" / name).write_text(text)
        elif "/" in name:
            (tmp / name).parent.mkdir(parents=True, exist_ok=True)
            (tmp / name).write_text(text)
        else:
            (tmp / "fx" / f"{name}.md").write_text(text)
    return tmp


def run_validate(files) -> str:
    tmp = build_fixture(files)
    try:
        env = dict(os.environ, DAKB_ROOT=str(tmp))
        return subprocess.run([sys.executable, str(TOOL), "validate", "--today", "2026-01-15"], env=env, capture_output=True, text=True).stdout
    finally:
        shutil.rmtree(tmp)


def run_tool(*args) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(TOOL), *args], capture_output=True, text=True, cwd=REPO)


def main():
    results = []
    with ThreadPoolExecutor(max_workers=os.cpu_count() or 2) as pool:  # each case is an independent subprocess
        outs = dict(zip(CASES, pool.map(run_validate, CASES.values())))
    for code, out in outs.items():
        results.append((code in out, f"triggers {code}", out))
    for name, (files, forbidden) in CLEAN.items():
        out = run_validate(files)
        hit = [c for c in forbidden if re.search(rf"\b{c}", out)]
        results.append((not hit, f"clean: {name}", out))

    # engines on the real repository
    r = run_tool("decide", "Database History Pattern Decision Tree", "--fact", "history.required=true",
                 "--fact", "history.analytical_attributes_only=false", "--fact", "history.operational_queries=true",
                 "--fact", "history.retroactive_corrections=true")
    results.append((r.returncode == 0 and "Bitemporal Data Model" in r.stdout, "decision engine: bitemporal path", r.stdout + r.stderr))
    r = run_tool("decide", "DA-DTR-0002", "--answer", "q1=yes")
    results.append((r.returncode == 2 and "NEXT QUESTION" in r.stdout, "decision engine: asks next question", r.stdout + r.stderr))
    r = run_tool("decide", "DA-DTR-0002", "--answer", "q1=yes", "--json")
    q = json.loads(r.stdout)
    results.append((r.returncode == 2 and not q["complete"] and q["next_question"]["question"], "decision engine: JSON next question", r.stdout + r.stderr))
    r = run_tool("decide", "DA-DTR-0004", "--fact", "migration.data_profiled=false", "--json")
    out = json.loads(r.stdout)["outcomes"][0]
    results.append((not out["evaluate"] and out["avoid"][0]["id"] == "DA-APT-0005" and out["avoid"][0]["remediation"] and out["avoid"][0]["mitigated_by"],
                    "decision engine: warns against the anti-pattern instead of recommending it", r.stdout + r.stderr))
    r = run_tool("decide", "DA-DTR-0004", "--fact", "migration.data_profiled=true", "--fact", "migration.downtime_tolerated=false", "--json")
    opts = json.loads(r.stdout)["outcomes"][0]["evaluate"]
    results.append((opts and all(o["disadvantages"] and o["risks"] for o in opts), "decision engine: options carry disadvantages and risks", r.stdout + r.stderr))
    r = run_tool("recommend", "--fact", "integration.cross_team=true", "--json")
    recs = json.loads(r.stdout)["recommendations"]
    results.append((bool(recs) and recs[0]["recommend"][0]["status"], "recommendations as JSON carry the object's status", r.stdout + r.stderr))
    r = run_tool("score", "DA-SCM-0001", "--json")
    ranking = [o["score"] for o in json.loads(r.stdout)["ranking"]]
    results.append((ranking and ranking == sorted(ranking, reverse=True), "scoring model as JSON", r.stdout + r.stderr))
    r = run_tool("recommend", "--fact", "integration.cross_team=true")
    results.append(("Data Contract" in r.stdout, "recommendation rules fire", r.stdout + r.stderr))
    r = run_tool("score", "History Strategy Scoring Model", "--weight", "retroactive=5")
    first = next((l for l in r.stdout.splitlines() if "%" in l), "")
    results.append(("Bitemporal Data Model" in first, "scoring model re-ranks with weights", r.stdout + r.stderr))
    results += advisor_tests()
    r = run_tool("rules")
    results.append((r.returncode == 0, "architecture rules pass on the graph", r.stdout + r.stderr))
    r = run_tool("generate", "--check")
    results.append((r.returncode == 0, "generated artifacts up to date", r.stdout + r.stderr))

    # website: search index covers only published pages that exist; feedback links present
    try:
        import markdown  # noqa: F401  (website dependency)
        r = subprocess.run([sys.executable, str(REPO / "website" / "build.py")], capture_output=True, text=True, cwd=REPO)
        dist = REPO / "website" / "dist"
        idx = json.loads((dist / "search-index.json").read_text())
        missing_pages = [e["u"] for e in idx if not (dist / e["u"]).exists()]
        publish = yaml.safe_load((REPO / "website" / "site.config.yaml").read_text())["publish_statuses"]
        closed = {d.meta["id"] for d in __import__("dakb").load_docs().docs if d.is_object and d.meta["status"] not in publish} \
            if str(HERE.parent) in sys.path else set()
        leaked = [e["id"] for e in idx if e["id"] in closed]
        page_html = (dist / "knowledge" / "da-pat-0001.html").read_text()
        # the feedback link names the page it came from (prefilled form, issue or e-mail)
        feedback = "Give feedback on this page" in page_html and "DA-PAT-0001" in page_html.split("Give feedback on this page")[0].rsplit("<a ", 1)[-1]
        results.append((r.returncode == 0 and idx and not missing_pages and not leaked and feedback,
                        "website: search index and feedback links", r.stdout[-800:] + f" missing={missing_pages[:5]} leaked={leaked[:5]} feedback={feedback}"))
    except ImportError:
        print("SKIP website test (pip install markdown)")

    # meta-test: every emitted code is documented
    documented = {x["code"] for x in yaml.safe_load(open(HERE.parent / "rules.yaml"))["rules"]}
    emitted = set()
    for py in HERE.parent.glob("*.py"):
        if py.name != HERE.name:
            emitted |= set(re.findall(r'"([EW]\d{3}-[a-z0-9-]+)"', py.read_text()))
    missing = sorted(emitted - documented)
    results.append((not missing, "all emitted rule codes documented in rules.yaml", f"undocumented: {missing}"))

    r = run_tool("validate")
    results.append((r.returncode == 0, "repository validates", r.stdout[-2000:]))

    failed = 0
    for ok, name, out in results:
        print(f"{'PASS' if ok else 'FAIL'} {name}")
        if not ok:
            failed += 1
            print(textwrap.indent(out[-3000:], "    "))
    print(f"\n{len(results) - failed} passed, {failed} failed")
    return 1 if failed else 0


def advisor_tests() -> list:
    """`advise`: the history decision from start to finish, then every combination of facts for every decision."""
    import itertools
    import advisor
    import dakb
    res, hist = [], "Select Historical Data Strategy"
    known = ["history.required=yes", "history.retroactive_corrections=yes", "history.reproducibility_required=yes"]
    r = run_tool("advise", hist, "--json")
    a = json.loads(r.stdout)
    res.append((r.returncode == 2 and not a["complete"] and not a["advice"] and a["missing_facts"][0]["fact"] == "history.required",
                "advise: without facts it asks the first question", r.stdout + r.stderr))
    r = run_tool("advise", hist, *[x for f in known for x in ("--fact", f)], "--json")
    a = json.loads(r.stdout)
    top = a["advice"][0]["options"][0]
    res.append((r.returncode == 0 and top["id"] == "DA-PAT-0001" and top["rests_on"] == ["DA-PAT-0001", "DA-DTR-0001", "DA-RRL-0001", "DA-PRI-0010"]
                and top["disadvantages"] and not top["trust"]["reviewed"], "advise: history decision from start to finish", r.stdout + r.stderr))
    res.append((any(c["between"] == ["DA-DTR-0001", "DA-SCM-0001"] for c in a["conflicts"]),
                "advise: reports that tree and scoring model disagree", str(a["conflicts"])))
    # history that no operational system queries (e.g. a regulator's report) still needs both time dimensions
    r = run_tool("advise", hist, *[x for f in [*known, "history.operational_queries=no"] for x in ("--fact", f)], "--json")
    a = json.loads(r.stdout)
    res.append((a["complete"] and a["advice"][0]["options"][0]["id"] == "DA-PAT-0001" and not any("DA-RRL-0001" in c["between"] for c in a["conflicts"]),
                "advise: tree and rule agree on backdated corrections", r.stdout + r.stderr))
    r = run_tool("advise", hist, *[x for f in known for x in ("--fact", f)], "--weight", "retroactive=9", "--json")
    res.append((not json.loads(r.stdout)["conflicts"], "advise: no disagreement when the weights agree with the tree", r.stdout + r.stderr))
    r = run_tool("advise", hist, *[x for f in known for x in ("--fact", f)])
    res.append((r.returncode == 0 and "DISAGREEMENT" in r.stdout and "DA-RRL-0001" in r.stdout, "advise: readable answer", r.stdout + r.stderr))
    for name, args, expect in (("unknown fact", ["--fact", "history.typo=yes"], "unknown facts"), ("unclear answer", ["--fact", "history.required=maybe"], "yes or no"),
                               ("unknown criterion", ["--weight", "typo=2"], "unknown criteria")):
        r = run_tool("advise", hist, *args)
        res.append((r.returncode == 1 and expect in r.stderr, f"advise: rejects an {name}", r.stdout + r.stderr))
    r = run_tool("advise", "Metadata")
    res.append((r.returncode == 1 and hist in r.stderr, "advise: names the decisions it can advise on", r.stdout + r.stderr))

    g, vocab = dakb.load_docs(), advisor.facts_vocabulary()
    objs = [d for d in g.docs if d.is_object]
    ids, linked, bad, original = {d.meta["id"] for d in objs}, set(), [], advisor.facts_vocabulary
    advisor.facts_vocabulary = lambda: vocab  # read the file once, not once per combination
    try:
        for d in (d for d in objs if d.otype == "decision"):
            logic = advisor.linked_logic(g, d)
            linked |= {o.stem for group in logic.values() for o in group}
            if not logic["decision-tree"]:
                continue
            facts = sorted({n["fact"] for t in logic["decision-tree"] for n in t.meta["decision_logic"]["nodes"].values()}
                           | {c["fact"] for r in logic["recommendation-rule"] for c in r.meta["rule"]["when"]})
            for values in itertools.product((None, True, False), repeat=len(facts)):
                given = {f: v for f, v in zip(facts, values) if v is not None}
                a = advisor.advise(g, d.stem, given)
                options = [o for x in a["advice"] for o in x["options"]]
                chosen = {o["id"] for x in a["advice"] if x["from"]["type"] == "decision-tree" for o in x["options"]}
                differs = any(o["id"] not in chosen for o in options)
                reported = any(c["between"][-1].startswith("DA-RRL") for c in a["conflicts"])
                if not (all(o["because"] and set(o["rests_on"]) <= ids for o in options) and (a["complete"] or None in values)
                        and (not a["complete"] or differs == reported)):
                    bad.append((d.stem, given))
    finally:
        advisor.facts_vocabulary = original
    res.append((not bad, "advise: every combination of facts names its objects and reports disagreement", str(bad[:3])))
    loose = [d.stem for d in objs if d.otype in advisor.LOGIC_TYPES and d.stem not in linked]
    res.append((not loose, "every tree, rule and scoring model is linked to a decision", f"not linked (use `supports`): {loose}"))
    return res


if __name__ == "__main__":
    sys.exit(main())
