"""Append the common/v1alpha3 cases of registries whose version is not that of the common types (CORE-05,
law-of-japan/loj-spec#428).

The inputs and the expected results are written here by hand; nothing is parsed or judged. The source Record is in
combination 11 (loj-history/v1alpha1 and loj/v1alpha4), and the registry is that of author_alias_cases.py written in
loj-registry/v1alpha1, which every common version can be read with (spec/README.md, "登録台帳の版"). An alias is
not used to resolve a reference, because the common version of the combination says so (VAL-03) although RID-03 of
loj-registry/v1alpha1 uses it. A registry that mixes versions can be read with no combination, so the source Record is
in none. Cases already in the index (matched by title) keep their IDs; new ones are appended, so run this after
the cases before them are in the index.
"""
import json

from author_alias_cases import ALIAS, alias_registry
from author_clause_cases import C, COMMON, DST, NEXT, ROOT, S, SRC, paragraph, repo, write

OLD = "loj-registry/v1alpha1"


def old_registry(folder, records):
    """The registry with the given Records in loj-registry/v1alpha1, which has no `names`."""
    alias_registry(folder)
    for record in records:
        data = json.loads((ROOT / folder / "records" / (record + ".yaml")).read_bytes())
        data["schemaVersion"] = OLD
        del data["names"]
        write(f"{folder}/records/{record}.yaml", data)


def source(folder, origin):
    repo(folder, SRC, [(S, 1950, None, paragraph("対象。"), "active"),
                       (NEXT, 1960, S, paragraph("別の条。"), "active")])
    # The amending law of the version NEXT is the target Record, written with origin.
    path = ROOT / folder / "history.yaml"
    data = json.loads(path.read_bytes())
    data["relations"][0]["from"] = dict(id=origin)
    write(f"{folder}/history.yaml", data)


# (title, Records in loj-registry/v1alpha1, origin of the relation, result, diagnostics, requirements)
CASES = [
    ("組11のRecordをloj-registry/v1alpha1の登録台帳と読む", (SRC, DST), DST, "pass", None, ["CORE-05", "XREF-01"]),
    ("組11のRecordとloj-registry/v1alpha1の登録台帳で、別名で書いた関係の起点", (SRC, DST), ALIAS, "incomplete",
     [{"rule": "XREF-01", "class": "undetermined", "schemaVersion": COMMON}], ["CORE-05", "VAL-03", "XREF-01"]),
    # The reason of an unprocessable Record is an error diagnostic (VAL-04): a negative case.
    ("版の違うRecordのファイルが混ざる登録台帳", (DST,), DST, "incomplete",
     [{"rule": "CORE-05", "class": "error", "schemaVersion": COMMON}], ["CORE-05", "VAL-04"]),
]


def registry_version_cases():
    index = ROOT / C / "manifest.json"
    manifest = json.loads(index.read_bytes())
    cases = manifest["cases"]
    known = {case["title"]: case["id"] for case in cases}
    last = max(int(case["id"].split("-")[1]) for case in cases)
    for title, old, origin, result, diagnostics, rules in CASES:
        if title in known:
            ident = known[title]
        else:
            last += 1
            ident = f"common-{last:03}"
        ok = not any(d["class"] == "error" for d in diagnostics or [])
        folder = f"{C}/{'valid' if ok else 'invalid'}/{ident}"
        reg, src = folder + "/registry", folder + "/source"
        old_registry(reg, old)
        source(src, origin)
        expected = dict(results=[dict(check="L4", category="relationResolution", result=result)])
        if diagnostics:
            expected["diagnostics"] = diagnostics
        path = f"{C}/expected/{ident}.json"
        write(path, expected)
        entry = dict(id=ident, title=title, requirements=rules, check="L4", category="relationResolution",
                     normative=True, input=dict(kind="records", registry=reg, repositories=[src]), expected=path,
                     success=ok)
        found = [i for i, case in enumerate(cases) if case["id"] == ident]
        if found:
            cases[found[0]] = entry
        else:
            cases.append(entry)
    write(C + "/manifest.json", manifest)


if __name__ == "__main__":
    registry_version_cases()
