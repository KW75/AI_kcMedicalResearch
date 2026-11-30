# Product Requirements Document

Developer document. docs/project/ is left out of the user download; users
read Readme/Setup_Instructions_for_Users.txt and the readme for each menu.

## Project Name
AI kcMedicalResearch - Multi-Mode AI Pipeline for Medical Research and
Clinical Decision Support

## Version
3.0.0 (VERSION in SOURCE_CODE/main.py; git tag v3.0.0). 3.0.0 added OCR ->
Finance (invoices and .eml receipts to one finance table) and the author's
signature in the banners; 2.8.x added SaMD mode and its fixes. Data Analysis
(menu 7) and the Session 53 setup, download and folder changes are on main
after the tag; the version is unchanged.

## Goal
A local-first Python application that helps medical students, researchers
and doctors with structured research and clinical workflows. It has nine
modes on the launcher menu (1-9) plus Setup (10). Eight modes are built on an
AI pipeline; Data Analysis computes every number in Python and calls no AI
model.

The application runs locally with Ollama by default, so confidential
documents and patient data stay on the machine. Cloud providers are
optional, chosen per job, and run only after the user confirms where the
data will be sent.

## Target Users
- Medical students learning research methodology
- Clinical researchers performing literature searches, appraisals,
  systematic reviews and statistics on their own data
- Academic writers producing evidence-based reports
- Doctors seeking decision support on a clinical case (SaMD mode)
- Staff turning invoices and receipts into one finance table (OCR Finance)

## Supported Modes
Numbered as on the launcher menu.

### 1. Coding Mode
Three-agent pipeline for code generation and review.
- Builder AI - generates or modifies code based on task description
- Reviewer AI - reviews code for bugs, standards compliance, and improvements
- Tester AI - generates test plans and assesses deployment readiness
- Iterative loop: Builder > Reviewer > Tester (max 3 iterations)

### 2. Writing Mode
One AI pass that writes, edits and reviews.
- Tracks: Topic (800 words), Article (3,500), Report (500), Synopsis (1,500,
  one document from all files in input/writing/)
- Output: the document (.docx and .md) and a separate review file

### 3. Appraisal Mode
Single-call pipeline for critical appraisal of research papers.
- One AI call per article (no separate roles since Session 53 cont. 23): a structured 7-section appraisal report
- Risk-of-bias scoring in the same call (RoB 2, CASP, AMSTAR 2), from docs/appraisal/scoring-criteria.md
- Plain-language summary (max 200 words) and Evidence Quality Statement (max 100 words); the app adds the disclosure

### 4. Search Mode
Single-agent mode for medical literature searching.
- Researcher AI - searches PubMed and Europe PMC, produces structured
  citation reports
- Supports paper search (specific article) and clinical topic search (narrative)

### 5. RCT Search Mode
Three-agent pipeline for building systematic review search strategies.
- Formulator AI - structures research topic into formal PICO question
- Searcher AI - builds Boolean search strategies across 7 SR databases
- Validator AI - checks PICO alignment and database coverage

### 6. Systematic Review (SR) Mode
Self-contained pipeline for the systematic review workflow.
- Screening, data extraction, risk-of-bias assessment, forest plots
- Reviewer-assisted: reviewer values are required before pooling

### 7. Data Analysis Mode
Statistics on a table of data. No AI model is called, so the data never
leaves the machine and no provider, model or time limit is asked.
- Input: .csv and Excel .xlsx files in input/data_analysis/; each column is
  taken as categorical or continuous, and missing values are reported
- Comparison: Welch t, Mann-Whitney U, ANOVA or Kruskal-Wallis, chosen by
  Shapiro-Wilk; chi-square (Yates for 2x2) or Fisher for small 2x2 tables
- Effect size: Hedges' g, rank-biserial r, eta-squared, epsilon-squared,
  odds ratio and risk difference (2x2), Cramer's V
- Correlation: r or rho with n, CI and p
- Random forest: scores and importances (scikit-learn)
- Report: report.md, report.html (opened in the browser) and report.docx in
  output/data_analysis/<run_id>/; run.log in reports/data_analysis/<run_id>/
- Privacy: no single cell value in the log or report; a group with fewer
  than 3 values shows only its n
- Not in the first version: paired tests, correction for multiple testing,
  models other than random forest

### 8. OCR Mode
Reads PDFs, images, .txt and .docx files from input/ocr/.
- Text layer read directly; scanned pages sent to a local vision model
- One record per file plus a SUMMARY (Papers) or one SYNOPSIS of all files
- Finance: invoices and .eml receipts to one table in the local currency;
  default rates from Setup -> 5; a rate typed during a run is used for that
  run only

### 9. SaMD Mode (Software as a Medical Device)
Clinical decision support for doctors.
- Input: clinical data, clinical questions, lab results and clinical
  photos or photos of lab reports in input/samd/; the doctor can add
  extra information in the terminal
- Output: working diagnosis, ranked differential diagnoses with supporting
  and contradicting findings, red flags, suggested next tests and other
  clinically important information
- Results shown in the browser (local .html file) and saved to
  output/samd/ as .html, .md and .docx; intermediate steps saved to
  reports/samd/
- Every lab value cited must appear in the transcribed source, else it is
  flagged
- Intended use: decision support for a clinician, for research and
  evaluation; not a cleared or certified medical device. The clinician
  makes every decision, and every output says so
- Status: frozen (bug fixes only); known limits in
  Readme/readme_SaMD_pipeline.txt

### 10. Setup (launcher menu 10)
- 1 API keys: saved to .env, hidden while typed
- 2 Local AI: checks Ollama, downloads and updates models
- 3 Open Help: Readme/flashcard-help.html
- 4 Cloud AI models: checks model names with each service and offers the
  names in .env.example
- 5 Set default exchange rate: local currency and the rates of major
  currencies for OCR Finance, saved on the machine only
- 6 Create desktop shortcuts: the app, the Help page and the input,
  reports and output folders, with the icons in assets/

## AI Provider Support

| Provider | Type | Default Model | API Key Required |
|----------|------|---------------|-----------------|
| Ollama | Local (default) | OLLAMA_MODEL in .env, else gemma4:e4b | No |
| Qwen/DashScope | Cloud | qwen-plus-latest | DASHSCOPE_API_KEY |
| DeepSeek | Cloud | deepseek-flash | DEEPSEEK_API_KEY |
| OpenAI | Cloud | gpt-4o-mini | OPENAI_API_KEY |
| Anthropic | Cloud | claude-sonnet-5 | ANTHROPIC_API_KEY |
| Groq | Cloud | llama-3.3-70b-versatile | GROQ_API_KEY |

Provider selection: --provider ollama|qwen|deepseek|openai|anthropic|groq.
Vision modes (SR, OCR, SaMD) accept Ollama, Qwen and OpenAI only. Data
Analysis uses no provider.

## Key Features
- Local first: Ollama is the default and never falls back to cloud
- Cloud gate: every cloud job lists its destinations and needs a typed "y"
  or --confirm-cloud; consent is never saved
- Local model picker; shared vision picker for SR, OCR and SaMD
- Time limit per AI call: 15, 30 or 60 minutes, or none
- All model names configurable via .env
- Cross-platform: Windows, macOS, Linux
- Interactive launcher menu (scripts/launcher.py) with Setup for API keys,
  local models, help, cloud models and default exchange rates

## Distribution
- Users: GitHub Download ZIP. Developer files are left out by export-ignore
  in .gitattributes (tests, reference data, HANDOFF.md, README.md,
  docs/project/, CI, developer scripts). Users start from
  Readme/Setup_Instructions_for_Users.txt; the launchers install
  requirements.txt into a venv at first start (python.org Python 3.11, not
  Anaconda).
- Developers: git clone, which gets every file; README.md and HANDOFF.md;
  tests with python -m pytest -m "not live".
- Role prompts ship inside SOURCE_CODE/prompts/; the Setup guide asks users
  not to change the app's files.

## Non-Goals (current version)
- Multi-agent parallel execution
- Real-time clinical data feeds or EHR integration
- Automated paper downloading (legal constraints)
- Regulatory clearance of SaMD mode, or any autonomous clinical decision
- A hosted web service (removed Session 33)
- AI in Data Analysis: every number comes from Python

## Success Criteria
- All modes produce structured, standards-compliant output
- Full test suite green: python -m pytest -m "not live"
- Ollama demo completes Builder to Reviewer to Tester in under 15 minutes
- Provider switching works cleanly via --provider flag
- Guidelines from docs/ are injected into prompts automatically
- SaMD: every output carries the intended-use statement, and no patient
  data leaves the machine without the cloud gate
- The user download carries every file the app needs and no developer file
  (tests/test_s53_user_download.py)
