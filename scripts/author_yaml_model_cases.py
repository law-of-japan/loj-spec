"""Append the loj/v1alpha4 cases of a law.yaml that breaks the YAML data model (CORE-03 and VAL-04 of
common/v1alpha3, law-of-japan/loj-spec#432), and of an empty law.yaml.

The inputs and the expected results are written here by hand; no parser or validator is used. The version of such a
file is read from its schemaVersion lines (VAL-04): with a known version the file breaks MAN-01, otherwise it is
unprocessable (BASIC-01) and the violation is not reported. The case of two schemaVersion lines with the same value
(MAN-01) is written by author_manifest_cases.py. Cases already in the index (matched by title) keep their IDs; new
ones are appended, so run this after the cases before them are in the index.
"""
import json

from author_byte_cases import MAIN, P, PKG, ROOT, manifest_text, write

LINE = f"schemaVersion: {PKG}\n"


def broken():
    """An unclosed flow sequence: the file cannot be parsed as YAML."""
    return manifest_text().replace("title: 架空の法令", "title: [架空の法令", 1)


# (title, law.yaml, rule)
CASES = [
    ("law.yamlのYAMLの構文エラー", broken(), "MAN-01"),
    # The value of the line includes the trailing comment, so no known version is read.
    ("law.yamlのYAMLの構文エラーと、schemaVersionの行の行末のコメント",
     broken().replace(LINE, f"schemaVersion: {PKG} # 注\n", 1), "BASIC-01"),
    ("law.yamlの値の違う二つのschemaVersionの行",
     manifest_text().replace(LINE, LINE + "schemaVersion: loj/v1alpha3\n", 1), "BASIC-01"),
    # No schemaVersion line: unprocessable, and the ban on empty files (BASIC-02) is not reported either.
    ("空のlaw.yaml", "", "BASIC-01"),
]


def yaml_model_cases():
    index = ROOT / P / "manifest.json"
    manifest = json.loads(index.read_bytes())
    cases = manifest["cases"]
    known = {case["title"]: case["id"] for case in cases}
    last = max(int(case["id"].split("-")[1]) for case in cases)
    for title, law_yaml, rule in CASES:
        if title in known:
            ident = known[title]
        else:
            last += 1
            ident = f"pkg-{last:03}"
        folder = f"{P}/invalid/{ident}"
        write(folder + "/law.yaml", law_yaml)
        write(folder + "/main.md", MAIN)
        expected = dict(diagnostics=[{"rule": rule, "class": "error", "schemaVersion": PKG}])
        if rule == "BASIC-01":
            # Unprocessable: L0 is incomplete and the reason does not make it fail (VAL-04).
            expected = dict(results=[dict(check="L0", result="incomplete")], **expected)
        path = f"{P}/expected/{ident}.json"
        write(path, expected)
        entry = dict(id=ident, title=title, requirements=[rule, "CORE-03", "VAL-04"], check="L0", normative=True,
                     input=dict(kind="package", path=folder + "/law.yaml"), expected=path, success=False)
        found = [i for i, case in enumerate(cases) if case["id"] == ident]
        if found:
            cases[found[0]] = entry
        else:
            cases.append(entry)
    write(P + "/manifest.json", manifest)


if __name__ == "__main__":
    yaml_model_cases()
