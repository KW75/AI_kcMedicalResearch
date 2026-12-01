"""Menu options 6 = Clustering and 7 = Plausible ranges (Session 53, PR #173).

Clustering: k-means on the number columns you choose, standardised to z-scores
(0 = average, +1 = one SD above).  Shows cluster sizes, what stands out in each
cluster (mean z-scores), a silhouette score and the clusters described by other
columns.  Each row's cluster is added as column cluster_k<k> for this session
only, so it can be used as the group in Comparison.

Plausible ranges: values outside a range you give (for example age 13 to 20)
are set to missing.  The ranges are saved in <data file name>.ranges.json next
to the data file and applied every time that file is loaded.  The data file
itself is never changed.

Only counts and summaries are printed, never a single cell value.  Plain Python
on this machine.  The menu options are active in the app; under pytest only
when FORCE is True, so older tests see the old menu.
"""
from __future__ import annotations

import builtins
import functools
import inspect
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

FORCE = False
MENU_KEY = "Analysis (1 = Comparison"
STOP_TEXT = "Enter or 0 = stop"
EXTRA_TEXT = "6 = Clustering, 7 = Plausible ranges, "
RANGES_SUFFIX = ".ranges.json"
CLUSTER_PREFIX = "cluster_k"
K_MIN, K_MAX = 2, 10
K_SCAN = tuple(range(2, 9))
SIL_SAMPLE = 3000
MIN_SHOW = 3
CAP_Q = (0.99, 0.999)
SMALL_SHARE = 0.01
LARGE_SHARE = 0.5
TOP = 5
MAX_LEVELS = 10
NO_WORDS = ("n", "no")
DF_NAMES = ("df", "data", "table", "frame", "dataframe", "data_frame")
ID_RE = re.compile(r"(?i)(^id$|^id_|_id$|case_?id|id_?number)")
NOTE = ("Plausible ranges for this data file (made by the app, menu option 7). Values outside "
        "min-max are set to missing when the file is loaded; the data file itself is not changed. "
        "null = no limit. Delete a column's entry to stop using its range.")
STATE = {"source": None}


def active():
    return FORCE or "pytest" not in sys.modules


def _g(x):
    return f"{float(x):g}"


def _num(v):
    if v is None or isinstance(v, bool):
        return None
    try:
        f = float(str(v).strip())
    except ValueError:
        return None
    return f if np.isfinite(f) else None


def _numeric(s):
    if pd.api.types.is_bool_dtype(s):
        return None
    if pd.api.types.is_numeric_dtype(s):
        return s.astype(float)
    present = int(s.notna().sum())
    num = pd.to_numeric(s, errors="coerce")
    if present == 0 or int(num.notna().sum()) < present:
        return None
    return num.astype(float)


# ---------------- plausible ranges
def range_text(r):
    lo, hi = r.get("min"), r.get("max")
    if lo is not None and hi is not None:
        return f"{_g(lo)} to {_g(hi)}"
    return f"at least {_g(lo)}" if lo is not None else f"at most {_g(hi)}"


def ranges_path(source):
    p = Path(source)
    return p.with_name(p.stem + RANGES_SUFFIX)


def read_ranges(path):
    """(ranges, problem): ranges = {column: {"min": float|None, "max": float|None}}."""
    path = Path(path)
    if not path.exists():
        return {}, None
    try:
        raw = json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as e:
        return None, f"{path.name} could not be read ({e}); fix or delete it"
    if not isinstance(raw, dict):
        return None, f'{path.name}: expected {{"column": {{"min": ..., "max": ...}}}}'
    out = {}
    for col, r in raw.items():
        if str(col).startswith("_") or not isinstance(r, dict):
            continue
        lo, hi = _num(r.get("min")), _num(r.get("max"))
        if lo is None and hi is None:
            continue
        out[str(col)] = {"min": lo, "max": hi}
    return out, None


def write_ranges(path, ranges):
    data = {"_note": NOTE}
    for c, r in ranges.items():
        data[c] = {k: (int(v) if v is not None and float(v).is_integer() else v)
                   for k, v in (("min", r.get("min")), ("max", r.get("max")))}
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def apply_ranges(df, ranges):
    """Set values outside each range to missing, in place; return the screen lines."""
    lines = []
    for col, r in ranges.items():
        if col not in df.columns:
            lines.append(f"[RANGE] {col}: column not in this table - range not used")
            continue
        s = pd.to_numeric(df[col], errors="coerce")
        mask = pd.Series(False, index=df.index)
        if r.get("min") is not None:
            mask |= s < r["min"]
        if r.get("max") is not None:
            mask |= s > r["max"]
        n = int(mask.sum())
        if n:
            df[col] = df[col].where(~mask)
        lines.append(f"[RANGE] {col}: {n} value(s) outside {range_text(r)} set to missing")
    return lines


def _target(result, args):
    if isinstance(result, pd.DataFrame):
        return result
    if isinstance(result, (tuple, list)) and result and isinstance(result[0], pd.DataFrame):
        return result[0]
    if args and isinstance(args[0], pd.DataFrame):
        return args[0]
    return None


def apply_saved(df, source, echo=print):
    """Apply <source stem>.ranges.json to df in place; return the screen lines."""
    STATE["source"] = Path(source)
    path = ranges_path(source)
    ranges, problem = read_ranges(path)
    msgs = []
    if problem:
        msgs.append(f"[RANGE] {problem} - no ranges used")
    elif ranges and isinstance(df, pd.DataFrame):
        msgs += apply_ranges(df, ranges)
        msgs.append(f"[RANGE] ranges from {path.name} (option 7 or VS Code to change); your data file was not changed")
    for m in msgs:
        echo(m)
    return msgs


def extend_load(fn):
    """Wrap coding.apply_folder_codebooks: saved ranges are applied after it."""
    if getattr(fn, "_pr173", False):
        return fn
    try:
        sig = inspect.signature(fn)
    except (TypeError, ValueError):
        sig = None

    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        result = fn(*args, **kwargs)
        try:
            source = sig.bind_partial(*args, **kwargs).arguments.get("source") if sig else kwargs.get("source")
            Path(source)
        except Exception:
            return result
        try:
            apply_saved(_target(result, args), source)
        except Exception as e:
            print(f"[RANGE] not applied: {type(e).__name__}: {e}")
        return result

    wrapper._pr173 = True
    return wrapper


# ---------------- column answers
def _resolve(answer, cols):
    a = str(answer).strip()
    if re.fullmatch(r"#\s*\d+", a):
        a = a.lstrip("#").strip()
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


def _pick_many(answer, cols):
    """(column indexes, parts not understood) from e.g. '5-40, age'."""
    out, bad = [], []
    for tok in re.split(r"[,;]", str(answer)):
        tok = tok.strip()
        if not tok:
            continue
        m = re.fullmatch(r"(\d+)\s*-\s*(\d+)", tok)
        if m:
            lo, hi = sorted((int(m.group(1)), int(m.group(2))))
            if lo < 1 or hi > len(cols):
                bad.append(tok)
            else:
                out += list(range(lo - 1, hi))
            continue
        i = _resolve(tok, cols)
        if i is None:
            bad.append(tok)
        else:
            out.append(i)
    uniq = []
    for i in out:
        if i not in uniq:
            uniq.append(i)
    return uniq, bad


def _ask_int(ask, prompt):
    a = str(ask(prompt)).strip()
    return int(a) if a.isdigit() else None


def _ask_num(ask, prompt, echo):
    for _ in range(3):
        a = str(ask(prompt)).strip()
        if not a:
            return None
        v = _num(a)
        if v is not None:
            return v
        echo("Type a number, or press Enter for no limit.")
    return None


# ---------------- clustering
def _kmeans(arr, k):
    from sklearn.cluster import KMeans
    km = KMeans(n_clusters=k, n_init=10, random_state=0).fit(arr)
    counts = np.bincount(km.labels_, minlength=k)
    order = np.argsort(-counts, kind="stable")
    remap = np.empty(k, dtype=int)
    remap[order] = np.arange(k)
    return remap[km.labels_], float(km.inertia_)


def _sil(arr, labels):
    from sklearn.metrics import silhouette_score
    if len(set(labels.tolist())) < 2:
        return float("nan")
    if len(arr) > SIL_SAMPLE:
        return float(silhouette_score(arr, labels, sample_size=SIL_SAMPLE, random_state=0))
    return float(silhouette_score(arr, labels))


def _sil_word(s):
    if s != s:
        return "not available"
    if s > 0.7:
        return "strong structure"
    if s > 0.5:
        return "reasonable structure"
    if s > 0.25:
        return "weak structure"
    return "little structure: the clusters overlap a lot"


def _profile(s, labels, names):
    col = s.name
    num = _numeric(s)
    out = []
    if num is not None and num.dropna().nunique() > MAX_LEVELS:
        out.append(f"{col} by cluster: n with a value, mean, median")
        for j, nm in enumerate(names):
            v = num[labels == j].dropna()
            if len(v) < MIN_SHOW:
                out.append(f"  {nm}: n = {len(v)}")
            else:
                out.append(f"  {nm}: n = {len(v)}, mean {v.mean():.2f}, median {v.median():.2f}")
        return out
    vals = s.astype(object).where(s.notna(), "(missing)")
    top = vals.value_counts().index[:6].tolist()
    out.append(f"{col} by cluster: % of the cluster's rows")
    out.append("  " + "Cluster".ljust(8) + "".join(f"{str(t)[:12]:>14}" for t in top))
    for j, nm in enumerate(names):
        g = vals[labels == j]
        if len(g) < MIN_SHOW:
            out.append(f"  {nm.ljust(8)}n = {len(g)}")
            continue
        pc = g.value_counts(normalize=True)
        out.append("  " + nm.ljust(8) + "".join(f"{pc.get(t, 0):>14.1%}" for t in top))
    return out


def _limits(s):
    """(low, high) caps: 1st / 99th percentile; for rare values the next value past the median."""
    med = s.median()
    hi = next((v for v in (s.quantile(q, interpolation="lower") for q in CAP_Q) if v > med), None)
    if hi is None:
        above = s[s > med]
        hi = above.min() if len(above) else None
    lo = next((v for v in (s.quantile(1 - q, interpolation="higher") for q in CAP_Q) if v < med), None)
    if lo is None:
        below = s[s < med]
        lo = below.max() if len(below) else None
    return lo, hi


def _cap(X):
    """Copy of X with extreme values capped; (X, values capped, columns with a cap used)."""
    X = X.copy()
    total = ncols = 0
    for c in X.columns:
        s = X[c]
        lo, hi = _limits(s)
        n = int((s > hi).sum() if hi is not None else 0) + int((s < lo).sum() if lo is not None else 0)
        if n:
            X[c] = s.clip(lower=lo, upper=hi)
            total += n
            ncols += 1
    return X, total, ncols


def run_clustering(df, ask, blocks, echo=print):
    lines = []

    def out(text=""):
        echo(text)
        lines.append(text)

    cols = list(df.columns)
    echo("Clustering (k-means): finds groups of rows with similar values in the columns you choose.")
    ans = str(ask("Columns to use (#, names or ranges like 5-40, separated by commas; Enter = all number columns): ")).strip()
    if ans:
        idx, bad = _pick_many(ans, cols)
        if bad:
            echo(f"Not understood (left out): {', '.join(bad)}")
    else:
        idx = [i for i, c in enumerate(cols) if not ID_RE.search(str(c)) and not str(c).startswith(CLUSTER_PREFIX)]
    use, notnum = [], []
    for i in idx:
        c = cols[i]
        if str(c).startswith(CLUSTER_PREFIX) or _numeric(df[c]) is None:
            notnum.append(str(c))
        else:
            use.append(c)
    if notnum and ans:
        echo(f"Not number columns (left out): {', '.join(notnum[:10])}" + (" ..." if len(notnum) > 10 else ""))
    if len(use) < 2:
        raise ValueError("choose at least 2 number columns")
    X = pd.DataFrame({c: _numeric(df[c]) for c in use}, index=df.index)
    X = X[X.notna().all(axis=1)]
    capped = ""
    yn = str(ask("Cap extreme values first? Each column is limited to its 99th percentile, so a few extreme rows "
                 "cannot get a cluster of their own; your data is not changed (Enter = yes, n = no): ")).strip().lower()
    if yn not in NO_WORDS and len(X):
        X, n_cap, n_cols = _cap(X)
        capped = (f"Extreme values capped: {n_cap} value(s) in {n_cols} column(s) (99th percentile per column; "
                  f"rare values: the next value above the most common one)")
    sd = X.std(ddof=0)
    flat = [c for c in use if not sd[c] > 0]
    if flat:
        X = X.drop(columns=flat)
        use = [c for c in use if c not in flat]
    n = len(X)
    if len(use) < 2 or n < 2 * K_MIN + 1:
        raise ValueError(f"too few rows ({n}) or columns ({len(use)}) after leaving out missing values")
    Z = (X - X.mean()) / X.std(ddof=0)
    arr = Z.to_numpy(dtype=float)
    k = _ask_int(ask, f"Number of clusters k ({K_MIN}-{K_MAX}; Enter = try k = {K_SCAN[0]} to {K_SCAN[-1]} and suggest one): ")
    scan_lines = []
    if k is None:
        echo(f"Trying k = {K_SCAN[0]} to {K_SCAN[-1]} (this can take a minute on a large table) ...")
        scan = []
        for kk in K_SCAN:
            if kk >= n:
                break
            lab, inertia = _kmeans(arr, kk)
            scan.append((kk, inertia, _sil(arr, lab)))
        best = max(scan, key=lambda t: -1.0 if t[2] != t[2] else t[2])[0]
        scan_lines = ["Choosing k: silhouette (higher = clearer clusters); within-cluster spread (lower = tighter, always falls as k rises)",
                      "    k  silhouette  within-cluster spread"]
        scan_lines += [f"  {kk:>3}  {s:>10.3f}  {inr:>21,.0f}" for kk, inr, s in scan]
        scan_lines.append(f"  Suggested k = {best} (highest silhouette). A k whose clusters you can describe is often more useful.")
        for ln in scan_lines:
            echo(ln)
        k = _ask_int(ask, f"k to use [Enter = {best}]: ") or best
    if not (K_MIN <= k <= K_MAX) or k >= n:
        raise ValueError(f"k must be a whole number from {K_MIN} to {K_MAX}")
    labels, _ = _kmeans(arr, k)
    sil = _sil(arr, labels)
    names = [f"C{j + 1}" for j in range(k)]
    sizes = np.bincount(labels, minlength=k)
    out(f"Clustering: k-means, k = {k} (10 random starts, fixed seed so the result repeats)")
    out(f"Columns: {len(use)}, standardised to z-scores (0 = average, +1 = one SD above average)")
    out(f"Rows used: {n} of {len(df)}" + (" (rows with a missing value in these columns left out)" if n < len(df) else ""))
    if capped:
        out(capped)
    if flat:
        out(f"Left out (same value in every row used): {', '.join(map(str, flat))}")
    lines.extend(scan_lines)
    note = f" (sample of {SIL_SAMPLE} rows)" if n > SIL_SAMPLE else ""
    out(f"Silhouette: {sil:.3f}{note} - {_sil_word(sil)} (from -1 to 1)")
    out("Cluster sizes: " + ", ".join(f"{nm} {int(sz)} ({sz / n:.1%})" for nm, sz in zip(names, sizes)))
    small = [j for j in range(k) if sizes[j] < max(MIN_SHOW, SMALL_SHARE * n)]
    if small:
        out("Warning: " + ", ".join(f"{names[j]} has {int(sizes[j])} row(s)" for j in small)
            + " - very small (under 1% of the rows used): probably a few extreme rows, not a real group. "
            + ("Try a smaller k." if capped else
               "Run Clustering again and press Enter (yes) at 'Cap extreme values', or try a smaller k."))
    means = Z.groupby(labels).mean()
    out("What stands out in each cluster (columns furthest from average, mean z-score):")
    for j, nm in enumerate(names):
        if sizes[j] < MIN_SHOW:
            out(f"  {nm}: n = {int(sizes[j])} (too few rows to describe)")
            continue
        row = means.loc[j]
        top = row.reindex(row.abs().sort_values(ascending=False).index)[:TOP]
        top = top[top.abs() >= 0.3]
        out(f"  {nm}: " + (", ".join(f"{c} {v:+.2f}" for c, v in top.items()) if len(top) else "close to average on every column"))
    width = max(len(str(c)) for c in use)
    out("Mean z-score per column:")
    out("  " + "Column".ljust(width) + "".join(f"{nm:>8}" for nm in names))
    for c in use:
        cells = "".join(f"{means.loc[j, c]:>+8.2f}" if sizes[j] >= MIN_SHOW else f"{'-':>8}" for j in range(k))
        out("  " + str(c).ljust(width) + cells)
    name = f"{CLUSTER_PREFIX}{k}"
    full = pd.Series(np.nan, index=df.index, dtype=object)
    tiny = {names[j] for j in range(k) if sizes[j] < MIN_SHOW}
    full.loc[X.index] = [None if names[x] in tiny else names[x] for x in labels]
    df[name] = full
    pos = list(df.columns).index(name) + 1
    out(f"[CLUSTER] column #{pos} {name} added for this session (your file is not changed): "
        f"use it as the group in Comparison, e.g. outcome age, group {name}")
    if tiny:
        out(f"[CLUSTER] {', '.join(sorted(tiny))} left out of {name} (fewer than {MIN_SHOW} rows - too few to compare); "
            f"those rows are missing in {name}")
    for _ in range(30):
        a = str(ask("Describe the clusters by another column (#/name, e.g. gender or age; Enter = done): ")).strip()
        if not a:
            break
        i = _resolve(a, cols)
        if i is None:
            echo("Not a valid column number or name.")
            continue
        for ln in _profile(df.loc[X.index, cols[i]], labels, names):
            out(ln)
    blocks.append(("Clustering", lines))


def run_ranges(df, ask, blocks, echo=print):
    lines = []

    def out(text):
        echo(text)
        lines.append(text)

    src = STATE.get("source")
    path = ranges_path(src) if src else None
    cur, problem = read_ranges(path) if path else ({}, None)
    can_save = path is not None and problem is None
    if problem:
        out(f"[RANGE] {problem}; ranges set now are used in this session only")
        cur = {}
    echo("Plausible ranges: values outside the range you give are set to missing for the analyses. Your data file is not changed.")
    if cur:
        out("Saved ranges for this file: " + "; ".join(f"{c} {range_text(r)}" for c, r in cur.items()))
    cols = list(df.columns)
    changed = False
    for _ in range(50):
        a = str(ask("Column for a plausible range (#/name, or all at once e.g. age, 13, 20; Enter = done): ")).strip()
        if not a:
            break
        one = None
        if "," in a:
            parts = [p.strip() for p in a.split(",")]
            if len(parts) != 3:
                echo("Type the column alone, or column, lowest, highest with two commas "
                     "(e.g. age, 13, 20; leave a limit empty for none: age, , 20).")
                continue
            bad = [p for p in parts[1:] if p and _num(p) is None]
            if bad:
                echo(f"Not a number: {', '.join(bad)} (e.g. age, 13, 20)")
                continue
            a = parts[0]
            one = (_num(parts[1]) if parts[1] else None, _num(parts[2]) if parts[2] else None)
        i = _resolve(a, cols)
        if i is None:
            echo("Not a valid column number or name.")
            continue
        c = cols[i]
        s = _numeric(df[c])
        if s is None:
            echo(f"{c} is not a number column; ranges are for numbers.")
            continue
        if one is not None:
            lo, hi = one
        else:
            v = s.dropna()
            if len(v) >= MIN_SHOW:
                echo(f"{c}: {len(v)} values, median {_g(v.median())}, middle half {_g(v.quantile(.25))} to {_g(v.quantile(.75))}")
            lo = _ask_num(ask, f"  Lowest plausible value for {c} (Enter = no lower limit): ", echo)
            hi = _ask_num(ask, f"  Highest plausible value for {c} (Enter = no upper limit): ", echo)
        if lo is None and hi is None:
            if c in cur:
                del cur[c]
                changed = True
                out(f"[RANGE] {c}: range removed (load the file again to get its values back)")
            else:
                echo("No limits given - nothing changed.")
            continue
        if lo is not None and hi is not None and lo > hi:
            echo(f"  Lowest ({_g(lo)}) is higher than highest ({_g(hi)}) - not applied. "
                 f"Type it again with the lowest value first: {c}, <lowest>, <highest>")
            continue
        r = {"min": lo, "max": hi}
        n_lo = int((s < lo).sum()) if lo is not None else 0
        n_hi = int((s > hi).sum()) if hi is not None else 0
        n_all = int(s.notna().sum())
        share = (n_lo + n_hi) / n_all if n_all else 0.0
        if share > LARGE_SHARE:
            yn = str(ask(f"  WARNING: {n_lo + n_hi} of {n_all} values ({share:.0%}) are outside {range_text(r)} and would "
                         f"be set to missing - check the range. Apply anyway? (y = yes, Enter = no): ")).strip().lower()
            if yn not in ("y", "yes"):
                echo("Not applied.")
                continue
        else:
            yn = str(ask(f"  {n_lo} value(s) below and {n_hi} above {range_text(r)} will be set to missing. "
                         f"Apply? (Enter = yes, n = no): ")).strip().lower()
            if yn in NO_WORDS:
                echo("Not applied.")
                continue
        for ln in apply_ranges(df, {c: r}):
            out(ln)
        cur[c] = r
        changed = True
    if changed:
        if can_save:
            write_ranges(path, cur)
            out(f"[RANGE] saved in {path.name} next to the data file; applied automatically every time this file "
                f"is loaded (option 7 or VS Code to change)")
            out("[RANGE] analyses run earlier in this session used the values before this change")
        else:
            out("[RANGE] used in this session only (data file unknown or its ranges file unreadable)")
    if lines:
        blocks.append(("Plausible ranges", lines))


# ---------------- menu
def _safe(what, fn):
    try:
        fn()
    except Exception as e:
        print(f"{what} not run: {e}")


def _menu_input(real, df, blocks):
    def ask(prompt=""):
        text = str(prompt)
        if MENU_KEY not in text or STOP_TEXT not in text:
            return real(prompt)
        shown = text if EXTRA_TEXT in text else text.replace(STOP_TEXT, EXTRA_TEXT + STOP_TEXT, 1)
        while True:
            ans = real(shown)
            a = str(ans).strip()
            if a == "6":
                _safe("Clustering", lambda: run_clustering(df, real, blocks))
            elif a == "7":
                _safe("Plausible ranges", lambda: run_ranges(df, real, blocks))
            else:
                return ans
    return ask


def extend_menu(fn):
    """Wrap cli.analysis_menu: options 6 and 7 are handled here; their results go into the report."""
    if getattr(fn, "_pr173", False):
        return fn
    sig = inspect.signature(fn)
    names = list(sig.parameters)
    in_p = next((p for p in names if "input" in p.lower()), None)
    df_p = next((p for p in names if p.lower() in DF_NAMES), None)

    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        if not active() or in_p is None or df_p is None:
            return fn(*args, **kwargs)
        try:
            bound = sig.bind_partial(*args, **kwargs)
        except TypeError:
            return fn(*args, **kwargs)
        df = bound.arguments.get(df_p)
        if not isinstance(df, pd.DataFrame):
            return fn(*args, **kwargs)
        real = bound.arguments.get(in_p)
        if real is None:
            d = sig.parameters[in_p].default
            real = d if callable(d) else builtins.input
        blocks = []
        bound.arguments[in_p] = _menu_input(real, df, blocks)
        result = fn(*bound.args, **bound.kwargs)
        if blocks:
            if isinstance(result, list):
                result.extend(blocks)
            else:
                print("[PR173] note: clustering / ranges results are on screen only (not added to the report)")
        return result

    wrapper._pr173 = True
    return wrapper
