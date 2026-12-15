"""Copy the law.yaml shape cases of MAN-01 to loj/v1alpha4. No parser or validator is used.

loj/v1alpha3 has negative cases whose expected rule is MAN-01: an unknown field, a date that does not exist, a
duplicate YAML key and an empty unsupportedFeatures (law-of-japan/loj-spec#385). loj/v1alpha4 had none, though it
rejects an unknown field of law.yaml by CORE-02 and reports it by MAN-01 (law-of-japan/loj-spec#364). Each case copies
the loj/v1alpha3 input, replaces every schemaVersion with loj/v1alpha4, and expects MAN-01 alone, as in loj/v1alpha3.
Version package cases carry no rejectedBy mark (see CONTRIBUTING).

Run after author_single_file_cases.py. The cases are appended to the manifest, matched by title.
"""
from pathlib import Path
import json
import shutil

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT  # the loj/v1alpha3 inputs are read here, even when ROOT is patched to write elsewhere
PKG = "loj/v1alpha4"
OLD = "loj/v1alpha3"
P = "conformance/v1alpha4"
SOURCE = "conformance/v1alpha3/invalid"

# (title, loj/v1alpha3 case, extra requirements)
CASES = [
    ("Manifest未知フィールド", "pkg-064", []),
    ("存在しない日付", "pkg-084", []),
    ("YAML重複キー", "pkg-102", []),
    ("L0: 空のunsupportedFeatures", "pkg-197", ["BASIC-03"]),
]


def write(path, data):
    dest = ROOT / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not isinstance(data, str):
        data = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    dest.write_bytes(data.encode())


def main():
    index = ROOT / P / "manifest.json"
    manifest = json.loads(index.read_text(encoding="utf-8"))
    ours = {title for title, *_ in CASES}
    manifest["cases"] = [c for c in manifest["cases"] if c["title"] not in ours]
    for n, (title, source, extra) in enumerate(CASES, len(manifest["cases"]) + 1):
        ident = f"pkg-{n:03}"
        folder = f"{P}/invalid/{ident}"
        if (ROOT / folder).exists():
            shutil.rmtree(ROOT / folder)
        edits = []
        for path in sorted((REPO / SOURCE / source).iterdir()):
            text = path.read_bytes().decode("utf-8")
            if path.name == "law.yaml":
                count = text.count(OLD)
                assert count, source
                edits += [dict(file="law.yaml", old=OLD, new=PKG)] * count
                text = text.replace(OLD, PKG)
            write(f"{folder}/{path.name}", text)
        path = f"{P}/expected/{ident}.json"
        write(path, dict(diagnostics=[{"rule": "MAN-01", "class": "error", "schemaVersion": PKG}]))
        manifest["cases"].append(dict(id=ident, title=title, requirements=["MAN-01"] + extra, check="L0",
                                      normative=True, input=dict(kind="package", path=folder + "/law.yaml"),
                                      expected=path, success=False,
                                      derivedFrom=[dict(path=folder, **{"from": f"{SOURCE}/{source}"}, edits=edits)]))
    write(P + "/manifest.json", manifest)


if __name__ == "__main__":
    main()
