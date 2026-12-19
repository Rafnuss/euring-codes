"""Check the code lists and write the files made from them.

The same script is used in afring-codes and euring-codes. Sources (edit these):

    codes/<list>.csv  one row per code; the columns after proposed_by are the scheme
                      documents, whose titles and links are the table "The scheme
                      documents" in README.md
    lists.csv         one row per code list
    datapackage.json  name, title, description and id (the base IRI of the SKOS files);
                      the resources are rewritten by this script

Written by this script (do not edit):

    datapackage.json  the resources: Frictionless description of the CSV files
    skos/<name>.ttl   the lists as SKOS concept schemes (Turtle)
    README.md         only the rows of the table of code lists

    python build.py           check and write
    python build.py --check   check, and fail if a written file is out of date

Questions about the codes are GitHub issues, not files.
"""
import csv
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
CODE_COLUMNS = ["code", "label", "definition", "note", "status", "proposed_by"]
LIST_COLUMNS = ["list", "label", "definition", "field", "note"]
STATUSES = {"accepted", "proposed", "deprecated"}


def read(path):
    with open(path, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        return reader.fieldnames, list(reader)


def readme_documents():
    """The scheme documents: the table of `id` | [title](url) rows in README.md."""
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    return [{"id": m[0], "title": m[1], "url": m[2]}
            for m in re.findall(r"^\| `(\w+)` \| \[(.+)\]\((\S+)\) \|$", text, re.M)]


def check():
    meta = json.loads((ROOT / "datapackage.json").read_text(encoding="utf-8"))
    documents = readme_documents()
    errors = []
    doc_ids = [d["id"] for d in documents]
    if not doc_ids:
        errors.append("README.md: no table of scheme documents found")
    columns, lists = read(ROOT / "lists.csv")
    if columns != LIST_COLUMNS:
        errors.append(f"lists.csv: columns must be {LIST_COLUMNS}")
    list_names = [l["list"] for l in lists]
    files = sorted(p.stem for p in (ROOT / "codes").glob("*.csv"))
    for name in set(files) ^ set(list_names):
        errors.append(f"{name}: in lists.csv or codes/ but not both")
    codes = {}
    for name in [n for n in list_names if n in files]:
        columns, rows = read(ROOT / "codes" / f"{name}.csv")
        if columns != CODE_COLUMNS + doc_ids:
            errors.append(f"codes/{name}.csv: columns must be {CODE_COLUMNS + doc_ids}")
            continue
        seen = set()
        for r in rows:
            where = f"codes/{name}.csv, {r['code']!r}"
            if not r["code"] or r["code"] in seen:
                errors.append(f"{where}: code empty or repeated")
            seen.add(r["code"])
            if not r["label"] or not r["definition"]:
                errors.append(f"{where}: label and definition are required")
            if r["status"] not in STATUSES:
                errors.append(f"{where}: status must be one of {sorted(STATUSES)}")
            used = [d for d in doc_ids if r[d]]
            if r["status"] == "accepted" and not used:
                errors.append(f"{where}: accepted, but no document uses it")
            if r["status"] == "proposed" and (used or not r["proposed_by"]):
                errors.append(f"{where}: proposed codes need proposed_by and no document wording")
        codes[name] = rows
    if errors:
        sys.exit("\n".join(errors))
    return meta, documents, lists, codes


def datapackage(meta, documents, codes):
    def resource(name, path, fields, key):
        return {"name": name, "path": path, "profile": "tabular-data-resource", "format": "csv",
                "mediatype": "text/csv", "encoding": "utf-8",
                "schema": {"fields": fields, "primaryKey": key}}

    def field(name, required=False, enum=None):
        f = {"name": name, "type": "string"}
        constraints = {**({"required": True} if required else {}), **({"enum": enum} if enum else {})}
        return {**f, "constraints": constraints} if constraints else f

    doc_ids = [d["id"] for d in documents]
    code_fields = ([field("code", True), field("label", True), field("definition", True), field("note"),
                    field("status", True, sorted(STATUSES)), field("proposed_by")] + [field(d) for d in doc_ids])
    resources = [
        resource("lists", "lists.csv", [field(c, c in ("list", "label")) for c in LIST_COLUMNS], ["list"]),
    ] + [resource(name, f"codes/{name}.csv", code_fields, ["code"]) for name in codes]
    return {"name": meta["name"], "id": meta["id"], "title": meta["title"],
            "description": meta["description"], "resources": resources}


def turtle(meta, documents, lists, codes):
    """CSV column -> SKOS: code = skos:notation, label = skos:prefLabel, note = skos:scopeNote."""
    def lit(text):
        return '"' + text.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"@en'

    base = meta["id"]
    out = ["@prefix skos: <http://www.w3.org/2004/02/skos/core#> .",
           "@prefix dcterms: <http://purl.org/dc/terms/> .",
           "@prefix owl: <http://www.w3.org/2002/07/owl#> .", ""]
    for l in lists:
        name = l["list"]
        scheme = f"<{base}{name}>"
        out += [f"{scheme} a skos:ConceptScheme ;", f"  skos:prefLabel {lit(l['label'])} ;"]
        if l["definition"]:
            out.append(f"  skos:definition {lit(l['definition'])} ;")
        if l["note"]:
            out.append(f"  skos:scopeNote {lit(l['note'])} ;")
        out += [f"  dcterms:isPartOf <{base}> .", ""]
        for r in codes[name]:
            concept = f"<{base}{name}/{quote(r['code'], safe='')}>"
            out += [f"{concept} a skos:Concept ;", f"  skos:inScheme {scheme} ;", f"  skos:topConceptOf {scheme} ;",
                    f'  skos:notation "{r["code"]}" ;', f"  skos:prefLabel {lit(r['label'])} ;",
                    f"  skos:definition {lit(r['definition'])} ;"]
            if r["note"]:
                out.append(f"  skos:scopeNote {lit(r['note'])} ;")
            if r["status"] == "proposed":
                out.append(f"  skos:editorialNote {lit('Proposed by ' + r['proposed_by'] + '; not in any scheme document.')} ;")
            if r["status"] == "deprecated":
                out.append("  owl:deprecated true ;")
            for d in documents:
                if r[d["id"]]:
                    out.append(f"  skos:altLabel {lit(r[d['id']])} ;")
            out[-1] = out[-1][:-2] + " ."
            out.append("")
        for d in documents:
            members = [r["code"] for r in codes[name] if r[d["id"]]]
            if members:
                out += [f"<{base}{name}/{d['id']}> a skos:Collection ;",
                        f"  skos:prefLabel {lit(l['label'] + ' in ' + d['title'])} ;",
                        "  skos:member " + ", ".join(f"<{base}{name}/{quote(m, safe='')}>" for m in members) + " .", ""]
    return "\n".join(out)


def readme_with_lists(lists):
    """README.md with the rows of the table of code lists rewritten from lists.csv."""
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    rows = "\n".join(f"| [{l['label']}](codes/{l['list']}.csv) | {l['field']} |" for l in lists) + "\n"
    new, n = re.subn(r"(^\| List \|[^\n]*\|\n\|---\|---\|\n)(?:\|[^\n]*\n)+", lambda m: m[1] + rows, text, flags=re.M)
    if n != 1:
        sys.exit("README.md: need one table starting with '| List |'")
    return new


def main():
    meta, documents, lists, codes = check()
    written = {
        ROOT / "datapackage.json": json.dumps(datapackage(meta, documents, codes), indent=2, ensure_ascii=False) + "\n",
        ROOT / "skos" / f"{meta['name']}.ttl": turtle(meta, documents, lists, codes),
        ROOT / "README.md": readme_with_lists(lists),
    }
    stale = []
    for path, text in written.items():
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            stale.append(path.relative_to(ROOT))
            if "--check" not in sys.argv:
                path.parent.mkdir(exist_ok=True)
                path.write_text(text, encoding="utf-8")
    if "--check" in sys.argv and stale:
        sys.exit(f"out of date, run python build.py: {', '.join(map(str, stale))}")
    print(f"{sum(len(r) for r in codes.values())} codes in {len(codes)} lists"
          + (f"; wrote {', '.join(map(str, stale))}" if stale and "--check" not in sys.argv else ""))


if __name__ == "__main__":
    main()
