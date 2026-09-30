"""Governance engine: governance records, decision rights, approval rules and pull-request checks.

A status field is never sufficient for approval. An object may only be in an
approved state (approval-rules.yaml AR-001) if an append-only governance record
in 00-system/governance/records/ establishes that transition for its current
version, with one decision per required governance level (AR-002), taken by
members of the right roles (AR-004) who are neither proposer nor owner (AR-003).
"""
from __future__ import annotations

import fnmatch
import json
import os
import re
import subprocess
from pathlib import Path

import dakb

RECORD_DIR_REL = "00-system/governance/records"
RECORD_REQUIRED = ["id", "kind", "object", "object_version", "transition", "date", "proposed_by", "change_ref"]
DECISIONS = {"approved", "approved-with-conditions", "rejected", "not-applicable"}
POSITIVE = {"approved", "approved-with-conditions"}
BRANCH_OK = re.compile(r"^((feature|fix)/DA-[A-Z]{3}-\d{4}-[a-z0-9-]+|(schema|taxonomy|governance|release|website|docs|system)/[a-z0-9.-]+)$")
PRODUCT_BRANCH = re.compile(r"^(community|professional|architect|team|enterprise|platform)(/|$)", re.I)
ACK = re.compile(r"-\s*\[[xX]\]\s*I acknowledge the validation warnings")


def norm(handle) -> str:
    return str(handle or "").strip().lstrip("@").lower()


def record_dir() -> Path:
    return dakb.ROOT / RECORD_DIR_REL


def load_records() -> list[tuple[Path, dict | None, str | None]]:
    out = []
    d = record_dir()
    if not d.exists():
        return out
    for p in sorted(d.glob("*.yaml")):
        try:
            rec = dakb.load_yaml(p)
            out.append((p, rec if isinstance(rec, dict) else None, None if isinstance(rec, dict) else "not a mapping"))
        except Exception as exc:  # noqa: BLE001 - report any parse problem
            out.append((p, None, str(exc)))
    return out


def required_levels(cfg: dakb.Config, doc: dakb.Doc) -> list[str]:
    dr = cfg.decision_rights
    layers = doc.meta.get("layer")
    if layers:
        layers = layers if isinstance(layers, list) else [layers]
        levels = {dr["layer_levels"][l] for l in layers if l in dr["layer_levels"]}
    else:
        levels = set(dr["type_levels"].get(doc.otype, dr["type_levels"]["default"]))
    order = {l["id"]: l["order"] for l in dr["levels"]}
    return sorted(levels, key=lambda l: order.get(l, 99))


def level_spec(cfg, level: str) -> dict:
    return next(l for l in cfg.decision_rights["levels"] if l["id"] == level)


def role_members(cfg, role: str) -> set[str]:
    for group in ("repository_roles", "governance_roles"):
        r = (cfg.roles.get(group) or {}).get(role)
        if r is not None:
            return {norm(m) for m in r.get("members") or []}
    return set()


def all_roles(cfg) -> set[str]:
    return set(cfg.roles.get("repository_roles") or {}) | set(cfg.roles.get("governance_roles") or {})


# --------------------------------------------------------------------------- validator hook
def check(v, objs: list) -> None:
    cfg = v.cfg
    by_id = {str(d.meta.get("id")): d for d in objs}
    reqs = cfg.approval_rules["transition_requirements"]
    records, ids = [], set()
    for path, rec, err in load_records():
        rel = path.relative_to(dakb.ROOT).as_posix()
        if err or rec is None:
            v.err("E099-invalid-record", rel, f"governance record unreadable: {err}")
            continue
        missing = [k for k in RECORD_REQUIRED if k not in rec]
        if missing:
            v.err("E099-invalid-record", rel, f"missing fields {missing}")
            continue
        if rec["id"] != path.stem or rec["id"] in ids:
            v.err("E099-invalid-record", rel, f"record id '{rec['id']}' must equal file name and be unique")
        ids.add(rec["id"])
        tr = rec.get("transition") or {}
        to = tr.get("to")
        if to not in reqs:
            v.err("E099-invalid-record", rel, f"transition to '{to}' does not require a record")
            continue
        if rec["kind"] != reqs[to]["record_kind"]:
            v.err("E099-invalid-record", rel, f"kind '{rec['kind']}' must be '{reqs[to]['record_kind']}' for transition to {to}")
        if (tr.get("from"), to) not in cfg.transitions:
            v.err("E099-invalid-record", rel, f"transition {tr.get('from')} -> {to} is not allowed by lifecycle.yaml")
        if str(rec["object"]) not in by_id:
            v.err("E099-invalid-record", rel, f"object {rec['object']} does not exist")
            continue
        for dec in rec.get("decisions") or []:
            if dec.get("decision") not in DECISIONS or not dec.get("decided_by") or not dec.get("role") or not dec.get("level"):
                v.err("E099-invalid-record", rel, f"decision {dec!r} needs level, decision in {sorted(DECISIONS)}, decided_by and role")
        records.append((rel, rec))

    rule_ids = {r["id"] for r in cfg.approval_rules["rules"]}
    for d in objs:
        if d.otype == "governance-rule" and d.meta.get("rule_ref") and d.meta["rule_ref"] not in rule_ids:
            v.err("E104-governance-rule-ref", d, f"rule_ref '{d.meta['rule_ref']}' not in approval-rules.yaml")
    for d in objs:
        st = d.meta.get("status")
        m = d.meta
        if st in ("approved", "published", "implemented"):
            if m.get("authority") not in ("domain-owner", "governance-body", "external-authority"):
                v.err("E093-authority", d, f"status '{st}' requires authority domain-owner, governance-body or external-authority (is '{m.get('authority')}')")
        if st in ("validated", "approved", "published", "implemented") and not m.get("evidence"):
            v.err("E094-no-evidence", d, f"status '{st}' requires evidence")
        if st not in reqs or st == "rejected":
            continue
        mine = [r for rel, r in records if str(r["object"]) == str(m.get("id"))
                and (r.get("transition") or {}).get("to") == st and str(r.get("object_version")) == str(m.get("version"))]
        if not mine:
            v.err("E092-unapproved-status", d, f"status '{st}' (version {m.get('version')}) is not established by a governance record "
                  f"in {RECORD_DIR_REL}/ (AR-001); changing `status` alone approves nothing")
            continue
        rec = sorted(mine, key=lambda r: (str(r["date"]), r["id"]))[-1]
        check_record_decisions(v, d, rec, reqs[st])

    if v.base:
        try:
            out = subprocess.run(["git", "-c", "core.quotePath=false", "diff", "--name-status", v.base, "--", RECORD_DIR_REL], cwd=dakb.ROOT,
                                 capture_output=True, text=True, check=True).stdout
        except subprocess.CalledProcessError:
            out = ""
        for line in out.splitlines():
            status, _, path = line.partition("\t")
            if status[:1] in ("M", "D", "R") and path.endswith(".yaml"):
                v.err("E098-record-modified", path, "governance records are append-only (AR-005); add a new record instead")


def check_record_decisions(v, d, rec: dict, req: dict) -> None:
    cfg = v.cfg
    levels = required_levels(cfg, d)
    decisions = rec.get("decisions") or []
    proposer, owner = norm(rec.get("proposed_by")), norm(d.meta.get("owner"))
    owner_members = role_members(cfg, d.meta.get("owner")) if d.meta.get("owner") in all_roles(cfg) else set()
    rid = rec["id"]
    if req["decisions"] == "all-required-levels":
        for lvl in levels:
            ok = [x for x in decisions if x.get("level") == lvl and x.get("decision") in POSITIVE]
            if not ok:
                v.err("E095-missing-level-decision", d, f"{rid}: no positive decision at governance level '{lvl}' (required by layers {d.meta.get('layer') or d.otype}; AR-002)")
    elif req["decisions"] == "any-required-level":
        if not any(x.get("level") in levels and x.get("decision") in POSITIVE for x in decisions):
            v.err("E095-missing-level-decision", d, f"{rid}: needs a positive decision at one of {levels}")
    deciders = [(x.get("level"), x.get("role"), x.get("decided_by")) for x in decisions]
    if req.get("requires_role"):
        deciders.append((None, req["requires_role"], rec.get("decided_by")))
        if rec.get("role") != req["requires_role"] or not rec.get("decided_by"):
            v.err("E097-decision-rights", d, f"{rid}: requires decided_by with role '{req['requires_role']}'")
    for level, role, who in deciders:
        if level:
            approvers = level_spec(cfg, level)["approvers"]
            if role not in approvers:
                v.err("E097-decision-rights", d, f"{rid}: role '{role}' has no approval right at level '{level}' (approvers: {approvers})")
        if norm(who) not in role_members(cfg, role):
            v.err("E097-decision-rights", d, f"{rid}: '{who}' is not a member of role '{role}' in roles.yaml")
        if norm(who) and (norm(who) == proposer or norm(who) == owner or norm(who) in owner_members):
            v.err("E096-separation-of-duties", d, f"{rid}: '{who}' may not decide on a change they proposed or an object they own (AR-003)")


# --------------------------------------------------------------------------- CODEOWNERS
def codeowners() -> list[tuple[str, list[str]]]:
    p = dakb.ROOT / ".github" / "CODEOWNERS"
    rules = []
    if p.exists():
        for line in p.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                parts = line.split()
                rules.append((parts[0], parts[1:]))
    return rules


def owners_for(path: str, rules) -> list[str]:
    found = []
    for pat, owners in rules:  # last match wins
        p = pat.lstrip("/")
        if pat == "*" or fnmatch.fnmatch(path, p) or (p.endswith("/") and path.startswith(p)) \
                or fnmatch.fnmatch(path, p.rstrip("/") + "/*") or path.startswith(p.rstrip("/") + "/"):
            found = owners
    return found


# --------------------------------------------------------------------------- PR check command
def changed_files(base: str) -> list[tuple[str, str]]:
    out = subprocess.run(["git", "-c", "core.quotePath=false", "diff", "--name-status", f"{base}...HEAD"], cwd=dakb.ROOT,
                         capture_output=True, text=True).stdout
    res = []
    for line in out.splitlines():
        parts = line.split("\t")
        if parts:
            res.append((parts[0][:1], parts[-1]))
    return res


def cmd_governance_check(args) -> int:
    """Pull-request governance gateway. Prints a summary; exit 1 on blocking problems."""
    problems, notes = [], []
    event = {}
    ev_path = args.event or os.environ.get("GITHUB_EVENT_PATH")
    if ev_path and Path(ev_path).exists():
        event = json.loads(Path(ev_path).read_text(encoding="utf-8"))
    pr = event.get("pull_request") or {}
    branch = args.branch or (pr.get("head") or {}).get("ref") or os.environ.get("GITHUB_HEAD_REF") or ""

    # 1. branch conventions (product tiers are never branches)
    if branch:
        if PRODUCT_BRANCH.match(branch):
            problems.append(f"G01 branch '{branch}' looks like a product tier; product tiers are manifests, not branches")
        elif not BRANCH_OK.match(branch):
            notes.append(f"G02 branch '{branch}' does not follow feature/<id>-<name>, fix/<id>-<name>, schema/, taxonomy/, governance/ (warning)")

    # 2. CODEOWNERS present and covering changed files
    rules = codeowners()
    if not rules:
        problems.append("G03 .github/CODEOWNERS is missing or empty")
    base = args.base
    changes = changed_files(base) if base else []
    reviewers = set()
    for st, path in changes:
        reviewers.update(owners_for(path, rules))
    if changes:
        notes.append(f"required code-owner reviewers: {', '.join(sorted(reviewers)) or 'none'}")

    # 3. validation (governance stage, with transition checks)
    cfg, g = dakb.Config(), dakb.load_docs()
    v = dakb.Validator(cfg, g, base, dakb.dt.date.today())
    findings = v.run()
    changed_paths = {p for _, p in changes}
    gov_errors = [f for f in findings if f.level == "ERROR" and cfg.rule_stage.get(f.code) == "governance"]
    for f in gov_errors:
        problems.append(f"{f.code} {f.path}: {f.message}")

    # 4. status escalation must be established inside this change (record added in the same PR)
    added_records = {p for st, p in changes if st == "A" and p.startswith(RECORD_DIR_REL)}
    if base:
        for d in [x for x in g.docs if x.is_object and x.rel in changed_paths]:
            try:
                old = subprocess.run(["git", "show", f"{base}:{d.rel}"], cwd=dakb.ROOT, capture_output=True, text=True, check=True).stdout
                old_status = (dakb.split_front_matter(old)[0] or {}).get("status")
            except subprocess.CalledProcessError:
                old_status = None
            new_status = d.meta.get("status")
            if new_status != old_status and new_status in cfg.approval_rules["transition_requirements"]:
                recs = [p for p in added_records if str(d.meta.get("id")) in (dakb.ROOT / p).read_text(encoding="utf-8")]
                if not recs:
                    problems.append(f"G04 {d.rel}: status {old_status} -> {new_status} without a governance record added in this pull request")

    # 5. warnings on changed files must be acknowledged in the PR description
    warnings = [f for f in findings if f.level == "WARNING" and (not changed_paths or f.path in changed_paths)]
    if pr and warnings and not ACK.search(pr.get("body") or ""):
        problems.append(f"G05 {len(warnings)} validation warning(s) on changed files are not acknowledged in the pull request description (AR-007)")
    elif warnings:
        notes.append(f"{len(warnings)} warning(s) on changed files")

    print("GOVERNANCE CHECK")
    print("─" * 40)
    for n in notes:
        print("•", n)
    for p in problems:
        print("✗", p)
    print("RESULT:", "BLOCKED" if problems else "PASSED")
    return 1 if problems else 0
