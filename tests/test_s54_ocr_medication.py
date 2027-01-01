from pipelines.ocr import cli, medication

KNOWN = {
    "metformin": {"as_written": "Metformin 500 mg", "generic": "metformin",
                  "brand": "Glucophage", "strength": "500 mg", "directions": "bd"},
    "lipitor": {"as_written": "Lipitor 20 mg", "generic": "atorvastatin",
                "brand": "Lipitor", "strength": "20 mg", "directions": "nocte"},
    "atorvastatin 20mg": {"as_written": "atorvastatin 20mg", "generic": "atorvastatin",
                          "brand": "", "strength": "20 mg", "directions": ""},
}


def fake_call(bullets=3):
    def call(prompt, images=None):
        if prompt.startswith("TASK: medication list"):
            doc = prompt.split("\n\n", 1)[1].lower()
            return '{"drugs": %s}' % __import__("json").dumps(
                [v for k, v in KNOWN.items() if k in doc])
        if prompt.startswith("TASK: drug information"):
            return __import__("json").dumps(
                {k: [f"point {i}" for i in range(bullets)] for k, _ in medication.SECTIONS})
        return ('{"interactions": [{"drug_a": "metformin", "drug_b": "atorvastatin",'
                ' "severity": "minor", "effect": ["e"], "advice": ["a"]}]}')
    return call


def _run(tmp_path, texts, answers=("",), bullets=3):
    inp = tmp_path / "input" / "ocr"
    inp.mkdir(parents=True)
    for n, t in texts.items():
        (inp / n).write_text(t, encoding="utf-8")
    it = iter(answers)
    return medication.run_medication(
        inp, tmp_path / "output" / "ocr", "meds", "fake", call=fake_call(bullets),
        log=lambda *_: None, records_root=tmp_path / "reports" / "ocr",
        input_fn=lambda _p: next(it))


def test_two_files_make_one_list(tmp_path):
    r = _run(tmp_path, {"a.txt": "Metformin 500 mg bd\nLipitor 20 mg",
                        "b.txt": "atorvastatin 20mg nocte"})
    assert [d["generic"] for d in r["drugs"]] == ["metformin", "atorvastatin"]
    assert r["drugs"][1]["sources"] == ["a.txt", "b.txt"]


def test_bullets_capped_at_five(tmp_path):
    info, _, flags = medication.drug_info(KNOWN["metformin"], fake_call(bullets=7))
    assert all(len(v) == 5 for v in info.values()) and flags


def test_one_drug_no_interaction_call(tmp_path):
    r = _run(tmp_path, {"a.txt": "Metformin 500 mg bd"})
    rep = tmp_path / "reports" / "ocr" / r["header"]
    assert not (rep / "INTERACTIONS_reply.txt").exists()
    assert "no interaction check" in r["paths"]["md"].read_text(encoding="utf-8")


def test_outputs_and_process_record(tmp_path):
    r = _run(tmp_path, {"a.txt": "Metformin 500 mg bd\nLipitor 20 mg"})
    assert all(p and p.exists() for p in r["paths"].values())
    rep = tmp_path / "reports" / "ocr" / r["header"]
    for f in ("a_OCR.txt", "medication_list.json", "run_log.txt",
              "INTERACTIONS_reply.txt"):
        assert (rep / f).exists()


def test_numbers_leave_drugs_out(tmp_path):
    r = _run(tmp_path, {"a.txt": "Metformin 500 mg bd\nLipitor 20 mg"}, answers=("2",))
    assert [d["generic"] for d in r["drugs"]] == ["metformin"]


def test_menu_offers_medication():
    assert any(l.startswith("4. Medication") for l in cli.KIND_MENU)
    assert cli._ask_kind(lambda _p: "4", lambda *_: None) == "medication"

def test_menu_4_reaches_run_medication(tmp_path, monkeypatch):
    """Session 54 regression: menu 8 -> 4 crashed with NameError
    (cli.py called medication.run_medication without importing it)."""
    monkeypatch.delenv("OLLAMA_MODEL", raising=False)
    seen = {}

    def fake_run(in_dir, out_dir, name, label, **kw):
        seen["args"] = (name, label)
        return {"paths": {}}

    monkeypatch.setattr(medication, "run_medication", fake_run)
    inp = tmp_path / "input" / "ocr"
    inp.mkdir(parents=True)
    (inp / "a.txt").write_text("Metformin 500 mg bd", encoding="utf-8")
    answers = iter(["4", "Meds", ""])
    cli.run(tmp_path, input_fn=lambda p="": next(answers),
            list_fn=lambda host=None: [{"name": "gemma4:e4b", "size_gb": 6.6,
                                        "params_b": 7.5}],
            caps_fn=lambda host, name: {"completion", "vision"},
            log=lambda *a: None, kind="ask")
    assert seen["args"][0] == "Meds"


def test_leave_out_accepts_commas_and_says_range():
    drugs = [{"generic": g, "as_written": g, "brand": "", "strength": "",
              "directions": "", "sources": ["a.txt"], "flags": []}
             for g in ("a", "b", "c")]
    prompts, logs = [], []
    answers = iter(["1,9", "1, 3"])

    def ask(p):
        prompts.append(p)
        return next(answers)
    kept = medication.confirm_list(drugs, ask, logs.append)
    assert [d["generic"] for d in kept] == ["b"]
    assert "2,5" in prompts[0]
    assert any("1-3" in line for line in logs)


def test_unreadable_interaction_reply_says_not_done(tmp_path):
    base = fake_call()

    def call(prompt, images=None):
        if prompt.startswith("TASK: drug interactions"):
            return "not json"
        return base(prompt, images)
    inp = tmp_path / "input" / "ocr"
    inp.mkdir(parents=True)
    (inp / "a.txt").write_text("Metformin 500 mg bd\nLipitor 20 mg", encoding="utf-8")
    r = medication.run_medication(
        inp, tmp_path / "output" / "ocr", "meds", "fake", call=call,
        log=lambda *_: None, records_root=tmp_path / "reports" / "ocr",
        input_fn=lambda _p: "")
    md = r["paths"]["md"].read_text(encoding="utf-8")
    assert "NOT done" in md
    assert "listed no interactions" not in md


BROKEN = ('{"interactions": [{"drug_a": "clarithromycin", "drug_b": "warfarin", '
          '"severity": "major", "effect": ["e1"], "advice": ["a1", "a2"}, '
          '{"drug_a": "clopidogrel", "drug_b": "pantoprazole", "severity": "moderate", '
          '"effect": ["e2"] , "advice": ["a3"}]}]')


def test_broken_brackets_repaired():
    data, repaired = medication.parse_json(BROKEN)
    assert repaired and len(data["interactions"]) == 2
    assert data["interactions"][0]["advice"] == ["a1", "a2"]


def test_repair_keeps_brackets_inside_strings():
    data, _ = medication.parse_json('{"a": ["x ] y", "z"}')
    assert data == {"a": ["x ] y", "z"]}


def test_truncated_reply_stays_unreadable():
    assert medication.parse_json('{"interactions": [{"drug_a": "war')[0] is None


def test_check_interactions_flags_repair():
    drugs = [{"generic": g, "as_written": g}
             for g in ("clarithromycin", "warfarin", "clopidogrel", "pantoprazole")]
    rows, _, flags = medication.check_interactions(
        drugs, lambda p, images=None: BROKEN)
    assert len(rows) == 2 and any("repaired" in f for f in flags)


import json

SIX = ["warfarin", "clopidogrel", "aspirin", "omeprazole", "simvastatin", "amlodipine"]


def _six():
    return [{"generic": g, "as_written": g, "brand": "", "strength": "",
             "directions": "", "sources": ["a.txt"], "flags": []} for g in SIX]


def _pair_call(prompt, images=None):
    drugs = prompt.split("Drugs:")[1]
    if "warfarin" in drugs and "clopidogrel" in drugs:
        sev = "major" if "aspirin" in drugs else "minor"
        return json.dumps({"interactions": [{"drug_a": "warfarin", "drug_b": "clopidogrel",
                                             "severity": sev, "effect": ["bleeding"],
                                             "advice": ["monitor"]}]})
    return '{"interactions": []}'


def test_groups_cover_every_pair():
    for n in range(2, 13):
        drugs = [{"generic": f"x{i}"} for i in range(n)]
        groups = medication.interaction_groups(drugs)
        assert all(len(g) <= medication.GROUP_SIZE for g in groups)
        seen = {frozenset((a["generic"], b["generic"]))
                for g in groups for a in g for b in g if a is not b}
        assert len(seen) == n * (n - 1) // 2
    assert len(medication.interaction_groups([{"generic": str(i)} for i in range(10)])) == 10


def test_every_pair_checked_in_groups_and_merged():
    inter = medication.check_all_interactions(_six(), _pair_call, log=lambda *_: None)
    assert [(r["drug_a"], r["drug_b"], r["severity"]) for r in inter["rows"]] == [
        ("warfarin", "clopidogrel", "major")]
    assert any("disagreed" in f for f in inter["rows"][0]["flags"])
    assert len(inter["unchecked"]) == 14


def test_unreadable_group_pairs_reported_unchecked():
    def call(p, images=None):
        return "not json" if "amlodipine" in p.split("Drugs:")[1] else _pair_call(p)
    inter = medication.check_all_interactions(_six(), call, log=lambda *_: None)
    assert inter["rows"][0]["severity"] == "major"
    assert "simvastatin + amlodipine" in inter["unchecked"]


def test_report_names_unchecked_pairs():
    lines = medication._interaction_lines({"rows": [], "unchecked": ["a + b"]})
    assert any("NOT checked" in l and "a + b" in l for l in lines)


def test_prompt_lists_every_pair():
    seen = []
    medication.check_interactions(
        _six()[:3], lambda p, images=None: seen.append(p) or '{"interactions": []}')
    assert "warfarin + clopidogrel" in seen[0] and "clopidogrel + aspirin" in seen[0]
