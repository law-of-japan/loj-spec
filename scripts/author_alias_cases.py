"""Append the common/v1alpha3 cases of references written with an alias of a Record (VAL-03,
law-of-japan/loj-spec#404).

The inputs and the expected results are written here by hand; nothing is parsed or judged. The registry is that of
author_clause_cases.py, with an alias (a former name of the old repository) on the target Record. A Record ID is
resolved by the `id` of a Record only, never by an alias, so a value that matches only an alias is a Record ID not
in the registry (unavailable). Cases already in the index (matched by title) keep their IDs; new ones are appended,
so run this after the cases before them are in the index.
"""
import json

from author_clause_cases import (C, COMMON, CONFIRMED, DST, EVIDENCE, NEXT, PATH, ROOT, S, SRC, paragraph, registry,
                                 repo, write)

ALIAS = "kumo-hokan-ho"
MARK = f"[第四条](lojxref:{ALIAS}#main/article/4)を参照。"


def alias_registry(folder):
    registry(folder, False)
    path = ROOT / folder / "records" / (DST + ".yaml")
    data = json.loads(path.read_bytes())
    data["aliases"] = [dict(id=ALIAS, evidence=EVIDENCE, verification=CONFIRMED)]
    write(f"{folder}/records/{DST}.yaml", data)


def source(folder, relation):
    repo(folder, SRC, [(S, 1950, None, paragraph(MARK if not relation else "対象。"), "active"),
                       (NEXT, 1960, S, paragraph("別の条。"), "active")])
    if relation:
        # The amending law of the version NEXT is written with the alias of the target Record.
        path = ROOT / folder / "history.yaml"
        data = json.loads(path.read_bytes())
        data["relations"][0]["from"] = dict(id=ALIAS)
        write(f"{folder}/history.yaml", data)


# (title, relation or clause reference, category, expected beside the results)
CASES = [
    ("別名で書いた条項参照の印", False, "clauseReference",
     dict(clauseReferences=[{"from": dict(space="loj", record=SRC, revision=S, node=SRC + PATH, offset=0, length=3),
                             "target": ALIAS + "#main/article/4", "result": "unavailable", "records": [],
                             "revisions": []}],
          diagnostics=[{"rule": "CLREF-01", "class": "undetermined", "schemaVersion": COMMON}])),
    ("別名で書いた関係の起点", True, "relationResolution",
     dict(diagnostics=[{"rule": "XREF-01", "class": "undetermined", "schemaVersion": COMMON}])),
]


def alias_cases():
    index = ROOT / C / "manifest.json"
    manifest = json.loads(index.read_bytes())
    cases = manifest["cases"]
    known = {case["title"]: case["id"] for case in cases}
    last = max(int(case["id"].split("-")[1]) for case in cases)
    for title, relation, category, rest in CASES:
        if title in known:
            ident = known[title]
        else:
            last += 1
            ident = f"common-{last:03}"
        folder = f"{C}/valid/{ident}"
        reg, src = folder + "/registry", folder + "/source"
        alias_registry(reg)
        source(src, relation)
        path = f"{C}/expected/{ident}.json"
        write(path, dict(results=[dict(check="L4", category=category, result="incomplete")], **rest))
        rules = ["VAL-03", "XREF-01"] + (["XREF-04", "CLREF-01"] if not relation else [])
        entry = dict(id=ident, title=title, requirements=rules, check="L4", category=category, normative=True,
                     input=dict(kind="records", registry=reg, repositories=[src]), expected=path, success=True)
        found = [i for i, case in enumerate(cases) if case["id"] == ident]
        if found:
            cases[found[0]] = entry
        else:
            cases.append(entry)
    write(C + "/manifest.json", manifest)


if __name__ == "__main__":
    alias_cases()
