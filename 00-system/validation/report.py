"""Change report: human- and machine-readable validation result per changed knowledge object.

    dakb.py report --base origin/main                 # objects changed since base
    dakb.py report --objects DA-PAT-0001 DA-CON-0010  # explicit objects
    dakb.py report --format markdown|json|text [--out FILE]

Result per object: BLOCKED (errors) | READY FOR ARCHITECT REVIEW — WARNINGS REQUIRE
ACKNOWLEDGEMENT | READY FOR ARCHITECT REVIEW. Exit code 1 if anything is BLOCKED.
With --base the report also shows which architecture advice the change makes different (scenarios.py).
"""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

import dakb
import governance_engine
import reviews
import scenarios

SECTIONS = [("STRUCTURE", {"structure"}), ("METADATA", {"metadata"}), ("RELATIONSHIPS", {"relationships"}),
            ("TAXONOMY", {"taxonomy"}), ("TERMINOLOGY", {"terminology"}), ("DECISION LOGIC", {"decision-logic"}),
            ("GOVERNANCE", {"governance"}), ("QUALITY", {"quality"})]
DUPLICATE_CODES = {"W011-label-collision", "W012-likely-duplicate", "E012-duplicate-title"}
BROKEN_CODES = {"E041-broken-relationship", "E046-broken-link", "E042-relationship-target", "E048-relationship-direction", "E049-relationship-cycle"}


def changed_objects(g, base: str | None, ids: list[str] | None):
    objs = [d for d in g.docs if d.is_object]
    if ids:
        want = {i.lower() for i in ids}
        return [d for d in objs if str(d.meta.get("id")).lower() in want or d.stem.lower() in want]
    if base:
        out = subprocess.run(["git", "-c", "core.quotePath=false", "diff", "--name-only", f"{base}...HEAD"], cwd=dakb.ROOT, capture_output=True, text=True).stdout
        out += subprocess.run(["git", "-c", "core.quotePath=false", "diff", "--name-only"], cwd=dakb.ROOT, capture_output=True, text=True).stdout
        paths = {line.strip() for line in out.splitlines() if line.strip()}  # paths contain spaces
        return [d for d in objs if d.rel in paths]
    return []


def object_report(v, d, findings, nb, cfg) -> dict:
    mine = [f for f in findings if f.path == d.rel]
    m = d.meta
    sec = {}
    for name, stages in SECTIONS:
        fs = [f for f in mine if cfg.rule_stage.get(f.code) in stages and f.code not in DUPLICATE_CODES]
        sec[name] = {"errors": [f"{f.code}: {f.message}" for f in fs if f.level == "ERROR"],
                     "warnings": [f"{f.code}: {f.message}" for f in fs if f.level == "WARNING"], "notes": []}
    dup = [f for f in mine if f.code in DUPLICATE_CODES]
    sec["DUPLICATE CHECK"] = {"errors": [f"{f.code}: {f.message}" for f in dup if f.level == "ERROR"],
                              "warnings": [f"{f.code}: {f.message}" for f in dup if f.level == "WARNING"], "notes": []}
    rels = nb.get(d.rel, [])
    broken = [f for f in mine if f.code in BROKEN_CODES]
    sec["RELATIONSHIPS"]["notes"].append(f"{len(rels)} valid, {len(broken)} broken")
    levels = governance_engine.required_levels(cfg, d)
    approvers = {lv: governance_engine.level_spec(cfg, lv)["approvers"] for lv in levels}
    owners = governance_engine.owners_for(d.rel, governance_engine.codeowners())
    sec["GOVERNANCE"]["notes"] += [f"status {m.get('status')} · authority {m.get('authority')}",
                                   "required governance levels: " + "; ".join(f"{lv} (approvers: {', '.join(a)})" for lv, a in approvers.items()),
                                   f"code owners: {', '.join(owners) or 'none'}"]
    q = sec["QUALITY"]["notes"]
    q.append(f"confidence {m.get('confidence')} · {m.get('epistemic_status')}")
    if not m.get("evidence"):
        q.append("⚠ no evidence attached yet")
    if not m.get("sources"):
        q.append("⚠ no verified sources")
    last = reviews.last_review(d)
    q.append(f"reviewed by {last['by']} on {last['date']}, version {last['version']}" if last else "not reviewed by a person yet")
    errors = sum(len(s["errors"]) for s in sec.values())
    warnings = sum(len(s["warnings"]) for s in sec.values())
    result = ("BLOCKED" if errors else
              "READY FOR ARCHITECT REVIEW — WARNINGS REQUIRE ACKNOWLEDGEMENT" if warnings else
              "READY FOR ARCHITECT REVIEW")
    return {"id": m.get("id"), "type": d.otype, "title": m.get("title"), "path": d.rel, "version": str(m.get("version")),
            "sections": sec, "errors": errors, "warnings": warnings, "result": result}


def advice_changes(base: str | None) -> dict | None:
    if not base:
        return None
    try:
        return scenarios.compare(base)
    except (RuntimeError, OSError, subprocess.CalledProcessError) as e:
        return {"error": str(e)}


def build(base: str | None, ids: list[str] | None) -> dict:
    cfg, g = dakb.Config(), dakb.load_docs()
    v = dakb.Validator(cfg, g, base, dakb.dt.date.today())
    findings = v.run()
    import rules_engine
    nb = rules_engine.neighbours(cfg, g)
    objs = changed_objects(g, base, ids)
    reports = [object_report(v, d, findings, nb, cfg) for d in objs]
    obj_paths = {d.rel for d in g.docs if d.is_object}
    repo = [f for f in findings if f.path not in obj_paths]
    return {"generated": dakb.dt.datetime.now(dakb.dt.timezone.utc).isoformat(timespec="seconds"), "base": base,
            "rules_run": sorted(cfg.rule_ids), "objects": reports, "advice": advice_changes(base),
            "repository": {"errors": [f"{f.code} {f.path}: {f.message}" for f in repo if f.level == "ERROR"],
                           "warnings": [f"{f.code} {f.path}: {f.message}" for f in repo if f.level == "WARNING"]},
            "totals": {"objects_in_graph": len(obj_paths), "relationships": len(g.edges),
                       "errors": sum(1 for f in findings if f.level == "ERROR"),
                       "warnings": sum(1 for f in findings if f.level == "WARNING")}}


def render_text(rep: dict, md: bool = False) -> str:
    line = "─" * 44
    out = []
    if md:
        out.append("## Architecture knowledge change report\n")
    for o in rep["objects"]:
        head = [f"ARCHITECTURE KNOWLEDGE CHANGE", line, "", f"Change: {o['id']}", f"Type: {o['type']}",
                f"Title: {o['title']}", f"Version: {o['version']}", ""]
        body = []
        for name, s in o["sections"].items():
            body.append(name)
            if not s["errors"] and not s["warnings"]:
                body.append("✓ Valid" if name != "DUPLICATE CHECK" else "✓ No likely duplicate")
            body += [f"✗ {e}" for e in s["errors"]] + [f"⚠ {w}" for w in s["warnings"]]
            body += [f"· {n}" for n in s["notes"]]
            body.append("")
        tail = ["RESULT", line, o["result"], ""]
        block = "\n".join(head + body + tail)
        out.append(f"```text\n{block}\n```\n" if md else block)
    if not rep["objects"]:
        out.append("No knowledge objects changed.\n")
    if rep["advice"]:
        out.append(f"The advice could not be compared: {rep['advice']['error']}\n" if "error" in rep["advice"] else scenarios.render(rep["advice"], md))
    r = rep["repository"]
    if r["errors"] or r["warnings"]:
        out.append("REPOSITORY-LEVEL FINDINGS" + ("\n" if not md else "\n\n"))
        out += [f"{'- ' if md else ''}✗ {e}" for e in r["errors"]] + [f"{'- ' if md else ''}⚠ {w}" for w in r["warnings"]]
    t = rep["totals"]
    out.append(f"\nGraph: {t['objects_in_graph']} objects, {t['relationships']} relationships · "
               f"{t['errors']} errors, {t['warnings']} warnings · {len(rep['rules_run'])} rules run")
    return "\n".join(out) + "\n"


def cmd_report(args) -> int:
    rep = build(args.base, args.objects)
    text = json.dumps(rep, indent=2, default=str) if args.format == "json" else render_text(rep, md=args.format == "markdown")
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
    else:
        print(text)
    blocked = any(o["errors"] for o in rep["objects"]) or rep["repository"]["errors"]
    return 1 if blocked else 0
