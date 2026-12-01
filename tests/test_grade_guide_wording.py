"""Known Issue #70: the guide asks for the size of each downgrade.

Run 062734 wrote a plain 'Downgrade' because the guide said 'write "downgrade"
or "no downgrade"' and 'minus 1 for every domain', while scoring-criteria.md
allows two levels for a very serious concern. The old example also downgraded
for inconsistency, which scoring-criteria.md forbids for a single study.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "SOURCE_CODE" / "pipelines" / "appraisal"))

import grade_calc as g  # noqa: E402

GUIDE = ROOT / "docs" / "appraisal" / "appraisal-guide.md"
WORDING = '"no downgrade", "downgrade 1" (serious) or "downgrade 2" (very serious)'
EXAMPLE = "High - 1 (risk of bias) - 2 (imprecision) = Very Low"


def _s7():
    t = GUIDE.read_text(encoding="utf-8")
    start = t.index("### 7. Overall Judgement")
    return t[start:t.index("\n## ", start)]


def test_guide_asks_for_size_of_each_downgrade():
    s = _s7()
    assert WORDING in s
    assert 'write "downgrade" or "no downgrade"' not in s
    assert "minus 1 for every domain" not in s


def test_guide_example_is_valid_grade():
    s = _s7()
    assert EXAMPLE in s
    assert "- 1 (inconsistency)" not in s


def test_report_written_as_guide_asks_is_calculated():
    report = "\n".join([
        "## 1. Study Details",
        "* **Study design:** Randomized Controlled Trial (RCT)",
        "",
        "## 7. Overall Judgement",
        "* **GRADE Domains Check:**",
        "    * Risk of bias: downgrade 1 (serious) - allocation concealment not reported",
        "    * Inconsistency: no downgrade - single study",
        "    * Indirectness: no downgrade - clinical outcome",
        "    * Imprecision: downgrade 2 (very serious) - n = 32",
        "    * Publication bias: no downgrade - not assessed",
        f"* **GRADE Steps:** {EXAMPLE}.",
        "* **Quality of evidence:** Very Low.",
    ]) + "\n"
    r = g.calculate_grade(report)
    assert r.calculated, r.reason
    assert r.level == "Very Low" and not r.mismatch
