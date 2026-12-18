"""Check the code lists and write the files made from them.

The same script is used in afring-codes and euring-codes; the repository is
described in vocabulary.json. Sources (edit these):

    documents.csv     the scheme documents the codes come from (one column each in codes/)
    lists.csv         one row per code list
    codes/<list>.csv  one row per code
    questions.csv     open and answered questions

Written by this script (do not edit):

    datapackage.json  Frictionless description of the CSV files
    skos/<name>.ttl   the lists as SKOS concept schemes (Turtle)
    QUESTIONS.md      the questions, grouped by list

    python build.py           check and write
    python build.py --check   check, and fail if a written file is out of date
"""
import csv
import json
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
CODE_COLUMNS = ["notation", "prefLabel", "definition", "scopeNote", "status", "proposed_by"]
STATUSES = {"accepted", "proposed", "deprecated"}
QUESTION_COLUMNS = ["id", "list", "notation", "question", "evidence", "raised_by", "status", "answer"]


def read(path):
    with open(path, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        return reader.fieldnames, list(reader)


def check():
    meta = json.loads((ROOT / "vocabulary.json").read_text())
    errors = []
    _, documents = read(ROOT / "documents.csv")
    doc_ids = [d["id"] for d in documents]
    _, lists = read(ROOT / "lists.csv")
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
            where = f"codes/{name}.csv, {r['notation']!r}"
            if not r["notation"] or r["notation"] in seen:
                errors.append(f"{where}: notation empty or repeated")
            seen.add(r["notation"])
            if not r["prefLabel"] or not r["definition"]:
                errors.append(f"{where}: prefLabel and definition are required")
            if r["status"] not in STATUSES:
                errors.append(f"{where}: status must be one of {sorted(STATUSES)}")
            used = [d for d in doc_ids if r[d]]
            if r["status"] == "accepted" and not used:
                errors.append(f"{where}: accepted, but no document uses it")
            if r["status"] == "proposed" and (used or not r["proposed_by"]):
                errors.append(f"{where}: proposed codes need proposed_by and no document wording")
        codes[name] = rows
    _, questions = read(ROOT / "questions.csv")
    seen = set()
    for q in questions:
        where = f"questions.csv, {q['id']}"
        if not q["id"] or q["id"] in seen:
            errors.append(f"{where}: id empty or repeated")
        seen.add(q["id"])
        if q["list"] and q["list"] not in codes:
            errors.append(f"{where}: unknown list {q['list']!r}")
        elif q["notation"] and q["notation"] not in {r["notation"] for r in codes.get(q["list"], [])}:
            errors.append(f"{where}: unknown code {q['notation']!r} in {q['list']!r}")
        if q["status"] not in ("open", "answered", "closed") or (q["status"] != "open") != bool(q["answer"]):
            errors.append(f"{where}: status is open (no answer), answered (with the answer) "
                          "or closed (not pursued, with the reason)")
    if errors:
        sys.exit("\n".join(errors))
    return meta, documents, lists, codes, questions


def datapackage(meta, documents, lists, codes):
    def resource(name, path, fields, key):
        return {"name": name, "path": path, "profile": "tabular-data-resource", "format": "csv",
                "mediatype": "text/csv", "encoding": "utf-8",
                "schema": {"fields": fields, "primaryKey": key}}

    def field(name, required=False, enum=None):
        f = {"name": name, "type": "string"}
        constraints = {**({"required": True} if required else {}), **({"enum": enum} if enum else {})}
        return {**f, "constraints": constraints} if constraints else f

    doc_ids = [d["id"] for d in documents]
    code_fields = ([field("notation", True), field("prefLabel", True), field("definition", True), field("scopeNote"),
                    field("status", True, sorted(STATUSES)), field("proposed_by")] + [field(d) for d in doc_ids])
    resources = [
        resource("documents", "documents.csv", [field("id", True), field("title", True), field("date"), field("url")], ["id"]),
        resource("lists", "lists.csv", [field(c, c in ("list", "prefLabel")) for c in
                                        ["list", "prefLabel", "definition", "field", "scopeNote"]], ["list"]),
        resource("questions", "questions.csv", [field(c, c in ("id", "question", "status")) for c in QUESTION_COLUMNS], ["id"]),
    ] + [resource(name, f"codes/{name}.csv", code_fields, ["notation"]) for name in codes]
    return {"name": meta["name"], "title": meta["title"], "description": meta["description"],
            "resources": resources}


def turtle(meta, documents, lists, codes):
    def lit(text):
        return '"' + text.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"@en'

    base = meta["base_iri"]
    out = ["@prefix skos: <http://www.w3.org/2004/02/skos/core#> .",
           "@prefix dcterms: <http://purl.org/dc/terms/> .",
           "@prefix owl: <http://www.w3.org/2002/07/owl#> .", ""]
    for l in lists:
        name = l["list"]
        scheme = f"<{base}{name}>"
        out += [f"{scheme} a skos:ConceptScheme ;", f"  skos:prefLabel {lit(l['prefLabel'])} ;"]
        if l["definition"]:
            out.append(f"  skos:definition {lit(l['definition'])} ;")
        if l["scopeNote"]:
            out.append(f"  skos:scopeNote {lit(l['scopeNote'])} ;")
        out += [f"  dcterms:isPartOf <{base}> .", ""]
        for r in codes[name]:
            concept = f"<{base}{name}/{quote(r['notation'], safe='')}>"
            out += [f"{concept} a skos:Concept ;", f"  skos:inScheme {scheme} ;", f"  skos:topConceptOf {scheme} ;",
                    f'  skos:notation "{r["notation"]}" ;', f"  skos:prefLabel {lit(r['prefLabel'])} ;",
                    f"  skos:definition {lit(r['definition'])} ;"]
            if r["scopeNote"]:
                out.append(f"  skos:scopeNote {lit(r['scopeNote'])} ;")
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
            members = [r["notation"] for r in codes[name] if r[d["id"]]]
            if members:
                out += [f"<{base}{name}/{d['id']}> a skos:Collection ;",
                        f"  skos:prefLabel {lit(l['prefLabel'] + ' in ' + d['title'])} ;",
                        "  skos:member " + ", ".join(f"<{base}{name}/{quote(m, safe='')}>" for m in members) + " .", ""]
    return "\n".join(out)


def questions_md(meta, lists, questions):
    labels = {l["list"]: l["prefLabel"] for l in lists}
    out = [f"# Questions on the {meta['title']}", "",
           "Written by `build.py` from `questions.csv`: edit that file. When a question is answered,",
           "change the code lists, set `status` to `answered`, write the `answer`, and add the decision to",
           "CHANGELOG.md. A question that will not be pursued is `closed`, with the reason in `answer`.", ""]
    for status, title in (("open", "Open"), ("answered", "Answered"), ("closed", "Closed without a decision")):
        group = [q for q in questions if q["status"] == status]
        if not group:
            continue
        out += [f"## {title}", ""]
        for name in [l["list"] for l in lists] + [""]:
            items = [q for q in group if q["list"] == name]
            if not items:
                continue
            out += [f"### {labels.get(name, 'General')}", ""]
            for q in items:
                code = f" (code `{q['notation']}`)" if q["notation"] else ""
                out.append(f"- **{q['id']}**{code}: {q['question']}")
                if q["evidence"]:
                    out.append(f"  {q['evidence']}")
                if q["raised_by"]:
                    out.append(f"  *Raised by {q['raised_by']}.*")
                if q["answer"]:
                    out.append(f"  **{'Answer' if status == 'answered' else 'Why closed'}:** {q['answer']}")
            out.append("")
    return "\n".join(out)


def main():
    meta, documents, lists, codes, questions = check()
    written = {
        ROOT / "datapackage.json": json.dumps(datapackage(meta, documents, lists, codes), indent=2, ensure_ascii=False) + "\n",
        ROOT / "skos" / f"{meta['name']}.ttl": turtle(meta, documents, lists, codes),
        ROOT / "QUESTIONS.md": questions_md(meta, lists, questions),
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
    print(f"{sum(len(r) for r in codes.values())} codes in {len(codes)} lists, "
          f"{sum(q['status'] == 'open' for q in questions)} open questions" + (f"; wrote {', '.join(map(str, stale))}" if stale and "--check" not in sys.argv else ""))


if __name__ == "__main__":
    main()
