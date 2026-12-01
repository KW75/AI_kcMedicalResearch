"""Easier column prompts for Comparison and Effect size (Session 53, PR #170, PR #175).

The outcome prompt shows an example measurement; the group prompt offers a
group column as the Enter default (the only one, or the newest cluster_k<k>
column made by Clustering).  A category column typed as the outcome: the user
is asked whether it is meant as the group.  A measurement typed as the group is
refused and asked again; Enter with no default asks again (0 = cancel).
PR #175: the column lists are made again at every prompt, so columns added in
the session are offered; cluster and text columns are suggested before small
whole-number counts.  Random forest, Correlation and Trial tables prompts are
not changed.  Active in the app; under pytest only when FORCE is True.
"""
from __future__ import annotations

import re
import sys

import pandas as pd

FORCE = False
SESSION_COLUMNS = True
MAX_LEVELS = 10
MENU_KEY = "Analysis (1 = Comparison"
OUT_KEY = "Outcome column"
GRP_KEY = "Group column"
PAIR_CHOICES = ("1", "2")
ID_RE = re.compile(r"(?i)(^id$|^id_|_id$|case_?id|id_?number)")
NO_WORDS = ("n", "no")
CLUSTER_PREFIX = "cluster_k"
CANCEL = "0"


def kind(s):
    s = s.dropna()
    if s.empty:
        return "empty"
    if pd.api.types.is_datetime64_any_dtype(s):
        return "date"
    if pd.api.types.is_bool_dtype(s):
        return "categorical"
    if not pd.api.types.is_numeric_dtype(s):
        num = pd.to_numeric(s, errors="coerce")
        if not num.notna().all():
            return "categorical"
        s = num
    whole = bool(((s % 1) == 0).all())
    return "categorical" if whole and s.nunique() <= MAX_LEVELS else "continuous"


def _clean(answer):
    """'#2' (as shown in the suggestions) -> '2' (PR #176)."""
    a = str(answer).strip()
    m = re.fullmatch(r"#\s*(\d+)", a)
    return m.group(1) if m else a


def resolve(answer, cols):
    a = _clean(answer)
    if not a:
        return None
    if a.isdigit():
        i = int(a)
        return i - 1 if 1 <= i <= len(cols) else None
    low = a.lower()
    exact = [i for i, c in enumerate(cols) if str(c).strip().lower() == low]
    if len(exact) == 1:
        return exact[0]
    part = [i for i, c in enumerate(cols) if low in str(c).lower()]
    return part[0] if len(part) == 1 else None


def _with_hint(prompt, hint):
    if not hint:
        return prompt
    p = str(prompt).rstrip()
    if p.endswith(":"):
        p = p[:-1].rstrip()
    return f"{p} {hint}: "


def active():
    return FORCE or "pytest" not in sys.modules


def _lists(df, limit=None):
    cols = list(df.columns)
    if limit is not None:
        cols = cols[:limit]
    kinds = {i: kind(df[c]) for i, c in enumerate(cols)}
    groups = [i for i, k in kinds.items()
              if k == "categorical" and 2 <= df[cols[i]].nunique(dropna=True) <= MAX_LEVELS]

    def rank(i):
        if str(cols[i]).startswith(CLUSTER_PREFIX):
            return (0, -i)
        if not pd.api.types.is_numeric_dtype(df[cols[i]]):
            return (1, i)
        return (2, i)

    groups.sort(key=rank)
    measures = [i for i, k in kinds.items() if k == "continuous" and not ID_RE.search(str(cols[i]))]
    return cols, kinds, groups, measures


def wrap(input_fn, df, echo=print):
    if not active() or not isinstance(df, pd.DataFrame) or df.shape[1] < 2:
        return input_fn
    limit = None if SESSION_COLUMNS else df.shape[1]
    st = {"choice": None, "outcome": None, "group": None}

    def outcome(prompt):
        cols, kinds, groups, measures = _lists(df, limit)

        def label(i):
            return f"#{i + 1} {cols[i]}"

        p = _with_hint(prompt, f"(a measurement, e.g. {label(measures[0])})" if measures else "")
        ans = input_fn(p)
        i = resolve(ans, cols)
        if i is not None and i in groups and measures:
            yn = input_fn(f"{label(i)} is a category column (it splits rows into groups). "
                          f"Use it as the group and type a measurement as the outcome? "
                          f"(Enter = yes, n = keep it as the outcome): ")
            if str(yn).strip().lower() not in NO_WORDS:
                st["group"] = i
                ans = input_fn(p)
                i = resolve(ans, cols)
        st["outcome"] = i
        return ans

    def group(prompt):
        cols, kinds, groups, measures = _lists(df, limit)

        def label(i):
            return f"#{i + 1} {cols[i]}"

        cands = [g for g in groups if g != st["outcome"]]
        if st["group"] is not None and st["group"] != st["outcome"]:
            default = st["group"]
        elif len(cands) == 1:
            default = cands[0]
        else:
            clus = [g for g in cands if str(cols[g]).startswith(CLUSTER_PREFIX)]
            default = clus[0] if clus else None
        if default is not None:
            hint = f"[Enter = {label(default)}]"
        elif cands:
            hint = "(e.g. " + ", ".join(label(g) for g in cands[:3]) + (", ..." if len(cands) > 3 else "") + ")"
        else:
            hint = ""
        p = _with_hint(prompt, hint)
        examples = ", ".join(label(g) for g in cands[:5])
        ans = ""
        for _ in range(3):
            ans = input_fn(p)
            a = str(ans).strip()
            if not a:
                if default is not None:
                    return str(default + 1)
                echo("Type a group column (# or name)" + (f", e.g. {examples}" if examples else "") + "; 0 = cancel.")
                continue
            if a == CANCEL:
                return ans
            i = resolve(ans, cols)
            if i is not None and kinds[i] == "continuous":
                more = f" Group columns: {examples}." if cands else ""
                echo(f"{label(i)} is a measurement, not a group.{more}")
                continue
            return ans
        return ans

    def ask(prompt=""):
        text = str(prompt)
        if MENU_KEY in text:
            ans = input_fn(prompt)
            st.update(choice=str(ans).strip(), outcome=None, group=None)
            return ans
        if st["choice"] in PAIR_CHOICES:
            if OUT_KEY in text:
                return _clean(outcome(prompt))
            if GRP_KEY in text:
                return _clean(group(prompt))
        ans = input_fn(prompt)
        return _clean(ans) if "column" in text.lower() else ans

    return ask
