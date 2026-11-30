# Architecture

Developer document. docs/project/ is left out of the user download (see User
download); users start from Readme/Setup_Instructions_for_Users.txt.

## Overview
AI_kcMedicalResearch is a local-first Python command-line application (no web
UI since Session 33) for medical research and clinical decision support. Eight
modes are AI pipelines; Data Analysis (menu 7) computes every number in Python
and calls no AI model. The launcher (scripts/launcher.py) starts
SOURCE_CODE/main.py with --mode, --provider and --model. Ollama (local) is the
default provider and never falls back to cloud. A cloud provider runs only
after the cloud gate: the job lists every destination and needs a typed "y"
or --confirm-cloud.

## Project Structure

    AI_kcMedicalResearch/
    +-- SOURCE_CODE/
    |   +-- prompts/           <- role prompts: RCT Search (menu 5), --report, --revise (part of the app; moved here in Session 53)
    |   +-- main.py            <- CLI (parse_args, run_cli), mode dispatch, cloud gate
    |   +-- providers.py       <- call_<provider>_provider, fallback order, LOCAL_ONLY_PROVIDERS
    |   +-- streaming.py       <- streamed replies
    |   +-- ollama_models.py   <- local model list, capabilities, shared vision picker (stdlib only)
    |   +-- cloud_models.py    <- Setup -> 4 Cloud AI models (stdlib only)
    |   +-- exchange_rates.py  <- Setup -> 5 default exchange rates for OCR Finance (stdlib only)
    |   +-- desktop_shortcuts.py <- Setup -> 6 desktop shortcuts: .lnk on Windows, .command and links on macOS (stdlib only)
    |   +-- time_limits.py     <- --time-limit 15/30/60/none (stdlib only)
    |   +-- pipelines/
    |   |   +-- coding/        <- Builder -> Reviewer -> Tester loop
    |   |   +-- writing/       <- one pass: write + edit + review (Topic/Article/Report/Synopsis)
    |   |   +-- appraisal/     <- critical appraisal of papers
    |   |   +-- search/        <- literature search (PubMed, Europe PMC)
    |   |   +-- rct_search/    <- Formulator -> Searcher -> Validator
    |   |   +-- sr/            <- systematic review (self-contained)
    |   |   +-- ocr/           <- reader.py, engine.py, cli.py (Finance: invoices and receipts)
    |   |   +-- samd/          <- SaMD clinical decision support (built Sessions 49-52; frozen)
    |   |   +-- data_analysis/ <- statistics computed in Python, no AI (Session 53)
    |   |   +-- shared/        <- cross-pipeline helpers (document reader)
    |   +-- utils/             <- path_utils.py: PathManager creates input/, output/, reports/ per mode
    +-- scripts/
    |   +-- launcher.py        <- interactive menu
    |   +-- windows/           <- Windows launcher and setup
    |   +-- macos/             <- macOS launcher and setup
    |   +-- check_no_bom.py    <- no UTF-8 BOM in files git would commit (PR scripts, CI)
    |   +-- strip_bom.py       <- removes BOMs from the same files
    |   +-- sr_score_run.py    <- scores an SR run against tests/fixtures/sr_truth.yaml
    +-- docs/                  <- mode guidelines injected into prompts (docs/<mode>/*.md)
    |   +-- project/           <- architecture.md, decision-log.md, PRD.md (developer docs)
    |   +-- sr/                <- REVIEWER_GUIDE.md (what reviewers check by hand)
    |   +-- OCR/               <- default_exchange_rates.txt from Setup -> 5; git-ignored, made on first save
    +-- reference/             <- standardisation and test data, git-ignored except the SR example
    |   +-- sr_cbt_fibromyalgia/  <- SR reference set and reviewer-checked values
    +-- assets/                <- icon files (.ico Windows, .png macOS) for the desktop shortcuts
    |                             from Setup -> 6: app, readme (Help page), input, output, reports
    +-- HANDOFF.md             <- developer log: Tests and Branch rows, one entry per PR
    +-- Readme/                <- user guides: Setup_Instructions_for_Users.txt (start here),
    |                             flashcard-help.html (Setup -> 3 Open Help, launcher H),
    |                             one readme per pipeline
    +-- input/<mode>/          <- user files (gitignored, except
    |                             input/sr/study_overrides.yaml)
    +-- output/<mode>/         <- final results (gitignored)
    +-- reports/<mode>/        <- run logs and intermediate steps (gitignored)
    +-- tests/                 <- pytest suite (count: the Tests line at the top of README.md)
    +-- .github/               <- CI workflow: one job, test
    +-- .env                   <- keys and model settings (never committed)
    +-- .env.example           <- template for .env (tracked although a .gitignore rule matches it)
    +-- .gitattributes         <- line endings; export-ignore rules for the user download
    +-- .gitignore
    +-- pytest.ini
    +-- requirements.txt       <- the one requirements file, exact pins (launchers and CI)
    +-- START_HERE.txt         <- first file users see in the download: how to start; points to the Setup guide
    +-- README.md              <- developer readme (GitHub front page); points users to the Setup guide

## Core Components

### SOURCE_CODE/main.py
- CLI argument parsing (parse_args) and run_cli; VERSION
- Mode dispatch on --mode: coding, writing, appraisal, search, rct_search,
  sr, ocr, samd, data_analysis
- Cloud gate: data_destinations() and confirm_data_destinations(). SR, OCR
  and SaMD call one provider directly (no fallback chain), so they list only
  the chosen provider. data_analysis calls no AI model, so it lists none and
  run_cli asks for no API key
- Environment loading (.env via python-dotenv)

### Role prompts and guideline files
- Role prompts: SOURCE_CODE/prompts/<role>-prompt.md, 7 files (AI_DIR in
  main.py and in pipelines/rct_search/rct_search.py; ROLE_FILES_* tables in
  main.py). They are part of the app: RCT Search (menu
  5), --mode writing --report and --mode coding --revise read them. RCT
  Search skips a role whose prompt is missing; the writing report raises FileNotFoundError.
- Guidelines per role: DOC_FILES_BY_ROLE in main.py maps each role to files
  in docs/<mode>/.
- Fixed (Session 53 cont. 22): DOC_FILES_BY_ROLE no longer lists
  docs/coding/PRD.md, architecture.md and decision-log.md (they live in
  docs/project/, developer-only); every file it lists exists. It is read
  only by list_roles, which prints each role's prompt and guideline files;
  it does not decide what the AI is sent.
- Appraisal (menu 3) has no role prompts (Session 53 cont. 23): one AI call
  per article with the system prompt in pipelines/appraisal/appraisal.py
  plus every .md in docs/appraisal/ (appraisal-guide.md,
  scoring-criteria.md, any custom checklist). The unused appraisal-,
  methodologist- and summariser-prompt.md and ROLE_FILES_APPRAISAL were
  removed. The code, not the AI, adds the disclosure to the .md and .docx.
- Appraisal .docx (Session 53 cont. 24): bullet and numbered lines get
  real bold/italic from **...** and *...*; ***, * * *, ___ and --- lines
  are separators. The .md is unchanged.
- Appraisal scoring (Session 53 cont. 25): scoring-criteria.md names one
  tool per design (RoB 2; CASP cohort, 12 questions; CASP case-control,
  11; JBI analytical cross-sectional, 8; AMSTAR 2, 16 items with 7
  critical), has no fixed missing-data cut-offs, and asks for GRADE steps
  that add up. appraisal-guide.md adds two accuracy rules (effect sizes
  with their outcome and time point; "not reported" instead of guessing).
- Prompt audit (Session 53 cont. 26): writer-, editor-, qa- and
  researcher-prompt.md were never sent to the AI (menus 2 and 4 use the
  prompts written in writing.py and search.py) and were deleted with
  ROLE_FILES_WRITING, ROLE_FILES_SEARCH and their DOC_FILES_BY_ROLE
  entries. ALL_MODES holds coding (--revise) and rct_search; --list-roles
  says when a mode has no prompt files. RCT Search: the Validator also gets
  the Formulator's PICO question; the Formulator states assumptions
  instead of asking; no result-count checks (none exist at this stage);
  RCT filter only where validated, none on CENTRAL; no language limit by
  default. The verdict wording read by _validator_verdict is unchanged.
- PathManager (utils/path_utils.py) has prompts_dir = SOURCE_CODE/prompts but
  does not create it, and since PR #149 it no longer creates an empty
  tests/ folder.
- Appraisal local limit (Session 53 cont. 27): local_article_limit() in
  appraisal.py = min(APPRAISAL_LOCAL_MAX_CHARS 80,000, LOCAL_PROMPT_BUDGET
  90,000 - system prompt with guidelines - task text), so a bigger
  docs/appraisal/ (custom checklists) lowers the article limit instead of
  pushing the guidelines out of Ollama's window. appraisal-guide.md adds a
  sign rule (+/- and minus signs lost in PDF text) and asks for all five
  GRADE domains, each stated.

### Provider System (SOURCE_CODE/providers.py)
- One function per provider: call_ollama_provider, call_qwen_provider,
  call_deepseek_provider, call_openai_provider, call_anthropic_provider,
  call_groq_provider
- Ollama, OpenAI and Qwen calls accept page images (PNG) for vision work
- Ollama is in LOCAL_ONLY_PROVIDERS: it never falls back to cloud
- Ollama options (context, temperature, num_predict) are read from .env at
  call time; every Ollama request sends think: false

### Local models (SOURCE_CODE/ollama_models.py)
- Lists pulled models (/api/tags) and their capabilities (/api/show)
- Default text model: OLLAMA_MODEL in .env, else gemma4:e4b
- Shared vision picker for SR, OCR and SaMD; SR prefers
  qwen3-vl:30b-a3b-instruct when pulled

### Pipeline Pattern
Most pipelines follow the same pattern:
1. Load guidelines from docs/<mode>/
2. Load input files from input/<mode>/
3. Build the system prompt (guidelines as context) and the user prompt
4. Call the provider
5. Parse the reply, iterate if the mode does so
6. Write results to output/<mode>/ and, where the mode keeps them, logs and
   intermediate steps to reports/<mode>/

### Guidelines Injection
Each pipeline reads the .md files in its docs/<mode>/ folder, joins them
with section headers and puts them into the system prompt. Updating a .md
file in docs/ changes the AI's behaviour without a code change.

### scripts/launcher.py
Interactive menu: 1 Coding, 2 Writing, 3 Appraisal, 4 Search, 5 RCT Search,
6 SR Pipeline, 7 Data Analysis, 8 OCR, 9 SaMD (was Dry Run - --dry-run stays
a main.py flag, reachable through C Custom flags), 10 Setup; C Custom flags,
H Help, X Exit. Setup: 1 API keys, 2 Local AI, 3 Open Help, 4 Cloud AI
models, 5 Set default exchange rate, 6 Create desktop shortcuts. It asks for
the provider, model and time
limit (7 Data Analysis asks none: it uses no AI), then runs main.py as a
subprocess with stdin, stdout and stderr inherited. Modules the launcher
imports are stdlib only.

## SaMD Mode (built Sessions 49-52, frozen)
Clinical decision support for doctors. Intended use: decision support for a
clinician, for research and evaluation; not a cleared or certified medical
device. The clinician makes every decision.

Status: frozen from PR #126 (Session 52): bug fixes only. Known limits:
Readme/readme_SaMD_pipeline.txt (last section).

| Folder | Content |
|--------|---------|
| input/samd/ | clinical photos, photos of lab reports, .txt/.docx notes, PDFs |
| reports/samd/<run_id>/ | clinician input, image transcriptions, structured case, run.log |
| output/samd/<run_id>/ | final answer as .html (opened in the browser), .md, .docx |

Flow:

    launcher 9 -> main.py --mode samd --provider P --model M
      -> list files in input/samd/; doctor picks files, types extra information
      -> lab photos transcribed (no summary); clinical photos described
         (no diagnosis at this step)                   -> reports/samd/<run_id>/
      -> structured case (history, findings, labs with units and ranges)
                                                       -> reports/samd/<run_id>/
      -> working diagnosis, ranked differential diagnoses with findings for
         and against, red flags, suggested next tests
      -> check: every lab value cited must appear in the transcribed source
      -> output/samd/<run_id>/ .html (local file opened in the browser, no
         server), .md, .docx

Provider: Ollama by default (vision model from the shared picker); Qwen or
OpenAI only after the cloud gate. The cloud banner says clinical images and
case text leave the machine and asks the user to de-identify them.

## Data Analysis Mode (Session 53)
Statistics on a table of data. Every number is computed by Python (pandas,
scipy; scikit-learn for the random forest). No AI model is called, so the data
never leaves the machine and the launcher asks no provider, model or time
limit.

| Folder | Content |
|--------|---------|
| input/data_analysis/ | data tables: .csv and Excel .xlsx |
| reports/data_analysis/<run_id>/ | run.log (names, counts, group labels, per-group summaries (n only below 3 values), effect sizes, correlations (n, r or rho, CI, p) and random forest scores and importances; no single cell value) |
| output/data_analysis/<run_id>/ | report.md, report.html (opened in the browser), report.docx: the run, the column table and every analysis of the run (B7); no single cell value, no folder path |

Flow:

    launcher 7 -> main.py --mode data_analysis   (no --provider, no --model)
      -> list .csv / .xlsx files in input/data_analysis/          (B1, built)
      -> load the table; each column categorical or continuous;
         missing values reported                                  (B2, built)
      -> submenus: Comparison (B3, built), Effect size (B4, built),
         Correlation (B5, built), Random forest (B6, built)
      -> report .html / .md / .docx                               (B7, built)

Not in the first version: paired tests; models other than random forest.

## OCR Finance exchange rates
OCR (menu 8) option 3 Finance turns invoices and .eml receipts into one table
in the user's local currency.
- Setup -> 5 Set default exchange rate (exchange_rates.py) asks for the local
  currency, then the rate of each major currency against it; Enter keeps a
  value.
- Saved to docs/OCR/default_exchange_rates.txt (a line "local,HKD", then
  lines such as "USD,7.84,2026-11-29"). The folder is git-ignored and made on
  first save. The path is written with exact case (docs/OCR) for
  case-sensitive file systems.
- First use copies reference/ocr_finance/Reference_exchange_rates.txt once,
  if present.
- A Finance run uses the defaults; a rate typed at the prompt is used for
  that run only and never saved.

## Desktop shortcuts
Setup -> 6 Create desktop shortcuts (desktop_shortcuts.py, stdlib only) makes
five shortcuts pointing at this copy of the app: the launcher, the Help page
and the input, reports and output folders (made first if missing), with icons
from assets/. Windows: .lnk files by PowerShell WScript.Shell; paths go in
environment variables, and the Desktop comes from
[Environment]::GetFolderPath('Desktop'). macOS: a .command file that runs the
launcher script with bash, and symbolic links; icons set with osascript, best
effort. Other systems: nothing is made. Only the five names are replaced.
Tests use a temporary Desktop and fake PowerShell and osascript.

## User download

Session 53 (cont. 21): `/.gitignore` and `/.gitattributes` are export-ignore too - users never need them; git clone, CI and git archive still read the attributes. `START_HERE.txt` at the root is the first file users see in the unzipped folder; it points to `Readme/Setup_Instructions_for_Users.txt`.

Users download the app with GitHub "Download ZIP", which is a git archive of
main and honours export-ignore in .gitattributes. Left out: `/tests`,
`/reference`, `/HANDOFF.md`, `/README.md`, `/docs/project`, `/.github`,
`/scripts/check_no_bom.py`, `/scripts/strip_bom.py`,
`/scripts/sr_score_run.py`, `/pytest.ini`, `/.dockerignore`. About 140 of
about 400 tracked files remain. git clone, CI and the tests get every file.
- Rules are anchored with "/" and never match the app (SOURCE_CODE, the
  launcher, scripts/windows, scripts/macos, Readme, requirements.txt,
  .env.example): tests/test_s53_user_download.py.
- A new developer-only file needs an export-ignore line here and in
  .gitattributes, and an entry in DEV_DIRS or DEV_FILES in
  tests/test_s53_user_download.py.
- GitHub still shows README.md on the repo page, so its top sends users to
  Readme/Setup_Instructions_for_Users.txt. Files that ship to users
  (launchers, requirements.txt, Readme/) point to the Setup guide, not README.

## Developer tooling
- Python 3.11 (python.org, not Anaconda); the launchers make the venv.
- requirements.txt is the one requirements file, exact pins; the launchers
  and CI install the same file (httpx stays below 0.28).
- CI (.github/): one CI job, test: installs requirements.txt as the
  launchers do, pip check, python -m pytest -m "not live", coverage.
- scripts/check_no_bom.py and strip_bom.py look only at files git would
  commit (git ls-files --cached --others --exclude-standard); without git
  they look at every file. Git-ignored data (reference/, input/, output/,
  reports/) never blocks a PR.
- HANDOFF.md (repo root): Tests row, Branch row and one log entry per PR.
- PR scripts: check-only first, then --apply. New tests must fail first on
  the old code; the script commits on the local branch before the repo
  tests, because the download tests read git archive HEAD.

## Data Flow

    User input -> launcher.py -> main.py --mode X --provider Y --model Z
      -> cloud gate (cloud providers only)
      -> pipeline loads docs/X/*.md as guidelines
      -> pipeline loads input/X/* as source material
      -> pipeline builds the prompt and calls the provider
      -> reply parsed; iterate if the mode does so
      -> results written to output/X/; logs and steps to reports/X/

## Configuration
All runtime settings come from .env:
- DEFAULT_PROVIDER (empty = ollama), FALLBACK_PROVIDERS
- OLLAMA_HOST, OLLAMA_MODEL (empty = gemma4:e4b), OLLAMA_CONTEXT,
  OLLAMA_NUM_PREDICT, OLLAMA_TEMPERATURE
- Cloud models: QWEN_MODEL, DEEPSEEK_MODEL and the other *_MODEL values
  (launcher 10 Setup -> 4 Cloud AI models shows the active values)
- API keys: DASHSCOPE_API_KEY, DEEPSEEK_API_KEY, OPENAI_API_KEY,
  ANTHROPIC_API_KEY, GROQ_API_KEY
Not in .env: the default exchange rates (docs/OCR/default_exchange_rates.txt).
