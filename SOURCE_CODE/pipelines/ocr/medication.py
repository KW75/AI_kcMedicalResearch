"""OCR -> Medication (launcher menu 8, option 4; Session 54).

Every file in input/ocr/ (PDF, images, .docx, .txt, .eml; .doc refused) ->
ONE combined drug list -> per drug: brand name, generic name, dosage and
indication, route of metabolism, special precautions, use in sports, use in
pregnancy (max 5 bullets each, enforced here) -> if 2+ drugs, an interaction
check on a new page. Output: output/ocr/<header>_MEDICATION.md/.html/.docx/.pdf.
Process record: reports/ocr/<header>/ (OCR text + every AI reply, the list
as JSON, run_log.txt). The AI does the reading; the program merges, caps
bullets and flags names not found in the document text.
"""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

from . import engine, finance, output, reader

MAX_BULLETS = 5
SECTIONS = (
    ("brand", "Pharmaceutical (brand) name"),
    ("generic", "Generic name"),
    ("dosage_indication", "Dosage and indication"),
    ("metabolism", "Route of metabolism"),
    ("precautions", "Special precautions"),
    ("sports", "Use in sports"),
    ("pregnancy", "Use in pregnancy"),
)
LIST_PROMPT = (
    "TASK: medication list. Below is the text of one document (prescription, "
    "drug chart, discharge letter or label). Reply with ONE JSON object and "
    'nothing else: {"drugs": [ {"as_written": the drug exactly as printed, '
    '"generic": the generic (INN) name, "brand": the brand name if printed '
    'else "", "strength": e.g. "500 mg" or "", "directions": dose and '
    'frequency as printed or ""} ]}. List each drug once. Use only what the '
    "text shows; do not add drugs. If there are none, reply {\"drugs\": []}."
)
INFO_PROMPT = (
    "TASK: drug information for <<DRUG>> (directions on the document: "
    "<<DIR>>). Reply with ONE JSON object and nothing else, with these keys, "
    "each a list of at most 5 short bullet strings: "
    + ", ".join(f'"{k}" ({label})' for k, label in SECTIONS)
    + '. "sports": status on the WADA Prohibited List (in/out of competition, '
    'TUE needed?). "pregnancy": a risk summary, not a letter category. '
    'If unsure, say "uncertain - check a reference".'
)
INTERACTION_PROMPT = (
    "TASK: drug interactions. Check EVERY pair listed under Pairs. Use the "
    "generic names exactly as listed. Also report duplicate therapy (two "
    "drugs of the same class or with the same effect) as an interaction. "
    'Reply with ONE JSON object and nothing else: {"interactions": [ '
    '{"drug_a": "...", "drug_b": "...", "severity": "major" | "moderate" | '
    '"minor" | "none", "effect": [max 3 bullets], "advice": [max 3 bullets]} '
    ']}, with one entry for EVERY pair; use "none" and empty lists when there '
    "is no clinically relevant interaction."
)
DISCLAIMER = (
    "AI-generated drug information for orientation only. It can be wrong, "
    "incomplete or out of date (WADA lists change every year). Check against "
    "the product information, a current formulary and a pharmacist before any "
    "clinical use. The interaction check is not exhaustive: no listed "
    "interaction does NOT mean the combination is safe."
)
_MARK = re.compile(r"^\s*(?:[-*\u2022\u00b7]|\d+[.)])\s*")


def _norm(s):
    return re.sub(r"[^a-z0-9]", "", str(s or "").lower())


def _key(d):
    return _norm(d.get("generic") or d.get("as_written"))


def _label(d):
    name = d.get("generic") or d.get("as_written") or "?"
    extra = ", ".join(x for x in (d.get("brand"), d.get("strength")) if x)
    return f"{name} ({extra})" if extra else name


def _bullets(value, limit=MAX_BULLETS):
    """List of clean bullet strings, cut to limit; (items, was_cut)."""
    if isinstance(value, str):
        value = value.splitlines()
    if not isinstance(value, list):
        return [], False
    items = [_MARK.sub("", " ".join(str(v).split())) for v in value]
    items = [i for i in items if i]
    return items[:limit], len(items) > limit


def repair_json(text):
    """Fix brackets a model closed wrongly (e.g. '"a"}' where '"a"]}' was
    meant) and drop stray closers. Text inside quotes is copied unchanged.
    Returns the repaired text, or None (no object, or cut off in a string)."""
    start = text.find("{")
    if start < 0:
        return None
    out, stack, in_str, esc = [], [], False, False
    for ch in text[start:]:
        if in_str:
            out.append(ch)
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            continue
        if ch == '"':
            in_str = True
        elif ch in "{[":
            stack.append(ch)
        elif ch in "}]":
            want = "{" if ch == "}" else "["
            if want not in stack:
                continue  # stray closer: drop it
            while stack[-1] != want:
                out.append("}" if stack.pop() == "{" else "]")
            stack.pop()
            out.append(ch)
            if not stack:
                break  # the object is complete; ignore the rest
            continue
        out.append(ch)
    if in_str:
        return None
    out.extend("}" if s == "{" else "]" for s in reversed(stack))
    return "".join(out)


def parse_json(reply):
    """(data, repaired): the normal parse first, then the bracket repair."""
    data = finance.parse_reply(reply)
    if data is not None:
        return data, False
    fixed = repair_json(reply)
    if fixed:
        try:
            data = json.loads(fixed)
        except ValueError:
            return None, False
        if isinstance(data, dict):
            return data, True
    return None, False


def name_in_text(item, text):
    low = text.lower()
    return any(w and w.lower() in low
               for w in (item["as_written"], item["generic"], item["brand"]))


def extract_drugs(text, call):
    """(drugs, AI reply, flags) for one document."""
    flags = []
    budget = engine._budget_chars()
    if len(text) > budget:
        text = text[:budget]
        flags.append("document text cut to fit the model")
    reply = call(LIST_PROMPT + "\n\n" + text).strip()
    data = parse_json(reply)[0]
    if data is None or not isinstance(data.get("drugs"), list):
        return [], reply, flags + ["AI reply was not a JSON drug list"]
    drugs = []
    for d in data["drugs"]:
        if not isinstance(d, dict):
            continue
        item = {k: " ".join(str(d.get(k) or "").split())
                for k in ("as_written", "generic", "brand", "strength", "directions")}
        if item["generic"] or item["as_written"]:
            item["in_text"] = name_in_text(item, text)
            drugs.append(item)
    return drugs, reply, flags


def combine(per_file):
    """[(file name, drugs)] -> one list, one entry per generic name."""
    merged = {}
    for fname, drugs in per_file:
        for d in drugs:
            m = merged.get(_key(d))
            if m is None:
                m = merged[_key(d)] = {**d, "sources": [], "flags": []}
            else:
                for k in ("brand", "strength", "directions"):
                    if d[k] and d[k] not in m[k].split(" / "):
                        m[k] = f"{m[k]} / {d[k]}" if m[k] else d[k]
                m["in_text"] = m["in_text"] or d["in_text"]
            if fname not in m["sources"]:
                m["sources"].append(fname)
    out = list(merged.values())
    for m in out:
        if not m["in_text"]:
            m["flags"].append("name not found in the document text - check")
    return out


def confirm_list(drugs, input_fn, log):
    """Show the combined list; numbers typed = left out. None = cancelled."""
    log("")
    log(f"Combined medication list ({len(drugs)}):")
    for i, d in enumerate(drugs, 1):
        check = f"  [CHECK: {'; '.join(d['flags'])}]" if d["flags"] else ""
        log(f"  {i}. {_label(d)} - {', '.join(d['sources'])}{check}")
    if input_fn is None:
        return drugs
    while True:
        try:
            ans = input_fn("Enter = use this list; numbers to leave out "
                           "(e.g. 2 5 or 2,5): ").strip()
        except EOFError:
            log("No keyboard: list used as shown.")
            return drugs
        except KeyboardInterrupt:
            log("Cancelled. Nothing written.")
            return None
        if not ans:
            return drugs
        toks = ans.replace(",", " ").split()
        if toks and all(t.isdigit() and 1 <= int(t) <= len(drugs) for t in toks):
            drop = {int(t) for t in toks}
            kept = [d for i, d in enumerate(drugs, 1) if i not in drop]
            log(f"Left out {len(drop)}; using {len(kept)}.")
            return kept
        log(f"  Not understood: {ans!r}. Type numbers 1-{len(drugs)}, "
            f"separated by spaces or commas; Enter = use the list.")


def drug_info(d, call):
    prompt = (INFO_PROMPT.replace("<<DRUG>>", _label(d))
              .replace("<<DIR>>", d.get("directions") or "not stated"))
    reply = call(prompt).strip()
    data = parse_json(reply)[0]
    if data is None:
        return {k: [] for k, _ in SECTIONS}, reply, ["AI reply was not a JSON object"]
    info, flags = {}, []
    for key, label in SECTIONS:
        info[key], cut = _bullets(data.get(key))
        if cut:
            flags.append(f"{label}: cut to {MAX_BULLETS} bullets")
        if not info[key]:
            flags.append(f"{label}: no answer")
    return info, reply, flags


def check_interactions(drugs, call):
    listed = "\n".join(f"- {d.get('generic') or d['as_written']}"
                       f" ({d.get('strength') or 'strength not stated'})" for d in drugs)
    names = [d.get("generic") or d["as_written"] for d in drugs]
    pairs = "\n".join(f"- {a} + {b}" for i, a in enumerate(names) for b in names[i + 1:])
    reply = call(INTERACTION_PROMPT + "\n\nDrugs:\n" + listed
                 + "\n\nPairs:\n" + pairs).strip()
    data, repaired = parse_json(reply)
    if data is None or not isinstance(data.get("interactions"), list):
        return None, reply, ["AI reply was not a JSON interaction list"]
    flags = (["AI reply had broken brackets - repaired; check the rows against "
              "INTERACTIONS_reply.txt"] if repaired else [])
    keys = {_key(d) for d in drugs}
    rows = []
    for it in data["interactions"]:
        if not isinstance(it, dict):
            continue
        a, b = str(it.get("drug_a") or "").strip(), str(it.get("drug_b") or "").strip()
        row = {"drug_a": a, "drug_b": b,
               "severity": str(it.get("severity") or "").strip().lower() or "not stated",
               "effect": _bullets(it.get("effect"), 3)[0],
               "advice": _bullets(it.get("advice"), 3)[0], "flags": []}
        if _norm(a) not in keys or _norm(b) not in keys:
            row["flags"].append("drug not in the list - check")
        rows.append(row)
    return rows, reply, flags


GROUP_SIZE = 4  # drugs per interaction call; every pair shares a call
SEVERITY_ORDER = {"major": 0, "moderate": 1, "minor": 2, "not stated": 3, "none": 4}


def _rank(row):
    return SEVERITY_ORDER.get(row["severity"], 3)


def interaction_groups(drugs, size=GROUP_SIZE):
    """Groups of at most `size` drugs so that every pair shares a group.
    <= size drugs: one group. More: blocks of size//2, one group per pair of
    blocks (10 drugs -> 5 blocks -> 10 calls of 4 drugs)."""
    drugs = list(drugs)
    if len(drugs) <= size:
        return [drugs]
    half = max(1, size // 2)
    blocks = [drugs[i:i + half] for i in range(0, len(drugs), half)]
    return [blocks[i] + blocks[j] for i in range(len(blocks))
            for j in range(i + 1, len(blocks))]


def check_all_interactions(drugs, call, log=print):
    """Session 54 (B): every pair, in calls of at most GROUP_SIZE drugs.
    Returns {"rows", "unchecked", "replies"}. rows None = no reply could be
    read; unchecked = pairs no readable reply answered (named in the report)."""
    label = {_key(d): d.get("generic") or d["as_written"] for d in drugs}
    keys = list(label)
    want = [(a, b) for i, a in enumerate(keys) for b in keys[i + 1:]]
    groups = interaction_groups(drugs)
    best, sevs, extra, replies, read_any = {}, {}, [], [], False
    for n, group in enumerate(groups, 1):
        log(f"Interaction check {n}/{len(groups)}: "
            + ", ".join(d.get("generic") or d["as_written"] for d in group))
        rows, reply, flags = check_interactions(group, call)
        replies.append(f"--- call {n}/{len(groups)} ---\n{reply}")
        for f in flags:
            log(f"    CHECK: {f}")
        if rows is None:
            continue
        read_any = True
        for r in rows:
            pair = frozenset((_norm(r["drug_a"]), _norm(r["drug_b"])))
            if len(pair) != 2 or not pair <= set(keys):
                if r["severity"] != "none":
                    extra.append(r)
                continue
            sevs.setdefault(pair, set()).add(r["severity"])
            if pair not in best or _rank(r) < _rank(best[pair]):
                best[pair] = r
    text = "\n\n".join(replies)
    if not read_any:
        return {"rows": None, "unchecked": [], "replies": text}
    rows = []
    for pair, r in best.items():
        if len(sevs[pair]) > 1:
            r["flags"].append("calls disagreed on severity ("
                              + ", ".join(sorted(sevs[pair]))
                              + ") - the most severe is shown")
        if r["severity"] != "none":
            rows.append(r)
    rows.sort(key=_rank)
    unchecked = [f"{label[a]} + {label[b]}" for a, b in want
                 if frozenset((a, b)) not in best]
    log(f"Interaction check: {len(want) - len(unchecked)} of {len(want)} pairs answered")
    return {"rows": rows + extra, "unchecked": unchecked, "replies": text}


# ---- writers ---------------------------------------------------------------
def _interaction_lines(inter):
    if inter is None:
        return ["Only one drug: no interaction check."]
    if inter["rows"] is None:
        return ["Interaction check NOT done: the AI reply could not be read "
                "(see INTERACTIONS_reply.txt in the reports folder). Check "
                "the interactions with a pharmacist or an interaction "
                "reference."]
    out = []
    if not inter["rows"]:
        out.append("The AI listed no interactions for the pairs it answered. "
                   "This does NOT prove there are none.")
    for r in inter["rows"]:
        chk = f" [CHECK: {'; '.join(r['flags'])}]" if r["flags"] else ""
        out.append(f"{r['drug_a']} + {r['drug_b']} - {r['severity']}{chk}")
        out += [f"  Effect: {e}" for e in r["effect"]]
        out += [f"  Advice: {a}" for a in r["advice"]]
    unchecked = inter.get("unchecked") or []
    if unchecked:
        out.append(f"NOT checked - the AI gave no answer for {len(unchecked)} "
                   "pair(s); check them in an interaction reference: "
                   + "; ".join(unchecked))
    return out


def build_markdown(header, drugs, infos, inter, model):
    md = [f"# {header} - Medication", "", f"*{DISCLAIMER}*", "",
          "## Medication list", ""]
    for i, d in enumerate(drugs, 1):
        chk = f" **CHECK: {'; '.join(d['flags'])}**" if d["flags"] else ""
        md.append(f"{i}. {_label(d)} - {d.get('directions') or ''} "
                  f"(from {', '.join(d['sources'])}){chk}")
    for d, (info, flags) in zip(drugs, infos):
        md += ["", f"## {_label(d)}", ""]
        for key, label in SECTIONS:
            md += [f"### {label}", ""] + ([f"- {b}" for b in info[key]]
                                          or ["- (no answer)"]) + [""]
        md += [f"*CHECK: {f}*" for f in flags]
    md += ["", "---", "", "## Drug interactions", ""]
    md += [f"    {l}" if l.startswith("  ") else f"- {l}" for l in _interaction_lines(inter)]
    md += ["", "---", "", f"*{output.ai_note(model)}*", ""]
    return "\n".join(md)


def build_html_pages(header, drugs, infos, inter, model):
    """[page 1: list + drug information, page 2: interactions]."""
    e = html.escape
    p1 = [f"<h1>{e(header)} - Medication</h1><p><i>{e(DISCLAIMER)}</i></p>",
          "<h2>Medication list</h2><ol>"]
    for d in drugs:
        chk = f" <b>CHECK: {e('; '.join(d['flags']))}</b>" if d["flags"] else ""
        p1.append(f"<li>{e(_label(d))} - {e(d.get('directions') or '')} "
                  f"(from {e(', '.join(d['sources']))}){chk}</li>")
    p1.append("</ol>")
    for d, (info, flags) in zip(drugs, infos):
        p1.append(f"<h2>{e(_label(d))}</h2>")
        for key, label in SECTIONS:
            items = "".join(f"<li>{e(b)}</li>" for b in info[key]) or "<li>(no answer)</li>"
            p1.append(f"<h3>{e(label)}</h3><ul>{items}</ul>")
        p1 += [f"<p><i>CHECK: {e(f)}</i></p>" for f in flags]
    p2 = ["<h2>Drug interactions</h2><ul>"]
    p2 += [f"<li>{e(l.strip())}</li>" for l in _interaction_lines(inter)]
    p2.append(f"</ul><p><i>{e(DISCLAIMER)}</i></p><p>{e(output.ai_note(model))}</p>")
    return ["".join(p1), "".join(p2)]


def write_docx(path, header, drugs, infos, inter, model):
    import docx  # lazy
    c = lambda s: output._clean(s) or ""
    doc = docx.Document()
    doc.add_heading(c(f"{header} - Medication"), level=0)
    doc.add_paragraph(DISCLAIMER).runs[0].italic = True
    doc.add_heading("Medication list", level=1)
    for d in drugs:
        chk = f"  CHECK: {'; '.join(d['flags'])}" if d["flags"] else ""
        doc.add_paragraph(c(f"{_label(d)} - {d.get('directions') or ''} "
                            f"(from {', '.join(d['sources'])}){chk}"),
                          style="List Number")
    for d, (info, flags) in zip(drugs, infos):
        doc.add_heading(c(_label(d)), level=1)
        for key, label in SECTIONS:
            doc.add_heading(label, level=3)
            for b in info[key] or ["(no answer)"]:
                doc.add_paragraph(c(b), style="List Bullet")
        for f in flags:
            doc.add_paragraph(c(f"CHECK: {f}"))
    doc.add_page_break()  # the interaction check starts on a new page
    doc.add_heading("Drug interactions", level=1)
    for l in _interaction_lines(inter):
        doc.add_paragraph(c(l.strip()),
                          style="List Bullet 2" if l.startswith("  ") else "List Bullet")
    doc.add_paragraph(output.ai_note(model))
    doc.save(str(path))


def write_pdf(path, pages, css=finance._CSS):
    import fitz  # lazy: PyMuPDF Story; each html page starts a new PDF page
    writer = fitz.DocumentWriter(str(path))
    box = fitz.paper_rect("a4")
    where = box + (36, 36, -36, -36)
    for page in pages:
        story = fitz.Story(html=f"<style>{css}</style>{page}")
        for _ in range(finance.MAX_PDF_PAGES):
            dev = writer.begin_page(box)
            more, _ = story.place(where)
            story.draw(dev)
            writer.end_page()
            if not more:
                break
    writer.close()


def write_outputs(out_dir, header, drugs, infos, inter, model, log=print):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    pages = build_html_pages(header, drugs, infos, inter, model)
    page_html = ("<!DOCTYPE html><html><head><meta charset='utf-8'><style>"
                 + finance._CSS + "</style></head><body>" + pages[0]
                 + "<div style='page-break-before:always'>" + pages[1]
                 + "</div></body></html>\n")
    jobs = {
        "md": lambda p: p.write_text(build_markdown(header, drugs, infos, inter, model),
                                     encoding="utf-8"),
        "html": lambda p: p.write_text(page_html, encoding="utf-8"),
        "docx": lambda p: write_docx(p, header, drugs, infos, inter, model),
        "pdf": lambda p: write_pdf(p, pages),
    }
    paths = {}
    for kind, fn in jobs.items():
        p = out / f"{header}_MEDICATION.{kind}"
        try:
            fn(p)
            paths[kind] = p
        except Exception as exc:  # one format failing keeps the others
            log(f"    WARNING: {kind} not written: {exc}")
            paths[kind] = None
    return paths


def run_medication(folder, out_dir, name, model, call=None, now=None, log=print,
                   records_root=None, input_fn=None) -> dict:
    folder = Path(folder)
    files = reader.list_inputs(folder)
    if not files:
        raise ValueError(f"No files in {folder}")
    call = call or engine.ollama_call(model)
    lines = []
    outer = log

    def log(msg=""):
        lines.append(str(msg))
        outer(msg)

    header = engine.unique_header(name, out_dir, records_root, now)
    rec_dir = engine._rec_dir(records_root, header) or Path(out_dir) / "records" / header
    rec_dir.mkdir(parents=True, exist_ok=True)
    result = {"header": header, "records": [], "failed": [], "summary": None,
              "drugs": [], "paths": {}}

    def save_log():
        (rec_dir / "run_log.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")

    per_file = []
    for i, path in enumerate(files, 1):
        log(f"[{i}/{len(files)}] {path.name}")
        try:
            text = finance.read_text(path, call, log)
            drugs, reply, flags = extract_drugs(text, call)
            (rec_dir / f"{path.stem}_OCR.txt").write_text(
                text + "\n\n--- AI drug list ---\n" + reply + "\n", encoding="utf-8")
            for f in flags:
                log(f"    CHECK: {f}")
            log(f"    {len(drugs)} drug(s) found")
            per_file.append((path.name, drugs))
            result["records"].append(path.name)
        except Exception as exc:
            log(f"    FAILED: {exc}")
            result["failed"].append((path.name, str(exc)))

    drugs = combine(per_file)
    if not drugs:
        log("No drugs found. Nothing written.")
        save_log()
        return result
    drugs = confirm_list(drugs, input_fn, log)
    if not drugs:
        save_log()
        return result

    infos = []
    for i, d in enumerate(drugs, 1):
        log(f"Drug information {i}/{len(drugs)}: {_label(d)}")
        info, reply, flags = drug_info(d, call)
        (rec_dir / f"DRUG_{_key(d)[:40] or i}_reply.txt").write_text(reply + "\n",
                                                                     encoding="utf-8")
        for f in flags:
            log(f"    CHECK: {f}")
        infos.append((info, flags))

    inter = None
    if len(drugs) >= 2:
        inter = check_all_interactions(drugs, call, log)
        (rec_dir / "INTERACTIONS_reply.txt").write_text(inter["replies"] + "\n",
                                                       encoding="utf-8")

    (rec_dir / "medication_list.json").write_text(
        json.dumps(drugs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    result["drugs"] = drugs
    result["paths"] = write_outputs(out_dir, header, drugs, infos, inter, model, log)
    save_log()
    return result
