"""Default exchange rates for OCR -> Finance (Session 53 (cont. 10)).

docs/OCR/default_exchange_rates.txt holds the user's local currency and the
rate of each other currency (local currency for 1 unit). It is set in
launcher 10 Setup -> 5 Set default exchange rate and is git-ignored, so each
user keeps their own. OCR Finance (menu 8, option 3) reads it as defaults; a
rate typed at the Finance prompt is used for that run only and is never
written here. Standard library only, so the launcher can import it.
"""
from __future__ import annotations

import os
import re
from datetime import date as _date
from decimal import Decimal, InvalidOperation
from pathlib import Path

REL = Path("docs") / "OCR" / "default_exchange_rates.txt"
OLD_REL = Path("reference") / "ocr_finance" / "Reference_exchange_rates.txt"
LEGACY_NAME = "finance_rates.csv"  # first version, in input/ocr
DEFAULT_LOCAL = "HKD"
MAJOR = ("USD", "EUR", "GBP", "JPY", "CNY", "HKD", "AUD", "CAD", "CHF", "SGD")
TEMPLATE = (
    "# Default exchange rates for OCR -> Finance (launcher menu 8, option 3).\n"
    "# Set them in launcher 10 Setup -> 5 Set default exchange rate, or edit here.\n"
    "# local = the currency the totals are shown in.\n"
    "# Other lines: code,rate,date - rate = local currency for 1 unit, date =\n"
    "# when it was set (optional), e.g. USD,7.80,2026-11-29 means 1 USD = 7.80 HKD.\n"
    "# Lines starting with # are ignored. A rate typed at the Finance prompt is\n"
    "# used for that run only and is never written here.\n"
    "local,HKD\n"
)
_ISO_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
_CODE = re.compile(r"[A-Z]{3}")


def today() -> str:
    return _date.today().isoformat()


def is_code(text) -> bool:
    return bool(_CODE.fullmatch(str(text or "")))


def fmt(rate) -> str:
    """7.80 -> '7.8', 100 -> '100' (never exponent form)."""
    return "" if rate is None else format(rate.normalize(), "f")


def parse_line(line):
    """None (blank/comment), "bad", ("LOCAL", code, None) or (code, rate, date).
    Accepts 'USD,7.80,2026-11-26', 'USD 7.80', 'USD = 7.80', '1 USD = 7.80 HKD'."""
    s = line.split("#", 1)[0].strip().lstrip("*-\u2022 \t").strip()
    if not s:
        return None
    s = re.sub(r"(?i)^local\s+currency\b", "local", s)
    toks = [t for t in re.split(r"[,\s=:\u2248~]+", s) if t]
    if toks and toks[0] == "1":
        toks = toks[1:]
    if len(toks) < 2:
        return "bad"
    key = toks[0].upper()
    if key == "LOCAL":
        if re.fullmatch(r"[A-Za-z]{3}", toks[1]):
            return ("LOCAL", toks[1].upper(), None)
        return "bad"
    if not _CODE.fullmatch(key):
        return "bad"
    try:
        rate = Decimal(toks[1])
    except InvalidOperation:
        return "bad"
    if not rate.is_finite() or rate <= 0:
        return "bad"
    when = next((t for t in toks[2:] if _ISO_DATE.fullmatch(t)), "")
    return (key, rate, when)


def parse_answer(text):
    """A Setup answer: "keep" (Enter), "remove" ('-'), a Decimal above 0, or
    None (not understood)."""
    s = (text or "").strip().replace(",", "")
    if not s:
        return "keep"
    if s == "-":
        return "remove"
    try:
        rate = Decimal(s)
    except InvalidOperation:
        return None
    return rate if rate.is_finite() and rate > 0 else None


def load(path, log=print, seeds=()) -> dict:
    """{"local", "rates", "dates"} from the defaults file. A missing file is
    copied once from the first existing seed (the old reference file, an old
    input/ocr/finance_rates.csv), else gets the template. The local currency
    always has rate 1."""
    path = Path(path)
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        src = next((Path(s) for s in seeds if s and Path(s).is_file()), None)
        if src is not None:
            text = src.read_bytes().decode("utf-8-sig", errors="replace")
            path.write_bytes(text.encode("utf-8"))
            log(f"Default exchange rates copied from {src} to {path} "
                f"(the old file is no longer read).")
        else:
            path.write_bytes(TEMPLATE.encode("utf-8"))
            log(f"No default exchange rates yet: template written to {path}. "
                f"Set them in launcher 10 Setup -> 5 Set default exchange rate.")
    local, rates, dates = DEFAULT_LOCAL, {}, {}
    text = path.read_bytes().decode("utf-8-sig", errors="replace")
    for n, line in enumerate(text.splitlines(), 1):
        p = parse_line(line)
        if p is None:
            continue
        if p == "bad":
            log(f"    WARNING: {path.name} line {n} skipped: {line.strip()}")
            continue
        key, value, when = p
        if key == "LOCAL":
            local = value
            continue
        rates[key], dates[key] = value, when
    rates[local] = Decimal("1")
    dates.pop(local, None)
    return {"local": local, "rates": rates, "dates": dates}


def save(path, book) -> None:
    """Write the whole file: comments, local line, one code,rate[,date] line
    per currency. Written to a temp file first, so a failed save keeps the old."""
    path = Path(path)
    local = book["local"]
    lines = [l for l in TEMPLATE.splitlines() if l.startswith("#")]
    lines.append(f"local,{local}")
    for code in sorted(book["rates"]):
        if code == local:
            continue
        when = book["dates"].get(code, "")
        lines.append(f"{code},{fmt(book['rates'][code])}" + (f",{when}" if when else ""))
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    os.replace(tmp, path)


def set_rate(book, code, rate, when) -> None:
    book["rates"][code] = rate
    book["dates"][code] = when


def remove_rate(book, code) -> None:
    book["rates"].pop(code, None)
    book["dates"].pop(code, None)


def set_local(book, code) -> None:
    """New local currency: the old rates were in the old one, so all go."""
    book["local"] = code
    book["rates"] = {code: Decimal("1")}
    book["dates"] = {}


def major_for(local) -> list:
    return [c for c in MAJOR if c != local]


def listed_codes(book) -> list:
    """Major currencies (without the local one), then any others with a rate."""
    local = book["local"]
    extra = sorted(c for c in book["rates"] if c != local and c not in MAJOR)
    return major_for(local) + extra
