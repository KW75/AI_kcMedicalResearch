"""Possible causes - analysis menu option 8 (Session 53, PR #179).

Pick the outcome you want to explain (yes/no, category or measurement). The app leaves out
columns that can give the answer away (ID, date/time, codes) or carry nothing (one value),
offers to use only days that have both answers, keeps whole repeated codes (e.g. cells)
out of training for an honest score, and lists the top 3 columns that go with the outcome,
higher or lower, with a plain score. Random forest + permutation importance on held-out rows.
Only column names and summaries are printed, never single cell values.
"""
from __future__ import annotations

import builtins
import functools
import inspect
import re
import warnings

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.inspection import permutation_importance
from sklearn.metrics import balanced_accuracy_score, r2_score, roc_auc_score
from sklearn.model_selection import GroupKFold, KFold, StratifiedKFold

N_TREES = 200
FOLDS = 5
SHOW_IN_MENU = True
MENU_KEY = "7 = Plausible ranges"
MENU_ITEM = "8 = Possible causes"
NAME = "Possible causes"
CAUTION = ("These go together with the outcome. Check them with someone who knows the "
           "system before calling them causes.")
ID_RE = re.compile(r"(?i)^(id|index|row|.*[_ ]id|.*[_ ]no)$")


def _resolve(df, ans):
    s = str(ans).strip()
    if s.startswith("#"):
        s = s[1:].strip()
    cols = list(df.columns)
    if s.isdigit():
        i = int(s)
        return cols[i - 1] if 1 <= i <= len(cols) else None
    low = {str(c).strip().lower(): c for c in cols}
    return low.get(s.lower())


def _is_time(s):
    if pd.api.types.is_datetime64_any_dtype(s):
        return True
    if s.dtype != object:
        return False
    v = s.dropna().astype(str).str.strip().head(300)
    if v.empty or v.str.contains(r"[:/-]").mean() < 0.9:
        return False
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        t = pd.to_datetime(v, errors="coerce")
    return t.notna().mean() >= 0.9


def _as_time(s):
    if pd.api.types.is_datetime64_any_dtype(s):
        return s
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return pd.to_datetime(s.astype(str).str.strip(), errors="coerce")


def suggest(df, outcome):
    """[(column, reason)]: columns that can give the answer away or carry nothing."""
    out, n = [], len(df)
    for c in df.columns:
        if c == outcome:
            continue
        s = df[c]
        k = s.nunique(dropna=True)
        if k <= 1:
            out.append((c, "one value"))
        elif _is_time(s):
            out.append((c, "date/time"))
        elif ID_RE.match(str(c).strip()) or (pd.api.types.is_integer_dtype(s) and k == n
                                             and s.is_monotonic_increasing):
            out.append((c, "ID"))
        elif not pd.api.types.is_numeric_dtype(s) and k > 20:
            out.append((c, "code"))
    return out


def _kind(y):
    if not pd.api.types.is_numeric_dtype(y):
        return "category"
    v = y.dropna()
    if v.nunique() <= 10 and (v.astype(float) % 1 == 0).all():
        return "category"
    return "measurement"


def _positive(y):
    vals = list(pd.Series(y).dropna().unique())
    try:
        if {float(v) for v in vals} == {0.0, 1.0}:
            return next(v for v in vals if float(v) == 1.0)
    except (TypeError, ValueError):
        pass
    return pd.Series(y).value_counts().index[-1]


def _day_filter(df, outcome, time_cols):
    for c in time_cols:
        t = _as_time(df[c])
        if t.notna().mean() < 0.9:
            continue
        day = t.dt.normalize()
        both = df.groupby(day)[outcome].nunique(dropna=True)
        one = both[both < 2].index
        if len(one) and (both >= 2).any():
            only = df.loc[day.isin(one), outcome].dropna().unique()
            msg = (f"{len(one)} day(s) ({min(one):%d %b %Y} to {max(one):%d %b %Y}) have only "
                   f"{outcome} = {', '.join(str(v) for v in only[:3])}. Use only days that have "
                   "both answers? (Enter = yes, n = no): ")
            return day.isin(both[both >= 2].index), msg
    return None, None


def _model(cat):
    cls = RandomForestClassifier if cat else RandomForestRegressor
    return cls(n_estimators=N_TREES, random_state=0, n_jobs=-1)


def _splits(X, y, cat, groups):
    if groups is not None:
        return list(GroupKFold(FOLDS).split(X, y, groups))
    if cat:
        return list(StratifiedKFold(FOLDS, shuffle=True, random_state=0).split(X, y))
    return list(KFold(FOLDS, shuffle=True, random_state=0).split(X))


def _fold_score(cat, k, m, Xte, yte, pos):
    if not cat:
        return r2_score(yte, m.predict(Xte))
    if k == 2:
        if yte.nunique() < 2 or pos not in list(m.classes_):
            return None
        p = m.predict_proba(Xte)[:, list(m.classes_).index(pos)]
        return roc_auc_score((yte == pos).astype(int), p)
    return balanced_accuracy_score(yte, m.predict(Xte))


def _cv(X, y, cat, k, pos, splits, importance):
    scores, imps = [], []
    for tr, te in splits:
        m = _model(cat).fit(X.iloc[tr], y.iloc[tr])
        try:
            s = _fold_score(cat, k, m, X.iloc[te], y.iloc[te], pos)
        except ValueError:
            s = None
        if s is not None:
            scores.append(s)
        if importance:
            r = permutation_importance(m, X.iloc[te], y.iloc[te], n_repeats=3, random_state=0)
            imps.append(r.importances_mean)
    return (float(np.mean(scores)) if scores else None), (np.mean(imps, axis=0) if imps else None)


def _verdict(cat, k, s):
    if s is None:
        return "not available"
    if not cat:
        v, cuts = s, (0.5, 0.25, 0.1)
    elif k == 2:
        v, cuts = s, (0.8, 0.7, 0.6)
    else:
        chance = 1.0 / k
        v, cuts = 0.5 + 0.5 * (s - chance) / (1 - chance), (0.8, 0.7, 0.6)
    if v >= cuts[0]:
        return "good"
    if v >= cuts[1]:
        return "fair"
    if v >= cuts[2]:
        return "weak"
    return "no better than guessing"


def _label(cat, k):
    if not cat:
        return "R squared, 0 = guessing"
    return "ROC AUC, 0.5 = guessing" if k == 2 else f"balanced accuracy, {1 / k:.2f} = guessing"


def _direction(x, y, cat, pos, outcome):
    if cat:
        a, b = x[y == pos].median(), x[y != pos].median()
        if a == b:
            a, b = x[y == pos].mean(), x[y != pos].mean()
        if a == b:
            return "no clear direction"
        return f"{'higher' if a > b else 'lower'} when {outcome} = {pos}"
    r = x.corr(y, method="spearman")
    if pd.isna(r) or abs(r) < 0.05:
        return "no clear direction"
    return f"{'higher' if r > 0 else 'lower'} when {outcome} is higher"


def _example(df):
    for i, c in enumerate(df.columns, 1):
        if 2 <= df[c].nunique(dropna=True) <= 10:
            return f"e.g. #{i} {c}; "
    return ""


def run(df, input_fn=input, say=print):
    """Ask, print and return the result lines (None when cancelled or not run)."""
    lines = []

    def out(s=""):
        say(s)
        lines.append(s)

    def ask(p):
        try:
            return str(input_fn(p)).strip()
        except EOFError:
            return "0"

    say("Possible causes: pick the outcome you want to explain; the app lists the columns "
        "that go with it most.")
    while True:
        a = ask(f"Outcome - the result you want to explain ({_example(df)}#/name; 0 = cancel): ")
        if a == "0":
            say("Cancelled (0) - back to the menu.")
            return None
        outcome = _resolve(df, a) if a else None
        if outcome is not None:
            break
        say("Not a valid column number or name.")

    d = df[df[outcome].notna()].copy()
    sug = suggest(d, outcome)
    left = [c for c, _ in sug]
    if sug:
        txt = ", ".join(f"{c} ({r})" for c, r in sug)
        a = ask(f"Columns left out (they can give the answer away or carry nothing): {txt}. "
                "Enter = OK, n = keep them, or type more (#/names, commas): ")
    else:
        a = ask("Leave out any columns? (#/names, commas; Enter = none): ")
    if a.lower() == "n":
        left = [c for c, r in sug if r == "one value"]
    elif a:
        for part in a.split(","):
            c = _resolve(d, part)
            if c is not None and c != outcome and c not in left:
                left.append(c)

    cat = _kind(d[outcome]) == "category"
    note_rows = ""
    if cat and d[outcome].nunique() == 2:
        mask, msg = _day_filter(d, outcome, [c for c, r in sug if r == "date/time"])
        if mask is not None and ask(msg).lower() in ("", "y", "yes"):
            d = d[mask]
            note_rows = " (only days that have both answers)"

    groups_col = None
    codes = [c for c, r in sug if r == "code" and FOLDS <= d[c].nunique() < 0.9 * len(d)]
    if codes:
        c = codes[0]
        a = ask(f"The same {c} appears in many rows. Keep whole {c} values out of training "
                "for an honest score? (Enter = yes, n = no): ")
        if a.lower() in ("", "y", "yes"):
            groups_col = c

    use = [c for c in d.columns if c != outcome and c not in left]
    num = [c for c in use if pd.api.types.is_numeric_dtype(d[c])]
    text = [c for c in use if c not in num]
    if not num:
        say("Possible causes not run: no measurement columns left to use.")
        return None
    keep = d[[outcome] + num].notna().all(axis=1)
    if groups_col:
        keep &= d[groups_col].notna()
    X = d.loc[keep, num].astype(float)
    y = d.loc[keep, outcome]
    k = y.nunique()
    if len(X) < 30 or (cat and (k < 2 or y.value_counts().min() < FOLDS)):
        say("Possible causes not run: too few rows (or too few of one answer) after leaving out missing values.")
        return None
    groups = d.loc[keep, groups_col].astype(str) if groups_col else None
    if groups is not None and groups.nunique() < FOLDS:
        groups, groups_col = None, None
    pos = _positive(y) if cat else None

    say(f"Running {N_TREES} trees x {FOLDS} folds; this can take a minute or two.")
    score, imp = _cv(X, y, cat, k, pos, _splits(X, y, cat, groups), True)
    plain = None
    if groups is not None:
        plain, _ = _cv(X, y, cat, k, pos, _splits(X, y, cat, None), False)

    out(f"Possible causes of {outcome}")
    out(f"Rows used: {len(X)} of {len(df)}{note_rows}")
    if left:
        out("Left out: " + ", ".join(map(str, left)))
    if text:
        out("Not used (text columns): " + ", ".join(map(str, text)))
    out("")
    top = [i for i in np.argsort(-imp) if imp[i] > 0][:3] if imp is not None else []
    if not top:
        out(f"No column helped to predict {outcome}.")
    else:
        out(f"Top {len(top)} possible causes of {outcome}:")
        for r, i in enumerate(top, 1):
            out(f"  {r}. {num[i]} - {_direction(X[num[i]], y, cat, pos, outcome)}")
    how = f"whole {groups_col} values kept out of training" if groups_col else "rows split at random"
    sc = "" if score is None else f"{score:.2f}; "
    out(f"How well these predict {outcome}: {_verdict(cat, k, score)} ({_label(cat, k)}: {sc}{how})")
    if plain is not None and score is not None and plain - score >= 0.05:
        out(f"  With rows split at random it would look better ({plain:.2f}): the model partly "
            f"recognises the same {groups_col}. The lower figure is the honest one.")
    out(CAUTION)
    return lines


def _is_menu(prompt):
    return isinstance(prompt, str) and MENU_KEY in prompt


def _menu_text(prompt):
    if SHOW_IN_MENU and _is_menu(prompt) and MENU_ITEM not in prompt:
        return prompt.replace(MENU_KEY, MENU_KEY + ", " + MENU_ITEM, 1)
    return prompt


def menu_proxy(real, df, results, say=print):
    def ask(prompt=""):
        while True:
            ans = real(_menu_text(prompt))
            if not (_is_menu(prompt) and str(ans).strip() in ("8", "#8")):
                return ans
            try:
                lines = run(df, real, say)
            except Exception as exc:  # keep the menu alive
                say(f"Possible causes not run: {type(exc).__name__}: {exc}")
                lines = None
            if lines:
                results.append((NAME, lines))
            say("")
    return ask


def wrap(orig):
    if getattr(orig, "_causes", False):
        return orig
    sig = inspect.signature(orig)

    @functools.wraps(orig)
    def analysis_menu(*args, **kwargs):
        try:
            ba = sig.bind_partial(*args, **kwargs)
        except TypeError:
            return orig(*args, **kwargs)
        df = next((v for v in ba.arguments.values() if isinstance(v, pd.DataFrame)), None)
        if df is None or "input_fn" not in sig.parameters:
            return orig(*args, **kwargs)
        if "input_fn" in ba.arguments:
            real = ba.arguments["input_fn"]
        elif sig.parameters["input_fn"].default is builtins.input:
            real = lambda p="": builtins.input(p)  # noqa: E731
        else:
            return orig(*args, **kwargs)
        extra = []
        ba.arguments["input_fn"] = menu_proxy(real, df, extra)
        res = orig(*ba.args, **ba.kwargs)
        if extra and isinstance(res, list):
            res = res + extra
        return res

    analysis_menu._causes = True
    return analysis_menu
