"""
SOURCE_CODE/pipelines/appraisal/appraisal.py
============================================
Appraisal mode engine  - critical appraisal of medical literature.

One AI call per article: _system_prompt() plus every .md file in
docs/appraisal/ (the guide, the scoring criteria, any custom checklist).
No role prompt from SOURCE_CODE/prompts/ is used. The code, not the AI,
adds DISCLOSURE to the .md and .docx reports (Session 53).

Pipeline (per article):
    APPRAISER   -  output/appraisal/APPRAISAL_[stem]_[ts].md + .docx
                  reports/appraisal/APPRAISAL_[stem]_[ts].md  (process log)
                  reports/appraisal/APPRAISAL_SESSION_[ts]_SUMMARY.md
"""

from __future__ import annotations

import datetime
import sys
import threading
from pathlib import Path
from typing import Callable

# Add SOURCE_CODE to path
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent.parent
SOURCE_CODE_DIR = PROJECT_ROOT / "SOURCE_CODE"
sys.path.insert(0, str(SOURCE_CODE_DIR))

from utils.path_utils import PATH_MANAGER, get_input_dir, get_output_dir
from pipelines.appraisal.grade_calc import apply_grade_check  # Known Issue #70

# ---------------------------------------------------------------------------
# Optional dependencies
# ---------------------------------------------------------------------------
try:
    from docx import Document
    from docx.shared import Pt
    _DOCX_AVAILABLE = True
except ImportError:
    _DOCX_AVAILABLE = False

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------
DISCLOSURE = (
    "This appraisal was produced with AI assistance. "
    "All ratings and judgements must be verified by a qualified clinician "
    "before being used to inform clinical decisions."
)

DOCS_DIR_NAME  = "appraisal"
INPUT_DIR_NAME = "appraisal"

# ---------------------------------------------------------------------------
# Path helpers
# ---------------------------------------------------------------------------
def _project_root() -> Path:
    return Path(__file__).resolve().parent.parent.parent.parent.parent


def _ts() -> str:
    return datetime.datetime.now().strftime("%Y%m%d_%H%M%S")


def _paths(root: Path) -> dict:
    return {
        "doc_root":    PROJECT_ROOT / "docs"    / DOCS_DIR_NAME,
        "input":   PROJECT_ROOT / "input"   / INPUT_DIR_NAME,
        "output":  PROJECT_ROOT / "output"  / INPUT_DIR_NAME,
        "reports": PROJECT_ROOT / "reports" / INPUT_DIR_NAME,
    }


# ---------------------------------------------------------------------------
# Spinner
# ---------------------------------------------------------------------------
class _Spinner:
    def __init__(self, message: str = "Processing"):
        self._message = message
        self._stop_event = threading.Event()
        self._thread = threading.Thread(target=self._spin, daemon=True)

    def _spin(self) -> None:
        frames = ["|", "/", "-", "\\"]
        idx = 0
        while not self._stop_event.is_set():
            sys.stdout.write(f"\r  {frames[idx % len(frames)]}  {self._message}... ")
            sys.stdout.flush()
            self._stop_event.wait(0.15)
            idx += 1
        sys.stdout.write(f"\r  OK  {self._message} -- done.          \n")
        sys.stdout.flush()

    def __enter__(self):
        self._thread.start()
        return self

    def __exit__(self, *_):
        self._stop_event.set()
        self._thread.join()


# ---------------------------------------------------------------------------
# LLM wrapper
# ---------------------------------------------------------------------------
def _call_llm(
    system_prompt: str,
    user_prompt: str,
    call_llm_fn: Callable,
    spinner_message: str = "Appraising",
) -> str:
    with _Spinner(spinner_message):
        try:
            result = call_llm_fn(system_prompt, user_prompt)
        except Exception as exc:
            result = f"[ERROR] LLM call failed: {exc}"
    return result


# ---------------------------------------------------------------------------
# I/O helpers
# ---------------------------------------------------------------------------
def _load_guidelines(docs_dir: Path) -> str:
    """Load all .md files from docs/appraisal/ as guidelines."""
    parts: list[str] = []
    if not docs_dir.exists():
        return ""
    for f in sorted(docs_dir.rglob("*.md")):
        parts.append(f"### {f.name}\n{f.read_text(encoding='utf-8')}")
    return "\n\n".join(parts)


def _load_input_files(input_dir: Path) -> list:
    """Load all supported files from input_dir.
    Returns list of (stem, content, suffix) tuples.
    """
    extensions = {".md", ".txt", ".docx", ".pdf"}
    results: list = []
    if not input_dir.exists():
        return results
    for f in sorted(input_dir.iterdir()):
        if not f.is_file() or f.suffix.lower() not in extensions:
            continue
        suffix = f.suffix.lower()
        stem   = f.stem
        if suffix == ".docx":
            try:
                from pipelines.shared.doc_reader import read_docx  # S48: + tables
                content = read_docx(f)
            except Exception:
                content = f"[Could not read {f.name}]"
        elif suffix == ".pdf":
            try:
                import fitz
                pdf = fitz.open(str(f))
                content = "\n\n".join(page.get_text() for page in pdf)
                pdf.close()
                if not content.strip():
                    content = f"[PDF {f.name} contained no extractable text]"
            except ImportError:
                content = "[PDF reading requires PyMuPDF: pip install pymupdf]"
            except Exception as exc:
                content = f"[Could not read PDF {f.name}: {exc}]"
        else:
            content = f.read_text(encoding="utf-8", errors="replace")
        results.append((stem, content, suffix))
    return results


def _write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def _add_inline_runs(paragraph, text: str) -> None:
    import re
    pattern = re.compile(r"(\*\*(.+?)\*\*|\*(.+?)\*|([^*]+))")
    for match in pattern.finditer(text):
        if match.group(2):
            paragraph.add_run(match.group(2)).bold = True
        elif match.group(3):
            paragraph.add_run(match.group(3)).italic = True
        elif match.group(4):
            paragraph.add_run(match.group(4))


def _write_docx(path: Path, content: str, title: str = "") -> None:
    if not _DOCX_AVAILABLE:
        print("  [WARN] python-docx not available -- skipping .docx export.")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    import re
    doc = Document()
    if title:
        doc.add_heading(title, level=0)
    for line in content.splitlines():
        s = line.rstrip()
        if s.startswith("#### "):
            doc.add_heading(s[5:], level=4)
        elif s.startswith("### "):
            doc.add_heading(s[4:], level=3)
        elif s.startswith("## "):
            doc.add_heading(s[3:], level=2)
        elif s.startswith("# "):
            doc.add_heading(s[2:], level=1)
        elif re.fullmatch(r"([-*_])( *\1){2,}", s.strip()):
            doc.add_paragraph("")  # ---, ***, * * * or ___ separator (Session 53)
        elif s.startswith("- ") or s.startswith("* "):
            # Session 53: **bold** / *italic* inside bullets; no extra spaces
            _add_inline_runs(doc.add_paragraph(style="List Bullet"),
                             s[2:].strip())
        elif len(s) > 2 and s[0].isdigit() and s[1] in ".)":
            _add_inline_runs(doc.add_paragraph(style="List Number"),
                             s[2:].strip())
        else:
            _add_inline_runs(doc.add_paragraph(), s)
    disc = doc.add_paragraph()
    run  = disc.add_run(DISCLOSURE)
    run.italic = True
    run.font.size = Pt(9)
    doc.save(str(path))


def _strip_fences(text: str) -> str:
    import re
    text = re.sub(r"^```[a-zA-Z]*\n", "", text.strip())
    text = re.sub(r"\n```$", "", text.strip())
    return text.strip()


def _with_disclosure(text: str) -> str:
    """The .md report ends with DISCLOSURE, written by the code and never by
    the AI (Session 53). The .docx gets it from _write_docx."""
    return f"{text.rstrip()}\n\n---\n\n*{DISCLOSURE}*\n"


# ---------------------------------------------------------------------------
# Prompt builders
# ---------------------------------------------------------------------------
def _system_prompt(guidelines: str) -> str:
    return (
        "You are a medical research appraisal expert performing a "
        "critical appraisal of a medical research article.\n\n"
        "You must follow the appraisal guide and scoring criteria exactly. "
        "Produce a structured 7-section appraisal report followed by a "
        "plain-language summary and an evidence quality statement. "
        "Apply GRADE evidence rating. "
        "If a custom checklist is present in the guidelines, apply it as well.\n\n"
        "Format: markdown headings, bullet points and bold text only. "
        "No tables, no LaTeX or $...$ maths, no HTML. Write symbols as plain "
        "text (for example: >= 3, 4.4 +/- 13.7 mA, $10,000). "
        "For risk of bias give one bullet per domain: domain, rating, reason.\n\n"
        "## Appraisal Guidelines\n\n"
        f"{guidelines}"
    )


def _appraiser_user_prompt(
    direct_instructions: list,
    article_content: str,
    stem: str,
) -> str:
    instr_block = ""
    if direct_instructions:
        instr_block = (
            "## DIRECT TASK INSTRUCTIONS\n"
            + "\n".join(
                i.lstrip("> ").strip() if isinstance(i, str) else str(i)
                for i in direct_instructions
            )
            + "\n\n"
        )
    return (
        f"{instr_block}"
        f"## Article to Appraise: {stem}\n\n"
        f"{article_content}\n\n"
        "## Task\n"
        "Produce a complete critical appraisal report following the mandatory "
        "7-section structure defined in your guidelines. "
        "End with a plain-language summary of at most 200 words, then an "
        "evidence quality statement of at most 100 words. "
        "Do not add a disclosure or signature; the app adds its own."
    )


# ---------------------------------------------------------------------------
# Report helper
# ---------------------------------------------------------------------------
def _write_process_log(
    reports_path: Path,
    stem: str,
    timestamp: str,
    content: str,
) -> Path:
    """Write a brief process log to reports/appraisal/."""
    filename   = f"APPRAISAL_{stem}_{timestamp}.md"
    word_count = len(content.split())
    preview    = content[:300].replace("\n", " ").strip()
    if len(content) > 300:
        preview += "..."
    body = (
        f"# Appraisal Process Log  - {stem}\n"
        f"**Timestamp:** {timestamp}  \n"
        f"**Word count:** {word_count}  \n\n"
        "---\n\n"
        f"## Preview\n\n{preview}\n\n"
        "---\n\n"
        f"*Full report saved to output/appraisal/APPRAISAL_{stem}_{timestamp}.docx*\n"
    )
    path = reports_path / filename
    _write_text(path, body)
    print(f"  [LOG]    {filename}")
    return path


def _write_session_summary(
    reports_path: Path,
    timestamp: str,
    articles: list,
) -> None:
    filename = f"APPRAISAL_SESSION_{timestamp}_SUMMARY.md"
    lines = [
        "# Appraisal Session Summary\n",
        f"**Timestamp:** {timestamp}  ",
        f"**Articles appraised:** {len(articles)}\n",
        "---\n",
    ]
    for i, a in enumerate(articles, 1):
        lines.append(f"### {i}. {a['stem']}")
        lines.append(f"- Output: `output/appraisal/APPRAISAL_{a['stem']}_{a['ts']}.md`")
        lines.append(f"- DOCX:   `output/appraisal/APPRAISAL_{a['stem']}_{a['ts']}.docx`")
        lines.append(f"- Log:    `reports/appraisal/APPRAISAL_{a['stem']}_{a['ts']}.md`\n")
    _write_text(reports_path / filename, "\n".join(lines))
    print(f"  [SUMMARY] {filename}")


# ---------------------------------------------------------------------------
# Public entry point
# ---------------------------------------------------------------------------
# Ollama's context (num_ctx, default 32768 tokens) holds prompt + answer.
# Same budget as writing.SYNOPSIS_LOCAL_MAX_CHARS: 8192 tokens kept for the
# answer leaves about LOCAL_PROMPT_BUDGET characters for the whole prompt.
# Ollama drops the START of a prompt that is too long - here the guidelines -
# so the article limit is what is left after the system prompt (guidelines
# included) and the task text, never more than APPRAISAL_LOCAL_MAX_CHARS
# (Session 53 cont. 27: the guidelines grew from ~3,300 to ~12,000
# characters; a custom checklist in docs/appraisal/ lowers the limit).
# One AI call per article, so a local run skips only the article that is too
# large (Session 48). Cloud runs are not limited.
APPRAISAL_LOCAL_MAX_CHARS = 80_000
LOCAL_PROMPT_BUDGET = 90_000


def local_article_limit(guidelines: str, direct_instructions: list | None = None,
                        stem: str = "") -> int:
    """Largest article (characters) a local run can send with these guidelines."""
    overhead = (len(_system_prompt(guidelines))
                + len(_appraiser_user_prompt(direct_instructions or [], "", stem)))
    return max(0, min(APPRAISAL_LOCAL_MAX_CHARS, LOCAL_PROMPT_BUDGET - overhead))


def run_appraisal(
    direct_instructions: list,
    call_llm_fn: Callable,
    verbose: bool = True,
    local: bool = False,
) -> None:
    root      = _project_root()
    paths     = _paths(root)
    timestamp = _ts()

    for p in [paths["input"], paths["output"], paths["reports"]]:
        p.mkdir(parents=True, exist_ok=True)

    input_files = _load_input_files(paths["input"])
    if not input_files:
        print("  [APPRAISAL] No files in input/appraisal/ -- place articles there first.")
        return

    guidelines = _load_guidelines(paths["doc_root"])
    session_log: list[dict] = []

    print(f"\n  [APPRAISAL] Found {len(input_files)} article(s) to appraise.\n")

    skipped: list[str] = []
    for stem, content, suffix in input_files:
        limit = local_article_limit(guidelines, direct_instructions, stem)
        if local and len(content) > limit:
            print(f"  [APPRAISAL] {stem}{suffix}: {len(content):,} characters"
                  f" - too large for local AI (limit {limit:,} with the"
                  " current guidelines in docs/appraisal/). Skipped.")
            print("  Use a cloud provider for this article, or shorten it.")
            skipped.append(f"{stem}{suffix}")
            continue
        if verbose:
            print(f"  {'='*56}")
            print(f"  Appraising: {stem}{suffix}")
            print(f"  {'='*56}")

        appraisal_out = _call_llm(
            _system_prompt(guidelines),
            _appraiser_user_prompt(direct_instructions, content, stem),
            call_llm_fn,
            f"Appraising {stem[:40]}",
        )
        appraisal_out = _strip_fences(appraisal_out)
        # Known Issue #70: the app, not the model, sets the GRADE level.
        appraisal_out, grade = apply_grade_check(appraisal_out)
        print(f"  [GRADE] {grade.message()}")

        # Write full report to output/
        out_md   = paths["output"] / f"APPRAISAL_{stem}_{timestamp}.md"
        out_docx = paths["output"] / f"APPRAISAL_{stem}_{timestamp}.docx"
        _write_text(out_md, _with_disclosure(appraisal_out))
        _write_docx(out_docx, appraisal_out,
                    title=f"Critical Appraisal  - {stem}")

        # Write process log to reports/
        _write_process_log(paths["reports"], stem, timestamp, appraisal_out)

        if verbose:
            print(f"  [MD]     output/appraisal/APPRAISAL_{stem}_{timestamp}.md")
            print(f"  [DOCX]   output/appraisal/APPRAISAL_{stem}_{timestamp}.docx")

        session_log.append({"stem": stem, "ts": timestamp})

    _write_session_summary(paths["reports"], timestamp, session_log)
    msg = f"\n  [APPRAISAL] Done. {len(session_log)} article(s) processed"
    if skipped:
        msg += (f", {len(skipped)} skipped (too large for local AI): "
                + ", ".join(skipped))
    print(msg + ".")
    print("  Check output/appraisal/ for reports and reports/appraisal/ for logs.\n")


# ---------------------------------------------------------------------------
# Direct-instruction parser (shared utility)
# ---------------------------------------------------------------------------
def parse_direct_instructions(raw: str) -> list:
    lines = []
    for line in raw.splitlines():
        stripped = line.strip()
        if stripped.startswith(">"):
            lines.append(stripped)
    return lines


# Session 53 PR F: safety net for LaTeX symbols in the AI reply.
# Only the exact symbols below, written between dollar signs, are changed;
# plain amounts such as $10,000 are left alone.
import re as _re_latex

_LATEX_SYMBOLS = {
    "rightarrow": "->", "Rightarrow": "=>", "to": "->", "leftarrow": "<-",
    "geq": ">=", "ge": ">=", "leq": "<=", "le": "<=",
    "pm": "+/-", "times": "x", "approx": "~", "neq": "!=",
}
_LATEX_RE = _re_latex.compile(
    r"\$\s*\\("
    + "|".join(sorted(_LATEX_SYMBOLS, key=len, reverse=True))
    + r")\s*\$")


def _clean_latex(text):
    """Turn the LaTeX symbols in _LATEX_SYMBOLS into plain text."""
    if not isinstance(text, str):
        return text
    return _LATEX_RE.sub(lambda m: _LATEX_SYMBOLS[m.group(1)], text)


_strip_fences_raw = _strip_fences


def _strip_fences(text, *args, **kwargs):  # noqa: F811
    """Original _strip_fences, then the LaTeX safety net."""
    return _clean_latex(_strip_fences_raw(text, *args, **kwargs))
