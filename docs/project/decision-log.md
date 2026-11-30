# Decision Log

Developer document: record of significant architectural and technical
decisions, oldest first. docs/project/ is left out of the user download.

---

## 2026-08-11: Remove CREATE_NEW_PROCESS_GROUP from launcher
**Context:** Launcher subprocess calls to main.py failed because
CREATE_NEW_PROCESS_GROUP on Windows detaches stdin, causing EOFError.
**Decision:** Remove the flag; pass stdin/stdout/stderr explicitly.
**Commit:** 428e190

## 2026-08-11: Auto-detect Ollama model at startup
**Context:** Hard-coded model name (llama3.2) broke when users pulled
different models. Small models (3B) produced unusable output.
**Decision:** Query /api/tags, pick largest non-embedding model. Override
via OLLAMA_MODEL env var.
**Commit:** 2d71bfc

## 2026-08-11: Use qwen-plus-latest for Qwen Cloud
**Context:** Hard-coded qwen3.7-plus broke when Alibaba updated versions.
**Decision:** Default to qwen-plus-latest (always points to current best).
Override via QWEN_MODEL env var.
**Commit:** 2d71bfc

## 2026-08-11: Increase LLM timeout from 5 to 15 minutes
**Context:** 36B model timed out on complex coding prompts within 5 minutes.
**Decision:** Increase thread join timeout to 900s in coding.py and writing.py.
**Commit:** a0cde58

## 2026-08-11: Increase Ollama context to 32768 tokens
**Context:** Builder output (approx 250 lines HTML) plus Reviewer prompt exceeded
8192 context window, causing empty responses.
**Decision:** Set OLLAMA_CONTEXT=32768 in .env, pass num_ctx in provider call.
**Commit:** 90d6c3d

## 2026-08-11: Reduce MAX_ITERATIONS from 5 to 3
**Context:** By iteration 5, accumulated prompt context caused timeouts with
large local models.
**Decision:** Reduce to 3 iterations (sufficient for demo and feedback loop).
**Status:** Pending commit

## 2026-08-11: Rewrite test_live_providers.py
**Context:** Original test file called sys.exit(1) at import time, crashing
pytest collection.
**Decision:** Rewrite with proper pytest skip/assert patterns and register
live mark.
**Commit:** d42f82b

## 2026-08-11: Purge destructive commit 62e412c
**Context:** Commit deleted 2027 lines from main.py under Ollama optimization.
**Decision:** Hard reset to 9aef3e6, force-push, reflog expire + gc prune.
**Result:** Commit permanently removed from history.

## 2026-08-11: Restructure docs/ folder
**Context:** docs/coding/ contained PRD.md, architecture.md, decision-log.md
which are project-level, not coding-mode guidelines. They were incorrectly
injected into coding prompts as if they were coding standards.
**Decision:** Create docs/project/ for project docs. Keep docs/coding/ for
actual coding standards injected into Builder/Reviewer/Tester prompts.
**Status:** Done (2026-08-11)

## 2026-11-20: SaMD mode replaces launcher menu 9 (Dry Run)
**Context:** Menu 9 started `--dry-run`, which only simulates AI calls; it
is a developer tool, not a user mode. Doctors need a mode that takes
clinical data, clinical questions, lab results and clinical photos and
returns a working diagnosis, differential diagnoses and other clinically
important information.
**Decision:**
- New mode `--mode samd` (Software as a Medical Device), launcher menu 9.
  `--dry-run` stays as a main.py flag (tests, C Custom flags); only the
  menu entry goes.
- Input: input/samd/ (clinical photos, photos of lab reports, .txt/.docx
  notes, PDFs), listed when the mode starts; the doctor can add free text
  in the terminal.
- Intermediate steps: reports/samd/<run_id>/ (clinician input, image
  transcriptions, structured case, run.log). Final answer:
  output/samd/<run_id>/ as .html (opened in the browser as a local file,
  no server), .md and .docx. All three folders are already in .gitignore
  (input/*, reports/, output/).
- Providers: Ollama by default, vision model from the shared SR/OCR
  picker; never falls back to cloud. Qwen / OpenAI only behind the cloud
  gate (typed "y"); the banner says clinical images and case text leave
  the machine and asks the user to de-identify them. Same provider lists
  as OCR.
- Intended use: decision support for a clinician, for research and
  evaluation; not a cleared or certified medical device. The clinician
  makes every decision. Every output carries this statement. The name
  SaMD names the regulatory category such software falls into; it is not
  a claim of approval.
- A lab value cited in the answer must appear in the transcribed source,
  else it is flagged (same idea as the SR number gate).
- Version 3.0.0 when the mode ships.
**Commit:** Session 49 (docs first; code in the following PRs)

## 2026-11-28: SaMD pipeline frozen; new work goes to Data Analysis
**Context:** SaMD was built in PRs #98-#125; its known limits are written
down. Further features would keep reopening a clinical pipeline.
**Decision:** Freeze SaMD: bug fixes only. Known limits in the last section
of Readme/readme_SaMD_pipeline.txt. New work goes to Data Analysis.
**Why:** A stable clinical pipeline is easier to evaluate and to trust.
**PR:** #126 (merge 5b6a8d4)

## 2026-11-28: Data Analysis computes in Python and calls no AI
**Context:** Users want statistics on their own tables (.csv, .xlsx). A
language model can get arithmetic wrong, and the data may be confidential.
**Decision:** --mode data_analysis (menu 7) computes every number with
pandas, scipy and scikit-learn. No provider, model or time limit is asked,
and run_cli asks for no API key. Built in steps B1-B7: load, comparison,
effect size, correlation, random forest, report. Logs and reports carry
no single cell value; a group with fewer than 3 values shows only its n.
**Why:** Reproducible numbers, and the data never leaves the machine.
**PR:** #127-#133 (B1-B7; B7 merge c3dbff8)

## 2026-11-29: One requirements file and one CI job
**Context:** Five requirements files with conflicting pins (for example
pywin32 306 and 312) confused colleagues at first install; CI tested a
different set from what the launchers installed.
**Decision:** One exact-pinned requirements.txt, used by both launchers and
by CI. CI has one job that installs it as the launchers do, runs pip check,
the suite and coverage. httpx stays below 0.28.
**Why:** What CI tests is what users install.
**PR:** #134 (merge 6a82339)

## 2026-11-29: reference/ is git-ignored
**Context:** The maintainer keeps test data in reference/ for later use;
some files with personal health data were kept out of git only by a local
.git/info/exclude.
**Decision:** .gitignore ignores reference/, except the three SR
worked-example files in reference/sr_cbt_fibromyalgia/ that tests and docs
read.
**Why:** Test data that may hold patient data must never be committed, on
any machine.
**PR:** #135 (merge 357b589)

## 2026-11-29: HANDOFF.md at the repo root
**Context:** The developer log sat among the user readmes.
**Decision:** git mv to the repo root (history kept); the Readme folder
holds user material only.
**Why:** Users open the Readme folder; the log is for developers.
**PR:** #136 (merge 51b03ef)

## 2026-11-29: Default exchange rates kept on the machine
**Context:** OCR Finance asked for rates on every run. Rates are personal
(the user's local currency) and change over time.
**Decision:** Setup -> 5 Set default exchange rate writes
docs/OCR/default_exchange_rates.txt (git-ignored), seeded once from
reference/ocr_finance/Reference_exchange_rates.txt if present. OCR Finance
uses the defaults; a rate typed at the prompt is used for that run only.
**Why:** A rate typed for one batch of invoices must not silently change
later runs; the defaults change only in Setup.
**PR:** #137 (merge fa7cf6a)

## 2026-11-29: check_no_bom checks only files git would commit
**Context:** A BOM in a git-ignored test file under reference/ stopped the
help-page PR at the check_no_bom step.
**Decision:** check_no_bom and strip_bom look only at files git would
commit (git ls-files --cached --others --exclude-standard); without git
they look at every file.
**Why:** Only committed files can reach users and CI.
**PR:** #139 (merge 86c34d9)

## 2026-11-30: User download without developer files; README.md for developers
**Context:** Colleagues are not developers. The download held tests,
reference data, the developer log and scripts they never use.
**Decision:** export-ignore rules in .gitattributes leave developer files
out of GitHub Download ZIP (git clone still gets everything). README.md
is for developers and is left out too; its top sends users to
Readme/Setup_Instructions_for_Users.txt, where users start.
**Why:** Users see only the app. A separate release package was not
chosen: it would need its own upkeep.
**PR:** #141 (merge 5645030), #143 (merge f7aef4b)

## 2026-11-30: Role prompts stay in the app, in SOURCE_CODE/prompts/
**Context:** The top-level prompts/ folder was thought obsolete. A check
found that menus 1-5 read all 14 files (commit 4487f13 once moved them out
by mistake). At the top level they looked like settings users might edit.
**Decision:** git mv prompts/ to SOURCE_CODE/prompts/; PathManager no
longer creates a prompts folder. The Setup guide asks users not to change
the app's files.
**Why:** Deleting them breaks menus 1-5; inside SOURCE_CODE they read as
part of the app. Planned: warn when a shipped prompt was edited.
**PR:** #142 (merge 491344b)

## 2026-11-30: docs/project/ is developer documentation
**Context:** docs/project/ is left out of the user download; its three
files had fallen behind the code.
**Decision:** architecture.md, PRD.md and this log are written for
developers. Users read the Readme folder.
**Why:** One audience per document keeps both accurate.
**PR:** #144 (merge 7b4215f)

## 2026-11-30: Desktop shortcuts made by Setup, not shipped
**Context:** Colleagues unzip the app anywhere, so a shortcut with a fixed
path would break; the maintainer's own shortcut used an icon outside the repo.
**Decision:** launcher 10 Setup -> 6 Create desktop shortcuts makes five
shortcuts (app, Help page, input, reports, output) pointing at this copy of
the app, with icons from assets/. Windows: .lnk files by PowerShell
WScript.Shell; macOS: a .command file and symbolic links, icons best effort.
Stdlib only. Run it again after moving the app folder.
**Why:** Works wherever the app is; no new package; nothing else on the
Desktop is touched.
**PR:** Session 53 (cont. 18), this change

## 2026-11-30: Prompt files only where the app sends them

**Context:** The prompt audit (Session 53 cont. 26) found that writer-,
editor-, qa- and researcher-prompt.md were listed in role tables but never
sent to the AI; menus 2 and 4 use prompts written in their pipeline code.
Editing those files changed nothing, which misleads anyone maintaining them.

**Decision:** Delete the four files and their table entries. Keep a prompt
file only where the code reads it (RCT Search, --report, --revise). The RCT
Search prompts follow search methods: no RCT filter on CENTRAL, validated
filters only where they exist, no language limit by default, and no
result-count checks before any search has run.

**Consequences:** --list-roles prints a short note for modes without prompt
files. The Validator verdict wording stays fixed because _validator_verdict
reads it; a test protects it.
