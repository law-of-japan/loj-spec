"""Append the common/v1alpha3 cases of a Record whose file name differs from its `id` (VAL-03,
law-of-japan/loj-spec#418).

The inputs and the expected results are written here by hand; nothing is parsed or judged. The registry is that of
author_clause_cases.py, with the file of the target Record renamed: its `id` stays, against REG-01 (a registry check,
reported apart from the conformance levels). A Record ID is resolved by the `id` of a Record only, never by its file
name, so a relation whose origin is the file name has a Record ID not in the registry (unavailable), and a relation
whose origin is the `id` is resolved. Cases already in the index (matched by title) keep their IDs; new ones are
appended, so run this after the cases before them are in the index.
"""
import json

from author_clause_cases import C, COMMON, DST, NEXT, ROOT, S, SRC, paragraph, registry, repo, write

# The file name of the target Record: a value in the form of a Record ID that is the `id` of no Record.
FILE = "3hq8w2n5tf"


def renamed_registry(folder):
    registry(folder, False)
    old = ROOT / folder / "records" / (DST + ".yaml")
    data = json.loads(old.read_bytes())
    old.unlink()
    write(f"{folder}/records/{FILE}.yaml", data)


def source(folder, origin):
    repo(folder, SRC, [(S, 1950, None, paragraph("対象。"), "active"),
                       (NEXT, 1960, S, paragraph("別の条。"), "active")])
    # The amending law of the version NEXT is the target Record, written with origin.
    path = ROOT / folder / "history.yaml"
    data = json.loads(path.read_bytes())
    data["relations"][0]["from"] = dict(id=origin)
    write(f"{folder}/history.yaml", data)


# (title, origin of the relation, result, diagnostics)
CASES = [
    ("ファイル名と違うRecordのファイル名で書いた関係の起点", FILE, "incomplete",
     [{"rule": "XREF-01", "class": "undetermined", "schemaVersion": COMMON}]),
    ("ファイル名と違うRecordのidで書いた関係の起点", DST, "pass", None),
]


def record_file_cases():
    index = ROOT / C / "manifest.json"
    manifest = json.loads(index.read_bytes())
    cases = manifest["cases"]
    known = {case["title"]: case["id"] for case in cases}
    last = max(int(case["id"].split("-")[1]) for case in cases)
    for title, origin, result, diagnostics in CASES:
        if title in known:
            ident = known[title]
        else:
            last += 1
            ident = f"common-{last:03}"
        folder = f"{C}/valid/{ident}"
        reg, src = folder + "/registry", folder + "/source"
        renamed_registry(reg)
        source(src, origin)
        expected = dict(results=[dict(check="L4", category="relationResolution", result=result)])
        if diagnostics:
            expected["diagnostics"] = diagnostics
        path = f"{C}/expected/{ident}.json"
        write(path, expected)
        entry = dict(id=ident, title=title, requirements=["VAL-03", "XREF-01", "REG-01"], check="L4",
                     category="relationResolution", normative=True,
                     input=dict(kind="records", registry=reg, repositories=[src]), expected=path, success=True)
        found = [i for i, case in enumerate(cases) if case["id"] == ident]
        if found:
            cases[found[0]] = entry
        else:
            cases.append(entry)
    write(C + "/manifest.json", manifest)


if __name__ == "__main__":
    record_file_cases()
