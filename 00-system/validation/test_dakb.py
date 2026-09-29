#!/usr/bin/env python3
"""Negative tests for dakb.py: each fixture must trigger the expected rule code.

Run: python 00-system/validation/test_dakb.py
Builds a throw-away repository containing the real 00-system/ layer plus
fixture objects, runs the validator against it and asserts the findings.
"""
import os
import shutil
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

HERE = Path(__file__).resolve()
REPO = HERE.parents[2]
TOOL = HERE.parent / "dakb.py"

BASE = """\
---
id: {id}
type: concept
title: {title}
domain: Foundations
layer: [conceptual]
status: {status}
quality: {quality}
confidence: high
epistemic_status: common-practice
maturity: 1
publication_tier: {tier}
owner: {owner}
reviewer: {owner}
version: 0.1.0
created: 2026-01-01
updated: 2026-01-01
review_date: 2099-01-01
sources: []
definition: A test concept.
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


def obj(title, id, status="proposed", quality="draft", owner="unassigned", extra="", body="x", tier="community"):
    return title, BASE.format(title=title, id=id, status=status, quality=quality, owner=owner, extra=extra, body=body, tier=tier)


CASES = {
    "E046-broken-link": [obj("A", "DA-CON-9001", body="see [[Nowhere]]")],
    "E041-broken-relationship": [obj("A", "DA-CON-9001", extra='related-to: ["[[Nowhere]]"]')],
    "E011-duplicate-id": [obj("A", "DA-CON-9001"), obj("B", "DA-CON-9001")],
    "E023-id-prefix": [obj("A", "DA-PAT-9001")],
    "E021-no-id": [obj("A", "")],
    "E028-invalid-value": [obj("A", "DA-CON-9001", status="done")],
    "E032-unknown-key": [obj("A", "DA-CON-9001", extra='relates: ["[[B]]"]'), obj("B", "DA-CON-9002")],
    "E060-no-owner": [obj("A", "DA-CON-9001", status="approved")],
    "E070-quality-status": [obj("A", "DA-CON-9001", quality="authoritative", owner="Jane")],
    "E026-title-filename": [("A", BASE.format(title="Other", id="DA-CON-9001", status="proposed", quality="draft", owner="x", extra="", body="x", tier="community"))],
    "E034-organization-content": [obj("A", "DA-CON-9001", tier="organization")],
    "W050-forbidden-term": [obj("A", "DA-CON-9001", body="We call it meta-data here.")],
    "W041-orphan": [obj("A", "DA-CON-9001")],
    "W043-parallel-edges": [obj("A", "DA-CON-9001", extra='constrained-by: ["[[B]]"]'), obj("B", "DA-CON-9002", extra='applies-to: ["[[A]]"]')],
    "W011-label-collision": [obj("A", "DA-CON-9001", extra="aliases: [B]"), obj("B", "DA-CON-9002", extra='related-to: ["[[A]]"]')],
}


def run_case(code, files):
    tmp = Path(tempfile.mkdtemp())
    try:
        shutil.copytree(REPO / "00-system", tmp / "00-system")
        # terminology concepts must resolve: provide stubs with matching titles
        stubs = tmp / "stubs"
        stubs.mkdir()
        import yaml
        terms = yaml.safe_load(open(tmp / "00-system/terminology/terminology.yaml"))["terms"]
        for i, t in enumerate(terms):
            name = t["concept"].strip('"[]')
            (stubs / f"{name}.md").write_text(f"# {name}\n")
        for title, text in files:
            (tmp / "fx").mkdir(exist_ok=True)
            (tmp / "fx" / f"{title}.md").write_text(text)
        env = dict(os.environ, DAKB_ROOT=str(tmp))
        out = subprocess.run([sys.executable, str(TOOL), "validate"], env=env, capture_output=True, text=True).stdout
        return code in out, out
    finally:
        shutil.rmtree(tmp)


def main():
    failed = 0
    for code, files in CASES.items():
        ok, out = run_case(code, files)
        print(f"{'PASS' if ok else 'FAIL'} {code}")
        if not ok:
            failed += 1
            print(textwrap.indent(out, "    "))
    # the real repository must be free of blocking errors
    real = subprocess.run([sys.executable, str(TOOL), "validate"], capture_output=True, text=True)
    print(f"{'PASS' if real.returncode == 0 else 'FAIL'} repository validates")
    failed += real.returncode != 0
    print(f"\n{len(CASES) + 1 - failed} passed, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
