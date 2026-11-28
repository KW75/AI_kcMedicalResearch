"""Data analysis B6: Random forest - which columns help to predict one outcome.

Every number comes from scikit-learn / numpy; no AI model is used. Rules
(Readme/readme_data_analysis_pipeline.txt, section 3.10):
  outcome categorical (2 to 10 values, each >= MIN_PER_CLASS rows) -> classifier
  outcome continuous -> regressor
  N_TREES trees, random seed SEED; every other usable column is a predictor
  (predictor_plan() names the ones left out and why); rows with a missing value
  in the outcome or a predictor are left out; at least MIN_ROWS rows.
  FOLDS-fold cross-validation (stratified for a classifier): accuracy, balanced
  accuracy, ROC AUC (2 values) / R-squared, RMSE; mean and SD over the folds.
  Permutation importance on each fold's held-out rows, averaged over the folds.
Printed: column names, scores and importances; no prediction for any row.
s53_look8: scikit-learn 1.9.1 gave identical numbers on the dev venv (pandas 3,
numpy 2) and on the CI pins (pandas 2.2.2, numpy 1.26.4, scipy 1.13.1).
scikit-learn is imported inside forest(), so the other menus still work if it
is missing.
"""
from __future__ import annotations

import numpy as np
from pandas.api.types import is_bool_dtype, is_numeric_dtype

from .compare import CompareError, _grid, fmt, label, ordered
from .table import CATEGORICAL_MAX_LEVELS, describe_column

N_TREES = 500
REPEATS = 10        # shuffles per predictor in permutation importance
FOLDS = 5
SEED = 0
N_JOBS = -1         # trees in parallel threads; the trees do not depend on it
MIN_ROWS = 30
MIN_PER_CLASS = 5
TOP = 10
INSTALL_HINT = "python -m pip install -r requirements-local.txt"


def f3(x) -> str:
    """Three decimals; -0.000 prints as 0.000."""
    s = f"{float(x):.3f}"
    return "0.000" if s == "-0.000" else s


def predictor_plan(df, outcome_index):
    """(used, left): used = [(index, name, how)], how = number/bool/text; left = [(name, why)]."""
    used, left = [], []
    for i in range(df.shape[1]):
        if i == outcome_index:
            continue
        s = df.iloc[:, i]
        name = str(s.name)
        kind = describe_column(s)["kind"]
        vals = s.dropna()
        levels = int(vals.nunique())
        if kind == "date":
            left.append((name, "date (dates are not analysed)"))
        elif kind == "empty":
            left.append((name, "no values"))
        elif levels < 2:
            left.append((name, "same value in every row"))
        elif is_bool_dtype(s):
            used.append((i, name, "bool"))
        elif is_numeric_dtype(s):
            whole = bool((vals == vals.round()).all())
            if whole and levels == len(vals) and levels > CATEGORICAL_MAX_LEVELS:
                left.append((name, f"whole numbers, every value different ({levels} values) "
                                   "- an ID?"))
            else:
                used.append((i, name, "number"))
        elif levels <= CATEGORICAL_MAX_LEVELS:
            used.append((i, name, "text"))
        else:
            left.append((name, f"text with {levels} values (more than "
                               f"{CATEGORICAL_MAX_LEVELS})"))
    return used, left


def _design(df, used, rows):
    """Model matrix (floats) and its column names; text -> one 0/1 column per value."""
    cols, names = [], []
    for i, name, how in used:
        s = df.iloc[:, i][rows]
        if how == "text":
            for lv in ordered(s.unique()):
                cols.append((s == lv).to_numpy(dtype=float))
                names.append(f"{name} = {label(lv)}")
        else:
            cols.append(s.to_numpy(dtype=float))
            names.append(name)
    return np.column_stack(cols), names


def forest(df, outcome_index) -> dict:
    """Cross-validated random forest for one outcome; the lines say what was done."""
    y_all = df.iloc[:, outcome_index]
    yname = str(y_all.name)
    yk = describe_column(y_all)["kind"]
    if yk not in ("continuous", "categorical"):
        raise CompareError(f"the outcome must be continuous or categorical; {yname} is {yk}.")
    try:
        from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
        from sklearn.inspection import permutation_importance
        from sklearn.metrics import (accuracy_score, balanced_accuracy_score,
                                     mean_squared_error, r2_score, roc_auc_score)
        from sklearn.model_selection import KFold, StratifiedKFold
    except ImportError as e:
        raise CompareError(f"scikit-learn is not installed; run: {INSTALL_HINT}") from e
    used, left = predictor_plan(df, outcome_index)
    if not used:
        raise CompareError("no column can be used as a predictor.")
    rows = y_all.notna().to_numpy()
    for i, _, _ in used:
        rows = rows & df.iloc[:, i].notna().to_numpy()
    n_all, n = int(df.shape[0]), int(rows.sum())
    if n < MIN_ROWS:
        raise CompareError(f"only {n} rows have the outcome and every predictor; the random "
                           f"forest needs at least {MIN_ROWS}. A predictor with many missing "
                           "values can be removed from the table.")
    y = y_all[rows].reset_index(drop=True)
    classify = yk == "categorical"
    counts = None
    if classify:
        classes = ordered(y.unique())
        if len(classes) < 2:
            raise CompareError(f"{yname} has only one value in the rows used; nothing to predict.")
        if len(classes) > CATEGORICAL_MAX_LEVELS:
            raise CompareError(f"{yname} has {len(classes)} values; a categorical outcome may "
                               f"have at most {CATEGORICAL_MAX_LEVELS}.")
        code = {c: k for k, c in enumerate(classes)}
        yv = np.array([code[v] for v in y])
        counts = np.bincount(yv, minlength=len(classes))
        if counts.min() < MIN_PER_CLASS:
            raise CompareError(f"every outcome value needs at least {MIN_PER_CLASS} rows for "
                               f"{FOLDS}-fold cross-validation; the smallest has "
                               f"{int(counts.min())}.")
        split = StratifiedKFold(n_splits=FOLDS, shuffle=True, random_state=SEED)
        Model = RandomForestClassifier
    else:
        yv = y.to_numpy(dtype=float)
        split = KFold(n_splits=FOLDS, shuffle=True, random_state=SEED)
        Model = RandomForestRegressor
    X, names = _design(df, used, rows)
    scores, imps = {}, []
    for tr, te in split.split(X, yv):
        m = Model(n_estimators=N_TREES, random_state=SEED, n_jobs=N_JOBS).fit(X[tr], yv[tr])
        pred = m.predict(X[te])
        if classify:
            scores.setdefault("Accuracy", []).append(accuracy_score(yv[te], pred))
            scores.setdefault("Balanced accuracy", []).append(
                balanced_accuracy_score(yv[te], pred))
            if len(classes) == 2:
                scores.setdefault("ROC AUC", []).append(
                    roc_auc_score(yv[te], m.predict_proba(X[te])[:, 1]))
        else:
            scores.setdefault("R-squared", []).append(r2_score(yv[te], pred))
            scores.setdefault("RMSE", []).append(float(np.sqrt(mean_squared_error(yv[te], pred))))
        pi = permutation_importance(m, X[te], yv[te], n_repeats=REPEATS, random_state=SEED,
                                    n_jobs=1)
        imps.append(pi.importances_mean)
    imps = np.array(imps)
    imp_mean, imp_sd = imps.mean(axis=0), imps.std(axis=0, ddof=1)
    order = [int(j) for j in np.argsort(-imp_mean, kind="stable")]
    score_ms = {k: (float(np.mean(v)), float(np.std(v, ddof=1))) for k, v in scores.items()}

    used_text = f"Rows used: {n} of {n_all}"
    if n_all - n:
        used_text += f" ({n_all - n} left out: the outcome or a predictor missing)"
    lines = [f"Random forest: {yname}", used_text,
             f"Model: random forest {'classifier' if classify else 'regressor'}, {N_TREES} "
             f"trees, random seed {SEED}",
             f"Outcome: {yk}" + (f", {len(classes)} values" if classify else ""),
             f"Predictors used ({len(used)}): " + ", ".join(nm for _, nm, _ in used)]
    if left:
        lines.append(f"Left out ({len(left)}):")
        lines += [f"  {nm}: {why}" for nm, why in left]
    lines += ["", f"Cross-validation ({FOLDS}-fold{', stratified' if classify else ''}): "
                  "mean (SD over the folds)"]
    for k, (mu, sd) in score_ms.items():
        ff = fmt if k == "RMSE" else f3
        lines.append(f"  {k}: {ff(mu)} (SD {ff(sd)})")
    if classify:
        lines.append(f"  Share of the commonest value: {f3(counts.max() / n)} "
                     "(a model that always guesses it gets this accuracy)")
    else:
        lines.append("  R-squared 0 = no better than predicting the mean")
    top = order[:TOP]
    metric = "accuracy" if classify else "R-squared"
    lines += ["", f"Permutation importance, top {len(top)} of {len(names)} model columns "
                  f"(drop in {metric} when the column's values are shuffled, on held-out rows):"]
    lines += _grid(["#", "Predictor", "Importance", "SD"],
                   [[str(r + 1), names[j], f3(imp_mean[j]), f3(imp_sd[j])]
                    for r, j in enumerate(top)], left=(1,))
    lines.append("Near 0 or below 0: the model did not use that predictor. Exploratory: "
                 "importance does not show cause.")
    return {"model": "classifier" if classify else "regressor", "scores": score_ms,
            "importance": {names[j]: (float(imp_mean[j]), float(imp_sd[j]))
                           for j in range(len(names))},
            "ranking": [names[j] for j in order], "used": [nm for _, nm, _ in used],
            "left": dict(left), "n_used": n, "n_left": n_all - n, "lines": lines}
