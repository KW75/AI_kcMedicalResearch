# AI kcMedical Research

A multi-mode assistant for medical research: coding, writing, critical appraisal, literature and RCT search, systematic review, data analysis (no AI), OCR and SaMD decision support. Local-first: uses Ollama on your own machine by default, so input stays local. Cloud providers (DeepSeek, Qwen, OpenAI, Anthropic, Groq) are available when you choose one for a job.


    Version: 3.0.0
    Tests: 2587 passed, 10 deselected
           (reproduce with `python -m pytest -m "not live" --tb=short -q`)
    CI: GitHub Actions - Green
    GitHub: https://github.com/KW75/AI_kcMedicalResearch


**CONFIDENTIALITY:** every cloud provider transmits your input to an external
API. For patient-identifiable or confidential data, run
locally with `--provider ollama` (see Providers).

## Quick Start

Local install (python.org Python 3.11 + venv, Windows and macOS): see
Local Setup below. Full instructions, including the pinned local install
(requirements.txt): `Readme/Setup_Instructions_for_Users.txt`

## Local Setup (Windows and macOS)

Setup has two steps: (1) install the app, then (2) choose how it thinks
(a cloud provider with an API key, or the free local Ollama).

### Step 1 - Install the app

Requires python.org Python 3.11 (NOT Anaconda/conda - its macOS build
targets an old OS and forces source builds that fail, see #19).

1. Install Python 3.11:
   https://www.python.org/downloads/release/python-3119/
   - Windows: run the installer and tick "Add python.exe to PATH".
   - macOS: choose "macOS 64-bit universal2 installer" (covers Intel and
     Apple Silicon).

2. Get the code, then run the launcher:

       git clone https://github.com/KW75/AI_kcMedicalResearch.git
       cd AI_kcMedicalResearch

   - Windows:  double-click  scripts\windows\AI_kcMedicalResearch_CLI.bat

   - macOS:    open Terminal, then run BOTH lines below. The first moves into
               the project folder; the second starts the app. You must run it
               from the project root, or the file will not be found.

                   cd ~/AI_kcMedicalResearch
                   bash scripts/macos/Mac_kcMedicalResearch_CLI.sh

   The launcher builds `.venv`, installs the pinned dependencies from
   `requirements.txt`, and opens the menu. First run takes a few
   minutes; the screen may look frozen while packages download - this is
   normal, do not close the window. If a compatible Python 3.11 is not
   found, the launcher shows a short message with the download link and
   stops (it never hangs).

### Step 2 - Choose an AI engine (pick ONE)

The app runs after Step 1 but needs a model to produce output.

Option A - Free / local (Ollama), no API key:
1. Install Ollama:  https://ollama.com/download
2. Pull the chat model the app uses:
       ollama pull gemma4:e4b             (the chat model - used by all modes;
                                           about 6.6 GB; needs Ollama 0.30.9 or
                                           newer. On older or slower machines
                                           use qwen3:4b, about 2.5 GB)
3. Copy `.env.example` to `.env` and confirm this line matches the model you
   pulled (already set by default):
       OLLAMA_MODEL=gemma4:e4b
   (If you pulled a different chat model, put its exact name here. If the
    line is commented out, the app uses gemma4:e4b. It never switches model
    on its own: if the model is not pulled, the job stops and tells you to
    run `ollama pull <model>`.)
4. Ollama runs in the background after install; the app connects automatically.
5. When you choose Ollama in the CLI launcher, it lists the chat models you
   have pulled with their size and whether they read images (Image/OCR).
   Embedding models are hidden. Press Enter for your default (OLLAMA_MODEL in
   .env, else gemma4:e4b) or type a number to use another model for this job.
6. For SR and OCR (reading page images and scans), also pull:
       ollama pull qwen3-vl:30b-a3b-instruct   (about 20 GB; runs CPU-only
                                               and is slow)
   SR and OCR use it by default when it is pulled. If it is not, they warn
   and use a smaller vision model (gemma4:e4b), which misses or misreads
   more symbols and table values. The vision model may guess text that is
   covered or unreadable and can drop small print: check obscured labels
   and values against the original page.


Note: v2.5 changed the default from qwen2.5:14b-instruct to gemma4:e4b. It is
smaller (6.6 GB vs 9.0 GB) and reads images (SR and OCR prefer qwen3-vl,
see step 6).
qwen2.5:14b-instruct still works if you already have it: set OLLAMA_MODEL to
its name.

Option B - Cloud provider (DeepSeek, Qwen, OpenAI, Anthropic, Groq):
1. Copy `.env.example` to `.env`.
2. Paste your provider's API key into `.env` (see Providers table).
   Nothing to download; requires a provider account.

Time limit (Option A and B): each AI call stops after 15 minutes by default.
Large local models on slower machines may need longer. Choose with
`--time-limit 15|30|60|none` (minutes; `none` = wait until the model
finishes, stop with Ctrl+C). Example:
`python SOURCE_CODE/main.py --mode writing --time-limit 60`
The launcher asks for it after the model (Enter = 15 minutes).


## Modes

| Menu | Mode          | Flag                   | Roles / what it does |
|------|---------------|------------------------|----------------------|
| 1    | Coding        | `--mode coding`        | Builder, Reviewer, Tester |
| 2    | Writing       | `--mode writing`       | Writer, Editor, Reviewer (one AI call; tracks: Topic, Article, Report, Synopsis) |
| 3    | Appraisal     | `--mode appraisal`     | Appraiser, Methodologist, Summariser |
| 4    | Search        | `--mode search`        | Researcher (1 Topic Search, 2 Article Search) |
| 5    | RCT Search    | `--mode rct_search`    | Formulator, Searcher, Validator |
| 6    | SR            | `--mode sr`            | SR Methodologist; reads page images (vision model) |
| 7    | Data Analysis | `--mode data_analysis` | No AI: statistics in Python on .csv / .xlsx files; nothing leaves this computer |
| 8    | OCR           | `--mode ocr`           | Vision model reads PDFs and page images (1 Papers, 2 Synopsis, 3 Finance) |
| 9    | SaMD          | `--mode samd`          | Decision support for a clinician; not a certified medical device |

Launcher menu 10 is Setup: API keys, local and cloud AI models, the Help page
(`Readme/flashcard-help.html`) and default exchange rates. Each mode has its
own readme in `Readme/`.

Input files for Writing and Appraisal: Word `.docx` tables are read (each
row as `cell | cell | cell`, in document order); save old `.doc` files as
`.docx` first. PDF tables arrive as plain text, so their columns can mix
(PyMuPDF `find_tables` found no usable table in the five SR papers,
Session 48). For a table whose numbers matter, take a screenshot of it,
run it through OCR (menu 8, qwen3-vl), put the record next to the paper,
and check the key numbers against the PDF.

OCR Finance (menu 8, option 3) converts invoices with your default
exchange rates: set them in launcher 10 Setup -> 5 Set default exchange
rate (saved in `docs/OCR/default_exchange_rates.txt`, never committed). A
rate typed at the Finance prompt is used for that run only.

## Providers

| Provider           | Flag                   | Env variable         | Notes                                       |
|--------------------|------------------------|----------------------|---------------------------------------------|
| DeepSeek           | `--provider deepseek`  | `DEEPSEEK_API_KEY`   | Fast, cost-efficient                        |
| Qwen               | `--provider qwen`      | `DASHSCOPE_API_KEY`  | Recommended for SR (auto-uses vision model) |
| OpenAI             | `--provider openai`    | `OPENAI_API_KEY`     | GPT-4 vision                                |
| Anthropic          | `--provider anthropic` | `ANTHROPIC_API_KEY`  | Claude - not available for SR or OCR (they use ollama, qwen or openai). |
| Groq               | `--provider groq`      | `GROQ_API_KEY`       | Fast inference                              |
| Ollama (default)   | `--provider ollama`    | `OLLAMA_HOST`, `OLLAMA_MODEL` | Free, offline. SR and OCR need a vision model (default qwen3-vl:30b-a3b-instruct, about 20 GB, CPU-only; not pulled -> warning, gemma4:e4b); SR results need reviewer checks (Readme/readme_sr_pipeline.txt). Set OLLAMA_MODEL (default gemma4:e4b). |


**Confidentiality gate.** Ollama runs entirely on your machine and starts without any prompt. If you choose a cloud provider, the app first lists every external service your input could be sent to (the chosen provider plus any `FALLBACK_PROVIDERS` backups) and asks `Continue? [y/N]`. Pressing Enter cancels. For scripted or non-interactive runs, add `--confirm-cloud` to accept explicitly; without it, a run with no keyboard attached is refused. Search modes always contact PubMed / Europe PMC with your search terms, even when the AI model is local.

On transient errors (timeout, 429, 502, 503) the system tries the next
provider. Default chain: DeepSeek -> Qwen -> Groq (`FALLBACK_PROVIDERS`).
Auth errors (401, 403) never fall back.

**Ollama never falls back to a cloud provider**, even on timeout. It is the
only provider that keeps input on your own machine.

Qwen and vision: `QWEN_MODEL` (default `qwen-plus-latest`) is text-only. SR
automatically uses `QWEN_VISION_MODEL` (default `qwen3-vl-plus`); no `--model`
flag needed.

## Streaming

All providers stream tokens by default in a TTY. `--no-stream` disables;
non-TTY environments use batch mode automatically.

## Environment Variables (.env)

Copy `.env.example` to `.env`. `.env` is gitignored.

    DEFAULT_PROVIDER=ollama
    FALLBACK_PROVIDERS=deepseek,qwen,groq

    OLLAMA_HOST=http://localhost:11434
    OLLAMA_MODEL=gemma4:e4b
    OLLAMA_CONTEXT=32768
    OLLAMA_NUM_PREDICT=8192
    OLLAMA_TEMPERATURE=0.3

    DEEPSEEK_API_KEY=sk-...
    GROQ_API_KEY=gsk_...
    DASHSCOPE_API_KEY=sk-...
    DASHSCOPE_BASE_URL=https://dashscope-intl.aliyuncs.com/compatible-mode/v1
    QWEN_MODEL=qwen-plus-latest
    QWEN_VISION_MODEL=qwen3-vl-plus
    OPENAI_API_KEY=sk-...
    ANTHROPIC_API_KEY=sk-ant-...

    SR_STUDY_OVERRIDES=input/sr/study_overrides.yaml

    CLI_THEME=dark

If you used the old Streamlit web interface before v2.4.7 (the interface was
removed in v2.6), rotate your API keys and delete any `%TEMP%\ai_km_run_*.bat`
files - that version wrote keys to disk in plaintext. Clearing `.env` does not
revoke a key.

## Running Tests

    python -m pytest -m "not live" --tb=short -q          # standard suite
    python -m pytest -q                                   # all markers incl. live
    python -m pytest --cov=SOURCE_CODE --cov-report=html  # with coverage
    python -m pytest -m live -v                           # live provider smoke tests

`scripts/check_no_bom.py` runs in CI before pytest and fails on any UTF-8 BOM
in source files git would commit; git-ignored files (such as test data in
`reference/`) are not checked. `scripts/strip_bom.py` removes them.

## SR Pipeline

**READ `docs/sr/REVIEWER_GUIDE.md` BEFORE USING SR OUTPUT IN A REVIEW.**

Extraction is LLM-based and cannot verify its own semantics. It will emit a
confident, precise effect size whether or not it understood the paper.
Extraction is also non-deterministic: the same PDF can yield different
means/SDs/Ns across runs, and (measured Session 26) neither `seed` nor
`temperature=0` changes that on qwen-vl-plus. Every vision extraction is
therefore run 3 times and majority-voted; disagreement is written to
`nondet_flag` (see Tripwire columns). Every extracted mean, SD, and N must
still be checked against the source PDF before any pooled estimate is
reported - agreement is stability, not correctness.

### Running it

    Windows:        copy *.pdf input\sr\
    macOS/Linux:    cp *.pdf input/sr/

    python SOURCE_CODE/main.py --mode sr --provider qwen
    python SOURCE_CODE/main.py --mode sr --provider qwen --n-agreement 1   # single call, no vote

Run directly (not via the launcher menu) so the interactive PICO prompts get a
real TTY. Outputs:

    reports/sr/<run_id>/    # systematic_review.docx/.html, forest_plot.png, forest_plot_subgroups.png, audit CSVs
    output/sr/figures/      # mirror of forest_plot.png, forest_plot_subgroups.png
    output/sr/reports/      # mirror of report files

### Tripwire columns in `results_csv`

These flag studies for a closer look. They never correct or exclude.

- `plausibility_flag` - implausible effect-size magnitude (|g| > 1.5).
- `sd_se_warning` - text path only: an SD value drawn from a line that also
  mentions SE/SEM.
- `group_timepoint_warning` - a group label that looks like a timepoint, or
  identical intervention/control labels.
- `source_quote_warning` - the schema requires a VERBATIM per-arm source
  quote on both extraction paths. Flags: missing quote; value absent from
  its own quote; SE/SEM in an SD's quote; multiple-timepoint or
  within-subject phrasing; tabular rows with 3+ mean(SD) cells; (text path)
  quote not found verbatim in the source.
- `nondet_flag` / `nondet_runs` - vision path runs N=3 and votes mean/SD/N
  per arm and both group labels. `unanimous`; `field:majority` (2 of 3);
  `field:no_majority` (all differed, run-1 value kept); `table_shift` (runs
  read different table cells - a majority here is a coin flip);
  `single_run` (`--n-agreement 1`, nothing voted); `not_checked` (error or
  Anthropic path). Per-run values are in `extracted_data.csv`
  (`nondet_detail.*`). See `REVIEWER_GUIDE.md` §3.5.

The quotes land in `extracted_data.csv`
(`primary_outcome.source_quote_intervention` / `_control`) so every number
can be audited without reopening the PDF. `extracted_data.csv` also records
`outcome_selected` and `timepoint_selected`, surfaced in the Stage 4
`[OUTCOME/TIMEPOINT]` provenance block.

Stage 4 prints a summary block for each check unconditionally - a clean run
prints "0 flagged of N extracted" with coverage notes. An empty run prints
"0 flagged of 0 extracted" so a silent-empty run cannot look like a clean
run. The `[AGREEMENT]` block counts voted studies only: an `--n-agreement 1`
run prints "not checked", never "0 flagged". Every audit CSV row carries `run_id`. Stage 2 prints a
`[SCREENING]` accounting block; screening retries transient network errors,
because an error-based drop is not a valid PRISMA exclusion.

These are deterministic pattern checks, not semantic verification. Manual
verification against the PDF is required regardless of whether any flag
fired. The Anthropic path runs the source-quote check and group/timepoint
check but not the text-line SD/SE check - a permanent limitation, see
`REVIEWER_GUIDE.md` §6.

### CMap offset-decode

Several corpus PDFs have text layers whose ToUnicode CMap is shifted by a
constant offset (every "H" reads as "I"). Screening tries offsets +/-1, +/-2
scored by English stopword counts before falling back to OCR. Decoder
behaviour pinned by `tests/test_cmap_offset_decode.py` (16 cases: all four
offsets, space-to-`!` failure shape, false-positive guards).

## Study Metadata and Manual Overrides

Study metadata (first author, year, DOI) is resolved in three stages, each
overriding the last:

1. Metadata returned by the extraction model.
2. Metadata derived from the PDF (PyMuPDF metadata, DOI regex, copyright
   year). Best-effort; flagged as `metadata_source = "pdf_auto (verify)"`.
3. Reviewer overrides from `input/sr/study_overrides.yaml`.

Overrides are keyed by PDF filename. Metadata fields fill only when
extraction left them blank; numeric outcome fields REPLACE whatever
extraction produced.

    "some_paper.pdf":
      first_author: Nguyen
      year: 2021
      n_intervention: 42
      n_control: 40
      mean_intervention: 4.10
      sd_intervention: 1.85
      note: "Table 2, 12-week endpoint. Verified from PDF p.7, 2026-08-17."

Extraction still runs when an override exists, so the log shows
`field(7.32->7.35)` (corrected), `field(confirmed 7.35)` (agreed), or
`field(absent->7.35)`. The "confirmed" case is a real cross-check; do not
disable extraction for overridden studies.

Overrides affect extraction and meta-analysis only. Screening and RoB 2.0
re-read the PDF independently — this is intentional; RoB is a bias
assessment about the same reviewer's data and should not be influenced by
reviewer-entered values. See `docs/sr/REVIEWER_GUIDE.md` §5-6.

The end of Stage 3 prints a DATA PROVENANCE SUMMARY listing every study with
overridden values or auto-derived metadata. Both must be described in the
review's data-collection methods.

## Known Issues

Issue numbers are stable so that HANDOFF.md and commit messages can cite
them; gaps are closed issues. Closed issues up to Session 40: `git show 2923cc3:Readme/RESOLVED_ISSUES.md`; later ones are in HANDOFF session notes.

| #  | Issue | Priority | What to do |
|----|-------|----------|------------|
| 2  | WeasyPrint not installed; PDF report falls back to HTML | Medium | |
| 3  | Anthropic and Gemini geo-restricted from dev machine | Low | VPN or skip. Blocks the planned Anthropic -> Gemini switch. |


#9 (SD/SE confusion) and #10 (within- vs between-group) are mitigated by the
tripwires above but still require the manual checks in `REVIEWER_GUIDE.md`
sections 3.1 and 2.2.

### API errors

When a provider call fails, the app prints the provider's own reply and a
hint (Session 48). Update the LLM to the latest model: for Ollama, choose
launcher 10 Setup -> 2 Local AI and pull the model again; for cloud
providers, `git pull` (or download the latest release) and copy the
`*_MODEL` lines from `.env.example` into `.env`. For cloud providers, make
sure the API has enough tokens. A system environment variable with the
same name (for example `ANTHROPIC_MODEL` set by another tool) overrides
`.env`.
In the launcher, 10 Setup -> 4 Cloud AI models checks your model names with
each provider (costs no tokens) and offers the `.env.example` name; and
10 Setup -> 2 Local AI -> 3 Update pulled models pulls every local model
again. Neither switches to a newer model on its own.
## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Make your changes
4. Run tests: `python -m pytest -m "not live" --tb=short -q`
5. Commit and push
6. Create a pull request

---

## Session 29 - 2026-10-22 - branch v2.5-major-updates

Goal for v2.5: local-first for confidentiality. Ollama is the default;
cloud is chosen per job with a warning; nothing ever switches from local
to cloud automatically.

On main before branching:
- `d20cae8`: Ollama fallback default llama3.2 -> `OLLAMA_DEFAULT_MODEL`
  (qwen2.5:14b-instruct) in providers.py. New test pins README and
  .env.example `OLLAMA_MODEL=` lines to the constant.
- Verified by reading the code: Ollama never falls back to cloud, on the
  streaming route (stream_ai -> _stream_ollama only) or the batch route
  (call_ai_with_fallback chain = [ollama]). The 2026-09-02 macOS note
  "app fell back and completed" cannot have been Ollama falling back to
  cloud; that run must have used another provider.

On branch:
- SR screening could send article text to DeepSeek.
  `RelevanceScreener.screen_by_pdf_path` used
  `provider_urls.get(provider, provider_urls["deepseek"])`, so
  provider="anthropic" or an unknown name POSTed the text to
  api.deepseek.com. The normal pipeline never reached it: for Anthropic,
  Stage 1 uploads every PDF (an upload failure stops the run) and
  screen_batch routes by file_id. So no past run leaked. The route is now
  refused with an error. Pinned by
  `tests/test_screener_provider_routing.py`, which failed before the fix.

Noted, not fixed:
- rob2_tool.py reads `OLLAMA_URL`; the rest of the app reads `OLLAMA_HOST`.
  FIXED (Session 40, v2.11): rob2_tool.py reads `OLLAMA_HOST` too; SR
  screening and RoB2 on Ollama go through call_ollama_provider (num_ctx set).
- An Ollama SR run screens locally, then fails at extraction (no vision).
  FIXED (Session 40, v2.11): SR extraction runs on Ollama; a model without
  'vision' stops the run before any AI call.
  Since commit 3b the launcher then offers qwen or openai (API key set,
  [CLOUD] banner + typed y); a direct run of pipelines/sr/main.py stops.
- main.call_ai swallows streaming errors (`except Exception: pass`), so an
  Ollama failure waits through two timeouts. Revisit with time limits.
- RelevanceScreener defaults to provider="anthropic",
  model="claude-opus-5-5"; rct_search and main.py functions default to
  provider="deepseek".
