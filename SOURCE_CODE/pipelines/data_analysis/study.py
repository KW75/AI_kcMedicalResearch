"""Study settings for the data_analysis pipeline (Session 53 cont. 39, PR #166).

One settings file per data file, next to it in input/data_analysis/:
    <data file name without extension>.study.json
It holds the group (randomised arm) column and its labels, the visit prefixes
(baseline + follow-ups), the outcomes and the baseline variables used by Trial
tables (menu 5). When the file is missing, the settings come from a matching
example in examples/ or are detected from the column names, and are saved, so
the next run asks nothing. Open the file to correct it (for example confirm the
arm labels and set "arms_confirmed": true). A file that cannot be read is never
overwritten.

Column prompts also accept a column name or part of a name instead of the #, and
Enter at a group prompt picks the saved group column.
No AI model is used; nothing here prints a cell value.
"""
from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path

import pandas as pd

SUFFIX = ".study.json"
EXAMPLES = Path(__file__).resolve().parent / "examples"
ABOUT = ("Study settings for data_analysis Trial tables (menu 5). Edit and save; the next run uses them. "
         "Differences are first arm minus second arm. Set arms_confirmed to true once the arm labels are checked.")
GROUP_NAME = re.compile(r"(?i)(random|alloc|group|treat|(?:^|_)arms?(?:_|$))")
PRIORITY_NAME = re.compile(r"(?i)random|alloc")
ID_NAME = re.compile(r"(?i)(^id$|_id$|^id_|case|subject|patient|record|serial)")
VISIT = re.compile(r"^(?:(baseline)|([A-Za-z]+)(\d+))_(.+)$", re.I)
COLUMN_PROMPT = re.compile(r"(?i)column|#")
GROUP_PROMPT = re.compile(r"(?i)group|\barm")
MIN_DISTINCT_OUTCOME = 6
_STATE: dict = {}


def code(v):
    """Code as text: 1.0 -> '1', ' A ' -> 'A', blank/missing -> None."""
    if v is None:
        return None
    try:
        if pd.isna(v):
            return None
    except (TypeError, ValueError):
        pass
    try:
        f = float(v)
    except (TypeError, ValueError):
        t = str(v).strip()
        return t or None
    if f != f:
        return None
    return str(int(f)) if f.is_integer() else repr(f)


def sort_key(k):
    try:
        return (0, float(k), "")
    except (TypeError, ValueError):
        return (1, 0.0, str(k))


def settings_path(folder, source=None):
    if source:
        p = Path(source)
        return p.with_name(p.stem + SUFFIX)
    return Path(folder) / "study.json"


def find_columns(df, text):
    """Exact name, then case-insensitive exact, then names containing the text."""
    cols = [str(c) for c in df.columns]
    t = str(text or "").strip()
    if not t:
        return []
    if t in cols:
        return [t]
    low = t.lower()
    same = [c for c in cols if c.lower() == low]
    return same or [c for c in cols if low in c.lower()]


def column_number(df, name):
    """The # shown in the column table (1-based)."""
    return [str(c) for c in df.columns].index(str(name)) + 1


def detect_group(df):
    hits = []
    for c in df.columns:
        name = str(c)
        if not GROUP_NAME.search(name):
            continue
        if len({code(v) for v in df[c]} - {None}) == 2:
            hits.append(name)
    hits.sort(key=lambda n: 0 if PRIORITY_NAME.search(n) else 1)
    return hits[0] if hits else None


def detect_visits(columns):
    """(baseline prefix, [follow-up prefixes]) from names like wk0_x, V1_x; (None, []) if none."""
    counts = {}
    for c in map(str, columns):
        if VISIT.match(c):
            prefix = c.split("_", 1)[0]
            counts[prefix] = counts.get(prefix, 0) + 1
    fam = {}
    for prefix, n in counts.items():
        mm = re.fullmatch(r"([A-Za-z]+)(\d+)", prefix)
        if mm and n >= 2:
            fam.setdefault(mm.group(1).lower(), []).append((int(mm.group(2)), prefix, n))
    best = None
    for items in fam.values():
        if len(items) >= 2:
            total = sum(n for _, _, n in items)
            if best is None or total > best[0]:
                best = (total, sorted(items))
    if best is None:
        return None, []
    visits = [p for _, p, _ in best[1]]
    baseline = next((p for p in counts if p.lower() == "baseline" and counts[p] >= 2), None)
    if baseline:
        return baseline, visits
    return visits[0], visits[1:]


def detect_outcomes(df, base, followups):
    cols = {str(c) for c in df.columns}
    out = []
    for c in df.columns:
        name = str(c)
        if not base or not name.startswith(base + "_"):
            continue
        suffix = name[len(base) + 1:]
        if not any(f"{v}_{suffix}" in cols for v in followups):
            continue
        nn = int(df[c].notna().sum())
        num = pd.to_numeric(df[c], errors="coerce")
        if nn == 0 or num.notna().sum() < 0.8 * nn or num.nunique() < MIN_DISTINCT_OUTCOME:
            continue
        out.append({"suffix": suffix, "label": suffix})
    return out


def detect_baseline_vars(df, base, followups, group, outcomes):
    prefixes = {base, *followups}
    items = []
    for c in df.columns:
        name = str(c)
        if name == group or ID_NAME.search(name):
            continue
        if "_" in name and name.split("_", 1)[0] in prefixes:
            continue
        s = df[c]
        nn = int(s.notna().sum())
        if nn == 0:
            continue
        num = pd.to_numeric(s, errors="coerce")
        if num.notna().sum() < 0.8 * nn and s.dropna().astype(str).nunique() > 12:
            continue
        items.append({"column": name, "label": name})
    for o in outcomes:
        items.append({"column": f"{base}_{o['suffix']}", "label": f"{o.get('label') or o['suffix']} ({base})"})
    return items[:40]


def from_example(df):
    cols = [str(c) for c in df.columns]
    for p in sorted(EXAMPLES.glob("*.json")):
        try:
            ex = json.loads(p.read_text(encoding="utf-8-sig"))
        except (OSError, ValueError):
            continue
        base = ex.get("baseline")
        if not base or not any(c.startswith(base + "_") for c in cols):
            continue
        has_out = any(f"{base}_{o.get('suffix')}" in cols for o in ex.get("outcomes") or [])
        if ex.get("group") in cols or has_out:
            if ex.get("group") not in cols:
                ex["group"] = detect_group(df)
                ex["arms"] = {}
                ex.pop("arms_note", None)
            ex["_example"] = p.name
            return ex
    return None


def detect(df, source=None):
    ex = from_example(df)
    if ex:
        cfg = dict(ex)
    else:
        group = detect_group(df)
        base, fups = detect_visits(df.columns)
        outcomes = detect_outcomes(df, base, fups) if base else []
        arms = {}
        if group:
            levels = sorted({code(v) for v in df[group]} - {None}, key=sort_key, reverse=True)
            arms = {k: f"Group {k}" for k in levels}
        cfg = {"about": ABOUT, "group": group, "arms": arms, "arms_confirmed": False,
               "baseline": base, "followups": fups, "outcomes": outcomes,
               "baseline_variables": detect_baseline_vars(df, base, fups, group, outcomes) if base else []}
    cfg = {**extras(df, cfg.get("group")), **cfg}
    cfg["data_file"] = Path(source).name if source else None
    return cfg


def check(df, cfg, say=lambda *_: None):
    """Keep only settings that exist in this data."""
    cfg = dict(cfg)
    cols = [str(c) for c in df.columns]
    g = cfg.get("group")
    if g not in cols:
        if g:
            say(f"[STUDY] group column '{g}' in the settings is not in the data")
        cfg["group"] = None
    base = cfg.get("baseline")
    if base and not any(c.startswith(base + "_") for c in cols):
        say(f"[STUDY] baseline visit '{base}' has no columns in the data")
    cfg["followups"] = [v for v in cfg.get("followups") or [] if any(c.startswith(v + "_") for c in cols)]
    cfg["outcomes"] = [o for o in cfg.get("outcomes") or []
                       if base and f"{base}_{o.get('suffix')}" in cols]
    cfg["baseline_variables"] = [b for b in cfg.get("baseline_variables") or [] if b.get("column") in cols]
    return cfg


def setup(df, folder, source=None, say=print):
    """Load or create the settings for this data file. Never raises."""
    _PR172["quiet"] = False  # PR #172
    _STATE.clear()
    try:
        clean_names(df, say)
        path = settings_path(folder, source)
        if path.exists():
            try:
                cfg = json.loads(path.read_text(encoding="utf-8-sig"))
                say(f"[STUDY] settings: {path.name}")
                cfg = _add_extras(df, cfg, path, say)
            except (OSError, ValueError) as e:
                say(f"[STUDY] {path.name} could not be read ({e}); detected settings used, file not changed")
                cfg = detect(df, source)
        else:
            cfg = detect(df, source)
            how = f"example {cfg.pop('_example')}" if cfg.get("_example") else "column names"
            _pr171_save = how != "column names" or _pr171_worth_saving(cfg)  # PR #171
            _PR172["quiet"] = not _pr171_save  # PR #172
            try:
                if _pr171_save:  # PR #171
                    path.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")
                if _pr171_save:  # PR #171
                    say(f"[STUDY] settings detected from {how}, saved: {path.name} (open it to correct)")
                else:
                    say('[STUDY] no group column or visit columns found in the column names - no settings file saved (Trial tables will ask for the group)')
            except OSError as e:
                if _pr171_save:  # PR #171
                    say(f"[STUDY] settings detected from {how}, not saved ({e})")
                else:
                    say('[STUDY] no group column or visit columns found in the column names - no settings file saved (Trial tables will ask for the group)')
        cfg.pop("_example", None)
        cfg = check(df, cfg, say)
        _STATE.update(cfg=cfg, df=df)
        g = cfg.get("group")
        if g:
            say(f"[STUDY] group #{column_number(df, g)} {g}: " +
                ", ".join(f"{k} = {v}" for k, v in (cfg.get("arms") or {}).items()) +
                ("" if cfg.get("arms_confirmed") else " (labels not confirmed)"))
        else:
            if not _PR172["quiet"]:  # PR #172
                say("[STUDY] no group column found; type it at the Trial tables prompt")
        if not _PR172["quiet"]:  # PR #172
            say(f"[STUDY] visits: baseline {cfg.get('baseline')}, follow-ups {', '.join(cfg.get('followups') or []) or '-'}; "
                f"{len(cfg.get('outcomes') or [])} outcome(s), {len(cfg.get('baseline_variables') or [])} baseline variable(s)")
    except Exception as e:  # never stop the analysis
        say(f"[STUDY] settings not used ({e})")
    return df


def current():
    return _STATE.get("cfg")


def clean_names(df, say=print):
    """Remove hidden characters (zero-width, BOM, control) and odd spaces from column names, in place."""
    try:
        cols = list(df.columns)
        names = [str(c) for c in cols]
        changed = []
        for i, c in enumerate(names):
            t = "".join(" " if unicodedata.category(ch) == "Zs" else ch
                        for ch in c if unicodedata.category(ch) not in ("Cf", "Cc"))
            t = re.sub(r" {2,}", " ", t).strip()
            if t and t != c and t not in names:
                names[i] = t
                cols[i] = t
                changed.append(t)
        if changed:
            df.columns = cols
            say(f"[STUDY] column names cleaned (hidden characters or odd spaces removed) in {len(changed)} column(s): "
                + ", ".join(changed[:12]) + (" ..." if len(changed) > 12 else ""))
    except Exception as e:
        say(f"[STUDY] column names not cleaned ({e})")
    return df


def _hint(prompt, frame):
    """Show the saved group column as the Enter default in group prompts (same table as setup only)."""
    p = str(prompt)
    g = (_STATE.get("cfg") or {}).get("group")
    if (frame is None or _STATE.get("df") is not frame or not g or g not in map(str, frame.columns)
            or not GROUP_PROMPT.search(p) or not COLUMN_PROMPT.search(p) or p.startswith("Analysis (")
            or "Enter =" in p):
        return prompt
    body = p.rstrip()
    return f"{body} [Enter = #{column_number(frame, g)} {g}]{p[len(body):] or ' '}"


WITHDRAW_NAME = re.compile(r"(?i)withdr|drop.?out|discontinu|lost.?to.?follow")
GUESS_NAME = re.compile(r"(?i)guess|blind|particip")


def _levels(s):
    return {code(v) for v in s} - {None}


def extras(df, group=None):
    """Detected withdrawal column, blinding-guess column and an off-by-default per-protocol rule ({} if none)."""
    out = {}
    try:
        cols = [str(c) for c in df.columns]

        def col(n):
            return df.iloc[:, cols.index(n)]

        w = next((c for c in cols if c != group and WITHDRAW_NAME.search(c) and len(_levels(col(c))) == 2), None)
        if w:
            vals = sorted(_levels(col(w)), key=sort_key)
            codes = col(w).map(code)
            wv = "1" if "1" in vals else min(vals, key=lambda k: int((codes == k).sum()))
            out["withdraw"] = {"column": w, "value": wv, "confirmed": False,
                               "note": "Assumed: this value = the patient withdrew. Check, then set confirmed to true."}
            out["per_protocol"] = {"enabled": False, "exclude_column": w, "exclude_value": wv,
                                   "note": "Set enabled to true for a per-protocol sensitivity run without these patients."}
        if group in cols:
            gl = _levels(col(group))
            g = next((c for c in cols if c not in (group, w) and GUESS_NAME.search(c)
                      and 2 <= len(_levels(col(c))) <= 4 and gl <= _levels(col(c))), None)
            if g:
                out["blinding_guess"] = {"column": g, "confirmed": False,
                                         "note": "Assumed: each patient's guess of their arm, coded like the group column."}
    except Exception:
        return {}
    return out


def _add_extras(df, cfg, path, say):
    """Add newly supported settings that the file does not have yet; existing entries are never changed."""
    try:
        new = {k: v for k, v in extras(df, cfg.get("group")).items() if k not in cfg}
        if new:
            cfg = dict(cfg, **new)
            if path.exists() or _pr171_worth_saving(cfg):  # PR #171
                path.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")
            say(f"[STUDY] added to {path.name} (assumed, open it to check): " +
                ", ".join(f"{k} = {v.get('column') or v.get('exclude_column')}" for k, v in new.items()))
    except Exception as e:
        say(f"[STUDY] new settings not added ({e})")
    return cfg


def name_aware(input_fn, df=None):
    """Wrap input so column prompts accept a name/part of a name; Enter at a group prompt = saved group."""
    def ask(prompt=""):
        while True:
            ans = input_fn(_hint(prompt, df if df is not None else _STATE.get("df")))
            frame = df if df is not None else _STATE.get("df")
            if frame is None or not COLUMN_PROMPT.search(str(prompt)) or str(prompt).startswith("Analysis ("):
                return ans
            a = str(ans or "").strip()
            cfg = _STATE.get("cfg") or {}
            if not a and GROUP_PROMPT.search(str(prompt)) and cfg.get("group") in map(str, frame.columns):
                return str(column_number(frame, cfg["group"]))
            if not a or a.isdigit():
                return ans
            hits = find_columns(frame, a)
            if len(hits) == 1:
                print(f"  -> #{column_number(frame, hits[0])} {hits[0]}")
                return str(column_number(frame, hits[0]))
            if not hits:
                print(f"  No column name contains '{a}'.")
            else:
                print("  Matches: " + ", ".join(f"#{column_number(frame, h)} {h}" for h in hits[:15]) +
                      (" ..." if len(hits) > 15 else ""))
    return ask


# ---- PR #171: a settings file is only written when the column names showed a trial
_PR171_KEYS = ("group", "baseline", "follow", "outcome", "visit")


def _pr171_filled(v):
    if v is None:
        return False
    if isinstance(v, bool):
        return v
    if isinstance(v, str):
        return bool(v.strip()) and v.strip() not in ("-", "None")
    if isinstance(v, dict):
        return any(_pr171_filled(x) for x in v.values())
    if isinstance(v, (list, tuple, set)):
        return any(_pr171_filled(x) for x in v)
    return True


def _pr171_worth_saving(settings):
    """False only when every group / visit / outcome field is empty (nothing trial-like found)."""
    if not isinstance(settings, dict):
        return True
    keys = [k for k in settings if any(w in str(k).lower() for w in _PR171_KEYS)]
    if not keys:
        return True
    return any(_pr171_filled(settings[k]) for k in keys)


# ---- PR #172: True while a file without group/visit columns is loaded; then only the "no settings file saved" line is shown
_PR172 = {"quiet": False}
