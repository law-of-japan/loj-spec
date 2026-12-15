"""Expand the hand-written input byte cases (BASIC-02 of loj/v1alpha4, CORE-03 of common/v1alpha3).

No parser or validator is used. Run after author_heading_marker_cases.py. The cases are appended to the manifest,
matched by title.
"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
PKG = "loj/v1alpha4"
P = "conformance/v1alpha4"
LAW = "20990101-act-1"
BOM = b"\xef\xbb\xbf"

MAIN = "# 第一条\n<!-- loj:paragraph number=1 -->\n架空の雲を保管する。\n<!-- loj:end-paragraph -->\n"


def write(path, data):
    dest = ROOT / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(data, str):
        data = data.encode()
    elif not isinstance(data, bytes):
        data = (json.dumps(data, indent=2, ensure_ascii=False) + "\n").encode()
    dest.write_bytes(data)


def manifest_text():
    return (f"schemaVersion: {PKG}\nlaw:\n  id: {LAW}\n  title: 架空の法令\n  type: act\n  number: 架空法律第一号\n"
            "  promulgatedAt: '2099-01-01'\n  language: ja\ndocuments:\n  - path: main.md\n    parent: main\n")


# (title, bytes of law.yaml, bytes of main.md, rule). The rule is read from CORE-03 and BASIC-02, not from a validator.
CASES = [
    ("law.yamlのBOM", BOM + manifest_text().encode(), MAIN.encode(), "BASIC-02"),
    ("law.yamlのNUL", manifest_text().replace("架空の法令", "架空の\x00法令").encode(), MAIN.encode(), "BASIC-02"),
    ("law.yamlの単独のCR", manifest_text().replace("\n", "\r").encode(), MAIN.encode(), "BASIC-02"),
    ("law.yamlのLFの中の一か所の単独のCR", manifest_text().replace("ja\n", "ja\r", 1).encode(), MAIN.encode(), "BASIC-02"),
    # A byte sequence that cannot be decoded as UTF-8 is a violation, not an unreadable input (VAL-04).
    ("law.yamlのUTF-8としてデコードできないバイトの列",
     manifest_text().encode().replace("架空の法令".encode(), "架空の".encode() + b"\xff" + "法令".encode()), MAIN.encode(),
     "BASIC-02"),
    # The version is read from the schemaVersion line (VAL-04). Bytes that cannot be decoded, or a NUL, in that line
    # make the value unreadable: the input is unprocessable, not a violation. Bytes elsewhere do not hinder reading it.
    ("law.yamlのschemaVersionの値の中のデコードできないバイトの列",
     manifest_text().encode().replace(b"loj/v1alpha4", b"loj/v1alpha4\xff", 1), MAIN.encode(), "BASIC-01"),
    ("law.yamlのschemaVersionの行の中のNUL",
     manifest_text().replace(f"schemaVersion: {PKG}", f"schemaVersion: {PKG} \x00", 1).encode(), MAIN.encode(),
     "BASIC-01"),
    ("law.yamlのschemaVersionの行より前の行のデコードできないバイトの列",
     b"# \xff\n" + manifest_text().encode(), MAIN.encode(), "BASIC-02"),
    # The value of the schemaVersion line includes a trailing comment, so the version is unreadable (VAL-04) though
    # the line would be read as YAML. The undecodable bytes are in another line.
    ("law.yamlのschemaVersionの行の行末のコメントとほかの行のデコードできないバイトの列",
     b"# \xff\n" + manifest_text().replace(f"schemaVersion: {PKG}", f"schemaVersion: {PKG} # 注", 1).encode(),
     MAIN.encode(), "BASIC-01"),
    # The reason for an unknown schemaVersion is shown by the format rule of the kind given by the placement, in the
    # newest version of that kind paired with common/v1alpha3 (VAL-04).
    ("law.yamlの知らない版のschemaVersion",
     manifest_text().replace(PKG, "loj/v1alpha9", 1).encode(), MAIN.encode(), "BASIC-01"),
    ("law.yamlのほかの種類のschemaVersion",
     manifest_text().replace(PKG, "loj-history/v1alpha2", 1).encode(), MAIN.encode(), "BASIC-01"),
]


def main():
    index = ROOT / P / "manifest.json"
    manifest = json.loads(index.read_text(encoding="utf-8"))
    ours = {title for title, *_ in CASES}
    manifest["cases"] = [c for c in manifest["cases"] if c["title"] not in ours]
    for n, (title, law_yaml, main_md, rule) in enumerate(CASES, len(manifest["cases"]) + 1):
        ident = f"pkg-{n:03}"
        folder = f"{P}/invalid/{ident}"
        write(folder + "/law.yaml", law_yaml)
        write(folder + "/main.md", main_md)
        path = f"{P}/expected/{ident}.json"
        diagnostic = {"rule": rule, "class": "error", "schemaVersion": PKG}
        if rule == "BASIC-01":
            # Unprocessable: L0 is incomplete and the reason does not make it fail (VAL-04).
            write(path, dict(results=[dict(check="L0", result="incomplete")], diagnostics=[diagnostic]))
            # Without a byte violation the reason is an inexact value (CORE-02), not the byte rules (CORE-03).
            bytes_bad = b"\xff" in law_yaml or b"\x00" in law_yaml
            requirements = [rule, "VAL-04", "CORE-03" if bytes_bad else "CORE-02"]
        else:
            write(path, dict(diagnostics=[diagnostic]))
            # A byte violation outside the schemaVersion line does not hinder reading the version (VAL-04).
            requirements = [rule, "CORE-03"] + (["VAL-04"] if "schemaVersion" in title else [])
        manifest["cases"].append(dict(id=ident, title=title, requirements=requirements, check="L0", normative=True,
                                      input=dict(kind="package", path=folder + "/law.yaml"), expected=path,
                                      success=False))
    write(P + "/manifest.json", manifest)


if __name__ == "__main__":
    main()
