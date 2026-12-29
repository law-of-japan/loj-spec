"""Write the loj-registry/v1alpha3 cases (law-of-japan/loj-spec#324, #327, #430, #432, #435).

The positive is the loj-registry/v1alpha2 positive (reg-001) with schemaVersion changed in every Record; each
negative changes the positive. The expected results are written here by hand; nothing is parsed or judged.
The index is rewritten as a whole.
"""
import json
import shutil

from author_next_cases import ROOT, diag, rel, write_json

SUITE = "loj-registry/v1alpha3"
BASE = ROOT / "conformance" / SUITE
SOURCE = "conformance/loj-registry/v1alpha2/valid/reg-001/registry"
OLD, NEW = "schemaVersion: loj-registry/v1alpha2\n", "schemaVersion: loj-registry/v1alpha3\n"
UNKNOWN = "schemaVersion: loj-registry/v9alpha9\n"
ACT = "records/19660625-act-86.yaml"
LAW = "records/19480720-law-178.yaml"

DECREE = "records/tfy1ccapzk.yaml"
UNDETERMINED = ("REG-02", "undetermined")


def merged(target):
    """Make ACT a merged Record whose replacedBy points to target."""
    return (ACT, "status: active\n", "status: merged\nreplacedBy:\n  - record: {id: " + target + "}\n"
            "    evidence: [{source: src-legacy-19480720-law-178, locator: 統合の記録（架空）}]\n"
            "    verification: {state: confirmed}\n")


# An edit is (file, old, new), or (file, content) for a file to add.
# (title, requirements, edits of the positive, rules of the expected diagnostics[, result]); a common rule makes the
# reason of an unprocessable registry (VAL-04), whose result is incomplete. A rule is an error unless it is given with
# its class.
NEGATIVES = [
    ("ファイル名とIDの不一致", ["REG-01"], [(ACT, "id: 19660625-act-86\n", "id: 19660625-act-87\n")], "REG-01"),
    # A case-only file-name collision cannot be stored on case-insensitive file systems, so the collision is made
    # through an alias of another Record (RID-01 counts aliases among the issued IDs).
    ("別名と大小文字だけが違うRecord ID", ["RID-01"],
     [(LAW, "status: active\n", "status: active\naliases:\n  - id: 19660625-ACT-86\n"
            "    evidence: [{source: src-egov, locator: 法令ID}]\n    verification: {state: unverified}\n")], "RID-01"),
    # When the file name and id differ (REG-01), both are the Record's IDs and are compared with the others (RID-01,
    # #345). Here only the id collides with another Record's ID.
    ("ファイル名は一意だがidがほかのRecordのIDと衝突する", ["REG-01", "RID-01"],
     [(ACT, "id: 19660625-act-86\n", "id: 19480720-law-178\n")], ["REG-01", "RID-01"]),
    # Only the file name collides: the id is unique, and an alias of another Record differs from the file name in case.
    ("idは一意だがファイル名がほかのRecordの別名と衝突する", ["REG-01", "RID-01"],
     [(ACT, "id: 19660625-act-86\n", "id: 19660625-act-87\n"),
      (LAW, "status: active\n", "status: active\naliases:\n  - id: 19660625-ACT-86\n"
            "    evidence: [{source: src-egov, locator: 法令ID}]\n    verification: {state: unverified}\n")],
     ["REG-01", "RID-01"]),
    # Records of two versions: no version's rules can read the registry as one, so it is unprocessable as a whole.
    ("版の違うRecordのファイルが混ざる", ["CORE-05", "VAL-04"], [(ACT, NEW, OLD)], "CORE-05"),
    # The violation of REG-01 (the file name is not the id) is not reported, so the result is not a failure.
    ("版の違うRecordのファイルが混ざり、ファイル名とIDも一致しない", ["CORE-05", "VAL-04"],
     [(ACT, NEW, OLD), (ACT, "id: 19660625-act-86\n", "id: 19660625-act-87\n")], "CORE-05"),
    # The version of a file outside the YAML data model is read from its schemaVersion line (VAL-04).
    ("YAMLの構文エラーのあるRecordのファイル", ["REG-01", "CORE-03", "VAL-04"],
     [(ACT, "status: active\n", "status: [active\n")], "REG-01"),
    # The version so read also decides whether the registry mixes versions; the duplicate key is then not reported.
    ("版の違うRecordのファイルが混ざり、そのファイルに重複キーがある", ["CORE-05", "CORE-03", "VAL-04"],
     [(ACT, NEW, OLD), (ACT, "status: active\n", "status: active\nstatus: active\n")], "CORE-05"),
    # Nothing about the registry is reported but the reason, whether or not the file belongs to a Record (VAL-04).
    ("版の違うRecordのファイルが混ざり、records/にRecordのファイルでないファイルがある", ["CORE-05", "VAL-04"],
     [(ACT, NEW, OLD), ("records/notes.txt", "作業メモ\n")], "CORE-05"),
    # The id of an unprocessable file is unknown, so an unresolved replacedBy is no violation (REG-02, #435).
    ("統合先のRecordのファイルが知らないschemaVersionを持つ", ["REG-02", "REG-01", "VAL-04"],
     [merged("tfy1ccapzk"), (DECREE, NEW, UNKNOWN)], ["REG-01", UNDETERMINED], "incomplete"),
    # The file name of the unprocessable file is not the id pointed to: names are not compared (VAL-03).
    ("統合先と違う名前の、知らないschemaVersionのRecordのファイルがある", ["REG-02", "REG-01", "VAL-03", "VAL-04"],
     [merged("k7m2p9qd3x"), (DECREE, NEW, UNKNOWN)], ["REG-01", UNDETERMINED], "incomplete"),
    # A file outside the YAML data model has a known version here, so its REG-01 is a violation; its id is not read.
    ("統合先のRecordのファイルにYAMLの構文エラーがある", ["REG-02", "REG-01", "CORE-03", "VAL-04"],
     [merged("tfy1ccapzk"), (DECREE, "status: active\n", "status: [active\n")], ["REG-01", UNDETERMINED], "fail"),
    # The rules of the common types are reported with the version of the common types (VAL-07).
    ("Recordのファイルの中で重複するSourceのid", ["TYPE-02"],
     [(LAW, "numbers:\n", "  - id: src-egov\n    kind: other\n    title: 同じidの別の資料（適合ケース）\nnumbers:\n")],
     "TYPE-02"),
]
# Titles of the cases whose input YAML is outside the data model or has an unknown schemaVersion, and so fits no
# schema (CONTRIBUTING, rejectedBy).
NO_SCHEMA = {"YAMLの構文エラーのあるRecordのファイル", "版の違うRecordのファイルが混ざり、そのファイルに重複キーがある",
             "統合先のRecordのファイルが知らないschemaVersionを持つ",
             "統合先と違う名前の、知らないschemaVersionのRecordのファイルがある",
             "統合先のRecordのファイルにYAMLの構文エラーがある"}
COMMON = "common/v1alpha3"


def copy(dest, source, edits):
    """Copy source to dest and apply the edits in order (replace the first old with new, or add a file with content);
    return the derivedFrom entry."""
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(ROOT / source, dest)
    record = []
    for name, *change in edits:
        path = dest / name
        if len(change) == 1:
            assert not path.exists(), (dest, name)
            path.write_bytes(change[0].encode("utf-8"))
            record.append({"file": name, "content": change[0]})
            continue
        old, new = change
        text = path.read_bytes().decode("utf-8")
        assert old in text, (dest, name, old)
        path.write_bytes(text.replace(old, new, 1).encode("utf-8"))
        record.append({"file": name, "old": old, "new": new})
    return {"path": rel(dest), "from": source, "edits": record}


def registry_v3_cases():
    if BASE.exists():
        shutil.rmtree(BASE)
    cases = []
    names = sorted(p.name for p in (ROOT / SOURCE / "records").iterdir())
    positive = BASE / "valid" / "reg-001" / "registry"
    derived = copy(positive, SOURCE, [("records/" + name, OLD, NEW) for name in names])
    path = BASE / "expected" / "reg-001.json"
    write_json(path, {"results": [{"check": "registry", "result": "pass"}]})
    cases.append(dict(id="reg-001", title="名称を持つRecordと持たないRecord",
                      requirements=["REG-01", "REG-02", "REG-06", "RID-02"], check="registry", normative=True,
                      input=dict(kind="registry", path=rel(positive)), expected=rel(path), success=True,
                      derivedFrom=[derived]))
    for n, (title, requirements, edits, rule, *given) in enumerate(NEGATIVES, 2):
        ident = f"reg-{n:03}"
        dest = BASE / "invalid" / ident / "registry"
        derived = copy(dest, rel(positive), edits)
        path = BASE / "expected" / (ident + ".json")
        rules = rule if isinstance(rule, list) else [rule]
        rules = [r if isinstance(r, tuple) else (r, "error") for r in rules]
        mixed = rules == [("CORE-05", "error")]
        result = given[0] if given else "incomplete" if mixed else "fail"
        write_json(path, {"results": [{"check": "registry", "result": result}],
                          "diagnostics": [diag(r, COMMON if mixed or r.startswith("TYPE-") else SUITE, klass) for r, klass in rules]})
        cases.append(dict(id=ident, title=title, requirements=requirements, check="registry", normative=True,
                          input=dict(kind="registry", path=rel(dest)), expected=rel(path), success=False,
                          **({"rejectedBy": "schema"} if title in NO_SCHEMA else {}), derivedFrom=[derived]))
    write_json(BASE / "manifest.json", {"suite": SUITE, "cases": cases})


if __name__ == "__main__":
    registry_v3_cases()
