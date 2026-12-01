"""GRADE final level calculated by the app (Known Issue #70, Next work item 23).

The model's arithmetic is not trusted (run 20261201_062734 wrote
High - 1 - 1 - 1 = Moderate). Rules (Session 53):
- start: RCT = High; observational (cohort / case-control / cross-sectional)
  = Low; any other design (reviews, non-randomised trials) -> not calculated;
- downgrades only; an upgrade line -> not calculated;
- one line per domain: 'no downgrade' / 'downgrade 1' / 'downgrade 2';
- final = start - total downgrades, floored at Very Low;
- a plain 'Downgrade' (no 1 or 2) takes its size from the report's own
  'GRADE Steps' line (decision B, Dr. Chan 2026-12-01); no size there, or the
  domain line and the Steps line disagree -> that domain is unreadable;
- no GRADE heading -> the section holding the domain lines (run 062734:
  '## 7. Overall Judgement'); no design line in it -> the first
  'Study design:' line in the report;
- anything unreadable -> 'GRADE not calculated: <what>'. No defaults.
Stdlib only.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

LEVELS = ("Very Low", "Low", "Moderate", "High")
DOMAINS = ("Risk of bias", "Inconsistency", "Indirectness",
           "Imprecision", "Publication bias")

_LABEL = r"^\s*(?:[-*]\s+)?(?:\d+[.)]\s+)?(?:\*\*)?\s*{name}\s*(?:\*\*)?\s*:\s*(?:\*\*)?\s*(.*?)\s*$"
_DOMAIN_RE = {d: re.compile(_LABEL.format(name=re.escape(d)), re.I) for d in DOMAINS}
_DESIGN_RE = re.compile(_LABEL.format(name=r"study\s+design"), re.I)
_MODEL_RE = re.compile(
    _LABEL.format(name=r"(?:(?:quality|certainty)\s+of\s+(?:the\s+)?evidence"
                       r"|final\s+(?:grade\s+)?level)"), re.I)
_LEVEL_WORD = re.compile(r"^(very\s+low|low|moderate|high)\b", re.I)
_VALUE = re.compile(r"^(?:no\s+downgrade\b|downgrade\s*(?:by\s*)?([12])\b)", re.I)
_UPGRADE = re.compile(r"\bupgrade[sd]?\s*(?:by\s*)?[12]\b", re.I)
_RCT = re.compile(r"\b(rct|randomi[sz]ed)\b", re.I)
_OBS = re.compile(r"\b(observational|cohort|case[- ]control|cross[- ]sectional)\b", re.I)
_STEPS_RE = re.compile(_LABEL.format(name=r"grade\s+steps?"), re.I)
_STEP_PAIR = re.compile(r"[-\u2212\u2013\u2014]\s*([12])\s*\(\s*([^)]*?)\s*\)")
_PLAIN = re.compile(r"^downgraded?\b(?!\s*(?:by\s*)?[12]\b)", re.I)
PLAIN = "plain"  # bare 'Downgrade': size comes from the GRADE Steps line


@dataclass
class GradeResult:
    calculated: bool
    level: str | None = None
    start: str | None = None
    downgrades: dict = field(default_factory=dict)
    model_level: str | None = None
    reason: str = ""

    @property
    def mismatch(self) -> bool:
        return (self.calculated and self.model_level is not None
                and self.model_level != self.level)

    def steps(self) -> str:
        parts = [f" - {n} ({d.lower()})" for d, n in self.downgrades.items() if n]
        if not parts:
            return f"{self.start}, no downgrades = {self.level}"
        return f"{self.start}{''.join(parts)} = {self.level}"

    def message(self) -> str:
        if not self.calculated:
            return f"GRADE not calculated: {self.reason}"
        text = f"GRADE level calculated by the app: {self.level} ({self.steps()})"
        if self.mismatch:
            text += f". Model wrote {self.model_level}; the steps give {self.level}"
        return text + "."


def start_level(design: str | None) -> str | None:
    if not design:
        return None
    if re.search(r"\b(review|meta[- ]analys)", design, re.I):
        return None
    if re.search(r"\b(non|quasi)[- ]?randomi", design, re.I):
        return None
    rct, obs = bool(_RCT.search(design)), bool(_OBS.search(design))
    if rct and not obs:
        return "High"
    if obs and not rct:
        return "Low"
    return None


def _heading_level(line: str) -> int | None:
    m = re.match(r"^\s*(#{1,6})\s+\S", line)
    if m:
        return len(m.group(1))
    if re.match(r"^\s*\*\*[^*\n]+\*\*\s*:?\s*$", line):
        return 7  # a whole bold line counts as the lowest heading level
    return None


def _section_end(lines: list[str], start: int) -> int:
    lvl = _heading_level(lines[start])
    for j in range(start + 1, len(lines)):
        h = _heading_level(lines[j])
        if h is not None and h <= lvl:
            return j
    return len(lines)


def find_grade_section(lines: list[str]) -> tuple[int, int] | None:
    """Of all headings containing 'GRADE', the one whose section holds the most
    domain lines (ties: the last). None if there is no such heading."""
    best, best_count = None, -1
    for i, line in enumerate(lines):
        if _heading_level(line) is None or not re.search(r"\bGRADE\b", line, re.I):
            continue
        end = _section_end(lines, i)
        count = sum(1 for ln in lines[i + 1:end]
                    for d in DOMAINS if _DOMAIN_RE[d].match(ln))
        if count >= best_count:
            best, best_count = (i, end), count
    if best is not None:
        return best
    # No GRADE heading (run 062734: domains are bullets under
    # '## 7. Overall Judgement'): the heading whose section holds the most
    # domain lines (ties: the last); at least one domain line.
    best_count = 0
    for i, line in enumerate(lines):
        if _heading_level(line) is None:
            continue
        end = _section_end(lines, i)
        count = sum(1 for ln in lines[i + 1:end]
                    for d in DOMAINS if _DOMAIN_RE[d].match(ln))
        if count and count >= best_count:
            best, best_count = (i, end), count
    return best


def _value(v: str):
    """0, 1 or 2; PLAIN for a bare 'Downgrade' (decision B); None if unreadable."""
    v = v.strip().lstrip("*").strip()
    if "|" in v:
        return None  # copied instruction line
    m = _VALUE.match(v)
    if m:
        return int(m.group(1)) if m.group(1) else 0
    if _PLAIN.match(v):
        return PLAIN
    return None


def _first(regex, body):
    for ln in body:
        m = regex.match(ln)
        if m:
            return m.group(1)
    return None


def _steps_sizes(body):
    """Domain -> downgrade size from the 'GRADE Steps' line; None for a domain
    named twice; {} if there is no Steps line."""
    line = _first(_STEPS_RE, body)
    sizes = {}
    if not line:
        return sizes
    for n, label in _STEP_PAIR.findall(line):
        for d in DOMAINS:
            if d.lower() in label.lower():
                sizes[d] = None if d in sizes else int(n)
    return sizes


def _calculate(lines, design):
    sec = find_grade_section(lines)
    if sec is None:
        return GradeResult(False, reason="GRADE section not found"), None
    body = lines[sec[0] + 1:sec[1]]

    model_level = None
    word = _first(_MODEL_RE, body)
    if word and _LEVEL_WORD.match(word):
        model_level = " ".join(w.capitalize() for w in _LEVEL_WORD.match(word).group(1).split())

    if design is None:
        # Inside the GRADE section first, else the first 'Study design:' line
        # anywhere (run 062734 has it only in section 1).
        design = _first(_DESIGN_RE, body) or _first(_DESIGN_RE, lines)
        if not design:
            return GradeResult(False, reason="study design line missing",
                               model_level=model_level), sec
    start = start_level(design)
    if start is None:
        return GradeResult(False, model_level=model_level, reason=(
            f"study design '{design}' has no GRADE starting level "
            "(RCT or observational only)")), sec
    if _UPGRADE.search("".join(body)):
        return GradeResult(False, start=start, model_level=model_level,
                           reason="upgrade not supported (downgrades only)"), sec

    steps = _steps_sizes(body)
    downgrades, bad = {}, []
    for d in DOMAINS:
        vals = [m.group(1) for ln in body if (m := _DOMAIN_RE[d].match(ln))]
        n = _value(vals[0]) if len(vals) == 1 else None
        if n == PLAIN:
            n = steps.get(d)  # decision B: size from the GRADE Steps line
        elif n is not None and d in steps and steps[d] != n:
            n = None  # domain line and Steps line disagree
        if n is None:
            bad.append(d)
        else:
            downgrades[d] = n
    if bad:
        return GradeResult(False, start=start, model_level=model_level,
                           reason=f"{', '.join(bad)} unreadable"), sec

    idx = max(0, LEVELS.index(start) - sum(downgrades.values()))
    return GradeResult(True, level=LEVELS[idx], start=start,
                       downgrades=downgrades, model_level=model_level), sec


def calculate_grade(text: str, design: str | None = None) -> GradeResult:
    return _calculate(text.splitlines(keepends=True), design)[0]


def apply_grade_check(text: str, design: str | None = None) -> tuple[str, GradeResult]:
    """Put the app's line first in the GRADE section; keep the model's text."""
    lines = text.splitlines(keepends=True)
    result, sec = _calculate(lines, design)
    line = result.message()
    if sec is None:
        tail = "" if text.endswith("\n") else "\n"
        return f"{text}{tail}\n{line}. No GRADE level was checked.\n", result
    if not result.calculated:
        line += ". The model's GRADE text below is unchecked."
    h = sec[0]
    if not lines[h].endswith("\n"):
        lines[h] += "\n"
    lines.insert(h + 1, f"{line}\n\n")
    if result.mismatch:
        # Known Issue #70 (g): the model's Evidence Quality Statement repeats its
        # own level; put the app's level above it (the model's text is kept).
        for i, ln in enumerate(lines):
            if re.match(r"^\s*#{1,6}\s*Evidence Quality Statement\b", ln, re.I):
                if not lines[i].endswith("\n"):
                    lines[i] += "\n"
                lines.insert(i + 1, (
                    f"Note from the app: the GRADE level is {result.level}, not "
                    f"{result.model_level} as written below (see section 7).\n\n"))
                break
    return "".join(lines), result
