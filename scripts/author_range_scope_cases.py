"""Write the common/v1alpha3 cases of the range labels in a Scope (TYPE-07, law-of-japan/loj-spec#265, #465).

The inputs and the expected results are written here by hand; nothing is parsed or judged. The version is loj/v1alpha4,
with either one range-deleted article or one article for each number. An input made from another one lists its changes
in derivedFrom. Cases already in the index (matched by title) keep their IDs; new ones are appended, so run this after
author_partial_change_cases.py.
"""
import json

from author_applicability_cases import NEW, OLD, RECORD, article, law
from author_next_cases import ROOT, diag, write_json
from author_pair_common_cases import write_tree

SUITE = "common/v1alpha3"
FIRST = article("一", "雲を保管する。\n")
RANGE_DELETED = FIRST + "# 第二条から第四条まで\n削除\n"
SEPARATE = (FIRST + article("二", "雲は、棚に置く。\n") + article("三", "雲は、毎日数える。\n")
            + article("四", "雲は、箱に入れる。\n"))


def node(number):
    return f"{RECORD}/main/article/{number}"


def scope(text, *numbers):
    return f"{{text: {text}, nodes: [{', '.join(json.dumps(node(number)) for number in numbers)}]}}"


def repository(target, body):
    return {
        "history.yaml": f"""schemaVersion: loj-history/v1alpha2
record: {{id: {RECORD}}}
sources:
  - {{id: src-fiction, kind: other, title: 架空の資料}}
relations:
  - id: rel-amend
    type: amends
    from: {{id: 3kq7w2x9pd, label: 架空の改正法}}
    evidence: [{{source: src-fiction, locator: 本則}}]
    verification: {{state: unverified, reason: 架空の資料}}
    status: active
    items:
      - id: i1
        scope: {target}
        effective: {{state: unknown, reason: 架空の資料}}
        evidence: [{{source: src-fiction, locator: 本則}}]
        verification: {{state: unverified, reason: 架空の資料}}
revisions:
  - id: {OLD}
    origin: enactment
    effective: {{state: unknown, reason: 架空の資料}}
    applicability: {{state: unsurveyed}}
    text: {{status: absent}}
    status: active
  - id: {NEW}
    basedOn: {OLD}
    basis: [{{relation: rel-amend, items: [i1]}}]
    effective: {{state: unknown, reason: 架空の資料}}
    applicability: {{state: unsurveyed}}
    text:
      status: complete
      sources: [{{source: src-fiction, locator: 本則}}]
      glyphCheck: unverified
    status: active
coverage: {{state: unconfirmed}}
""",
        f"versions/{NEW}/law.yaml": law(),
        f"versions/{NEW}/main.md": body,
    }


RANGE_TITLE = "範囲のラベルの形の部分を、字体と結ぶ語の違う範囲の削除条で指す"
ENDS_TITLE = "範囲のラベルの形の部分を、両端の条のノードで指す"
RANGE = scope("第二條乃至第四條", "2:4")
ENDS = scope("第二条から第四条まで", "2", "4")
# (title, result, class of the TYPE-07 diagnostic, title of the source, body, scope of the source, scope)
CASES = [
    (RANGE_TITLE, "pass", None, None, RANGE_DELETED, RANGE, RANGE),
    (ENDS_TITLE, "pass", None, None, SEPARATE, ENDS, ENDS),
    # Article 3 is inside the range 2:4, so its number cannot be compared with the node.
    ("範囲の削除条の範囲に含まれる一つの条を指す部分を判定不能とする", "incomplete", "undetermined",
     RANGE_TITLE, RANGE_DELETED, RANGE, scope("第三条", "2:4")),
    ("範囲のラベルの形の部分に、範囲の外の条のノードを挙げる", "fail", "error",
     RANGE_TITLE, RANGE_DELETED, RANGE, scope("第二條乃至第四條", "1")),
    ("範囲のラベルの形の部分に、片方の端の条のノードだけを挙げる", "fail", "error",
     ENDS_TITLE, SEPARATE, ENDS, scope("第二条から第四条まで", "2")),
    # The version has no article 1:3, and the end 3 is inside the range 2:4.
    ("範囲のラベルの形の部分の端が、版の別の範囲の削除条に含まれるときを判定不能とする", "incomplete", "undetermined",
     RANGE_TITLE, RANGE_DELETED, RANGE, scope("第一条及び第三条", "1", "2:4")),
]


def range_scope_cases():
    base = ROOT / "conformance" / SUITE
    index = base / "manifest.json"
    manifest = json.loads(index.read_bytes())
    cases = manifest["cases"]
    known = {case["title"]: case["id"] for case in cases}
    for title, result, klass, source, body, before, after in CASES:
        ident = known.get(title) or f"common-{max(int(case['id'].split('-')[1]) for case in cases) + 1:03}"
        known[title] = ident
        ok = result != "fail"
        folder = base / ("valid" if ok else "invalid") / ident / "repo"
        write_tree(folder, repository(after, body))
        expected = {"results": [{"check": "L3", "category": "evidence", "result": result}]}
        if klass:
            expected["diagnostics"] = [dict(diag("TYPE-07", SUITE), **{"class": klass})]
        target = base / "expected" / (ident + ".json")
        write_json(target, expected)
        path = folder.relative_to(ROOT).as_posix()
        entry = dict(id=ident, title=title, requirements=["TYPE-07", "TYPE-08", "HEAD-04"], check="L3",
                     category="evidence", normative=True, input=dict(kind="repository", path=path),
                     expected=target.relative_to(ROOT).as_posix(), success=ok)
        if source:
            entry["derivedFrom"] = [{"path": path, "from": f"conformance/{SUITE}/valid/{known[source]}/repo",
                                     "edits": [{"file": "history.yaml", "old": before, "new": after}]}]
        found = [i for i, case in enumerate(cases) if case["id"] == ident]
        if found:
            cases[found[0]] = entry
        else:
            cases.append(entry)
    write_json(index, manifest)


if __name__ == "__main__":
    range_scope_cases()
