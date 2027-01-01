# HANDOFF

Single source of truth for the next session. Read this, then work.
Session-by-session history (1-23): `git show 2923cc3:Readme/HANDOFF_archive_pre_S19.md`
(file removed in Session 41) and git log; consult it only before reopening a closed issue.

Repository: https://github.com/KW75/AI_kcMedicalResearch
Live app:   https://ai-kcmedicalresearch.onrender.com
Health:     https://ai-kcmedicalresearch.onrender.com/_stcore/health

---

## Session-opening checklist

Before treating any Open Issue as work, and before ending the session:

1. **Test count check.** Grep `README.md` for `Tests: NNN passed`; run
   `python -m pytest -m "not live" --collect-only -q | tail -1` (or
   equivalent) and confirm the two match. Update README if not.
2. **Closed-issue citation grep.** Take the issue numbers from the table
   rows of `git show 2923cc3:Readme/RESOLVED_ISSUES.md` (pattern `^\|\s*(\d+)\s*\|`; print
   the count so "clean" cannot mean "never ran"). The pattern `#(\d+)`
   finds only numbers cited in passing. Grep `README.md` and this file's
   Current State / Open Issues / Next work sections for `(#N)`. Any hit
   is a stale citation; replace it with a positive description or a
   REVIEWER_GUIDE section reference. Hits inside session logs are history.
3. **Open Issues table drift.** Confirm `HANDOFF.md`'s Open
   Issues table matches `README.md`'s Known Issues table (same numbers,
   same priorities). They live in two files and drift silently.
4. **Handoff-claim spot check.** Pick one Known Issue you plan to
   touch. Before starting, grep the affected source file for the
   claim's specific string (e.g. `SOURCE QUOTE CHECK`, `_number_in_text`).
   If the string isn't there, the claim is stale — verify before acting.

Session 25 caught four doc-lag items (test count; #12 never migrated
from S24 handoff to RESOLVED_ISSUES; #15 miscategorised as a bug;
"decimal separator" claim contradicted by `_number_in_text`). Session
26 caught three more at close: README cited closed #50 in parentheses
(missed by S25's grep), #66 was closed in S25 but never added to
RESOLVED_ISSUES (README still cited it in parentheses), and the "cheapest first:
temperature=0" item had sat for three sessions without anyone grepping
the call site, where the vision call was at 0.1. This checklist exists
so those catches happen at session open, not mid-work.

---

## Current State (for Session 55; as of Session 54, 2027-01-01)

| Component      | Status |
|----------------|--------|
| Tests | 2913 passed, 10 deselected (Session 54: test_s54_ocr_medication.py 18, test_s54_qwen_links.py 3) |
| Branch | PR #183: main = 3110178. Before it: PR #182 ec0b9c7, PR #180 90dc45a, PR #179 c0c6a74, PR #178 48c3bec, PR #177 0a49550 |
| CI | main green at ec0b9c7 (PR #182, CI #836) and 3110178 (PR #183); branch runs: ffdb7f3 (PR #182, 2910), af033e4 (PR #183, 2913). Earlier: PR #9: green (2 of 2) at every Session 41 commit checked and at 545af00, 678fadc, 265fe63 and fc3e79e and b56845d and 569fbb8 and b0cd52a, 86d9a9c, 38ea78a (Session 42), 9b5bc25, e6eb7f6, 359d307, 111178c, cc09801, 1f871ab, d318293, 48a306d, 77c0a4f, 62f3fc5, 6f10383, f38c39b, a573c99, 3055352, 6a84f95, 84e8a6b, 431b9cc, d60aa4a, f7fb082, 6d8fd1b, 4e6ec48, c76dc0e, b9b7204, 87f753e, da71fd5, 932b2f1, 8ed5b11, 40e0fce, 769c51b, 2868e90, 8dc7213, fdc59f7, 3c8c4fb, ad97ab8 (Sessions 43-46; 4487f13 failed CI and was reverted by 3055352). Earlier red at 6d61ed2 (CI .env default reached the SR provider check; fixed via ns.provider_explicit). main: green at d5cdb05 (PR #9, 44147187803), 109d971 (44147671111), 34f710f (PR #10, 44200691154), 8ecbdda (PR #11, 44207187118), b0061b8 (PR #12, 44217821419); earlier aa929ec (PR #8, 1282 passed, 10 deselected, both jobs). Runs only on push to main and PRs to main (ci.yml lines 4-7) |
| Version | 3.0.0 (bumped Session 50 from 2.8.1 at the user's request: OCR -> Finance PR #94-#95, the OCR menu tweaks, and the author's signature 'Dr. Keith KW CHAN' + https://kw75.github.io/Credential/ (link in magenta) in the banners. Tag v3.0.0 on 3e32b98 (PR #96 merge); GitHub release 'v3.0.0 (Session 50)', Latest, published 2026-11-27 by D:\publish_v300.py after main showed VERSION 3.0.0. The user wrote '3.0'; 3.0.0 is the three-part form every version place uses. 2.8.1: tag v2.8.1 on 859834a, release 'v2.8.1 (Session 50)'.) |
| SR docs | Readme/readme_sr_pipeline.txt = how the SR pipeline works and why (Appendix A worked example); no how-to. How-to = Readme/flashcard-help.html. study_overrides.yaml format = REVIEWER_GUIDE section 5; control-type subgroups = 5.2. docs/sr/REVIEWER_GUIDE.md = what reviewers check by hand (sections 2.2, 3.1, 3.5, 5, 6 are cited by code/tests/README, keep them; 2.2 item 5 covers the quote gate). Readme/RESOLVED_ISSUES.md and HANDOFF_archive_pre_S19.md removed in Session 41 (739b2ce): read with `git show 2923cc3:Readme/<name>`; local copy D:\AI_kcMedicalResearch_backups\2026-11-14\Readme\ |
| Deploy | None: CLI only, local first. Render deleted 2026-10-27. UptimeRobot monitor for the old URL: not confirmed paused/deleted (user, outside the repo; item 19) |
| Writing mode | one-pass (write + edit + review in one call); tracks Topic 800 / Article 3,500 / Report 500 / Synopsis 1,500; tested on gemma4:e4b; terminal menus only |
| OCR mode | `--mode ocr`, launcher menu 8. PDF / image / .txt / .docx; .doc refused. Ollama by default (vision model qwen3-vl:30b-a3b-instruct since Session 48; not pulled -> warning, gemma4:e4b); Qwen / OpenAI only behind the cloud gate. Broken-font PDFs: text layer with [?], AI fills symbols only, document-wide vote per font code. Several files (menu 8, Session 48): 1 Papers = own record + SUMMARY per file (header = file name); 2 Synopsis = one record each + one SYNOPSIS of all (Enter) |
| Appraisal | Menu 3. The app calculates the GRADE level (grade_calc.py, called in run_appraisal after _strip_fences): RCT High, observational Low, other designs not calculated; downgrades only (an upgrade -> 'GRADE not calculated'); a plain 'Downgrade' takes its size from the GRADE Steps line. The app line goes first in the GRADE section; on a mismatch it flags the model's level and adds a note under the Evidence Quality Statement; console prints [GRADE]. Live run 20261201_125445 passed. Known Issue 70 closed Session 53 cont. 32. Limitation: gemma4:e4b may still invent small risk-of-bias details; the reviewer checks them against the PDF. |
| SR pipeline | On main since PR #9 (Session 47; branch v2.11-sr-local merged and deleted): providers ollama (default) / qwen / openai; Anthropic, Groq, DeepSeek refused. Screening, extraction and RoB2 all run on Ollama; no local vision model -> cloud offer only after a typed "y". SR default model: qwen3-vl:30b-a3b-instruct (ollama_models.SR_VISION_MODEL, 86d9a9c) when pulled, even over OLLAMA_MODEL; else OLLAMA_MODEL / gemma4:e4b plus a too-small warning. Use -instruct vision tags only (qwen3-vl:30b thinking ignores think=false). Runs end to end on gemma4:e4b (N=3, OLLAMA_TEMPERATURE 0.3, OLLAMA_CONTEXT 64000, ~24 min, no OOM) but NOT accurate enough: AI alone 0 of 4 fully correct on gemma4:e4b; 1 of 4 on qwen3-vl:30b-a3b-instruct (F13, 20261116_080329), same as qwen3-vl-plus 1 of 4. Gates that keep bad sets out of the pool: table_shift, no_majority, mixed_runs, quote_not_found (live-proven in 20261114_224231, code a1f0f12); too_few_runs live-proven in 20261115_213016 (Lami, 1 of 3 runs usable); a reviewer override of all four means/SDs clears quote_not_found live (Karlsson, same run, pooled). Unit-tested only: the missing / unchecked-quote part of quote_not_found (422dc65) (see item 5). The number gate number_not_in_quote (265fe63) is live-proven in 20261116_080329 (Lami). Each run writes reports/sr/<run_id>/run.log. |
| Providers | Ollama (default, local, never falls back to cloud; model = OLLAMA_MODEL in .env, else gemma4:e4b; host = OLLAMA_HOST, OLLAMA_URL no longer read) / DeepSeek / Qwen / OpenAI / Anthropic / Groq. Ollama vision is still one flag for the whole provider (providers.py line 77; item 9c). Anthropic and Gemini geo-restricted on the dev machine |

Issue numbers below match `README.md` > Known Issues.

---

## Open Issues

| #  | Issue | Priority | What to do |
|----|-------|----------|------------|
| 2  | WeasyPrint not installed; PDF report falls back to HTML | Medium | |
| 3  | Anthropic and Gemini geo-restricted from dev machine | Low | VPN or skip. Blocks the planned Anthropic -> Gemini switch. |

---

## Next work (start here)

Updated at Session 43 start (2026-11-16) from the Session 42 close.
Done items are removed; the Session 39-41 logs keep the evidence. This
list is the only place to tick items off. Old item numbers in brackets
for tracing. Line numbers checked by grep at 422dc65.

SR local-first: blockers before PR #9 can leave draft
1. Accuracy route (old 12g): DECIDED Session 42 = b) a larger local vision
   model. gemma4:e4b reads wrong values even when all 3 runs agree
   (Karlsson, run 20261114_202253). 1a) In the app, colleagues choose their
   own vision model. DONE: Setup -> 2 Local AI shows the vision models and
   whether a pulled model can read images; SR and OCR share one vision
   picker (decision A; see Session 42 log). 1b) Reference run on a machine
   with more VRAM: same 5 PDFs and PICO, empty overrides, N=3,
   OLLAMA_TEMPERATURE 0.3, scored with sr_score_run.py. Proposed pass mark
   (agree before the run): AI alone >= 1 of 4 fully correct, 0 wrong AND
   pooled, screening 5 INCLUDE, no OOM. Not chosen: a) qwen extraction
   behind the cloud gate; c) reviewer values for every study.
   F13 (Session 42, run 20261116_080329, CPU, qwen3-vl:30b-a3b-instruct =
   SR default since 86d9a9c): 1 of 4 fully correct (Karlsson), 0 wrong AND
   pooled, 5 INCLUDE, no OOM = pass (agreed tier); default kept. Same as
   cloud qwen3-vl-plus (1 of 4). Open (user decides): repeat on a machine
   with more VRAM (speed; ~76 min on CPU), or close 1b. Reviewer values
   stay required before pooling (F13 e).
2. Reviewer-override proof: read the Karlsson PDF (S1877886015000567), enter
   all four means/SDs (truth 3.88 / 1.05 / 3.67 / 0.75) in
   input/sr/study_overrides.yaml with a source-page note, and confirm on a
   live run that the gate clears and Karlsson pools with those values. Three
   of four overridden must still be held out.
   DONE Session 42: Karlsson entry re-checked in the PDF (Table 2 p6) and
   applied in live run 20261115_213016: all four means/SDs overridden,
   quote_not_found cleared, Karlsson pooled. The entry stays in reference/;
   input/sr/study_overrides.yaml stays an empty template (a test enforces it).
3. Gate on "number not in its own source quote": Ang's control mean -8.9 /
   SD 25.3 are not in their own (verbatim-found) quote, and only table_shift
   kept Ang out. Make that warning a gate marker too. Test-first.
   DONE Session 42: number gate (token number_not_in_quote). A page-image
   study whose mean/SD is not in its own source quote stays out of the
   pool until all four means/SDs are overridden in study_overrides.yaml.
   Live 20261115_213016: not exercised - Ang had no quote warning this
   time (held back by no_majority/table_shift instead).
4. Empty-text gap: read get_paper_text
   (SOURCE_CODE/pipelines/sr/src/utils/paper_text.py line 101; called from
   pipelines/sr/main.py line 586) and find how often paper_text is empty.
   Unchecked quotes now hit the gate, but frequent empty text would hold
   out every page-image study.
5. Live rerun on the reference set to confirm in run.log: small bugs a-c
   (usable runs count only runs with numbers; [OUTCOME/TIMEPOINT] printed
   once; "Skip study: <author> (<year>)"), the too_few_runs flag, and the
   missing / unchecked quote gate (3c36570, 422dc65).
   Live so far (Session 42): too_few_runs (Lami, 20261115_213016);
   Skip study lines naming the study, and the number gate (Lami), in F13
   20261116_080329. Not yet confirmed in run.log: bug a (usable runs count
   only runs with numbers), bug b ([OUTCOME/TIMEPOINT] printed once), and
   the missing / unchecked-quote branch of quote_not_found.
6. Wording. Done in b56845d: too_few_runs has its own reason
   (audit_logger.TOO_FEW_RUNS_REASON, "too few usable runs"). Open (grep
   first): the [AGREEMENT] header "= the runs read different table cells"
   may still be wrong for too_few_runs; the machine skip_reason still says
   "source quote not found" for missing / unchecked quotes; F13 (a): the
   [SENSITIVITY] text says the runs disagreed also for studies held only by
   the quote gate (Jensen, Karlsson) - name the real reason.
   DONE Session 43 (F13 a): [SENSITIVITY] names each study with its own
   reason in brackets (main._review_labels; review rows carry
   review_reason, dropped before pooling). tests/test_sr_sensitivity_reasons.py (6).
   [AGREEMENT] header point closed: 'read different table cells' is no
   longer printed (only a comment, data_extractor.py line 53). Still open:
   missing / unchecked quotes share the 'source quote not found' reason.
   DONE Session 43: own wording per case (audit_logger QUOTE_MISSING_REASON,
   QUOTE_UNCHECKED_REASON; token stays quote_not_found, cleared the same
   way); report sentences and [SENSITIVITY] labels 'no quote' / 'quote not
   checked'. tests/test_sr_quote_reasons.py (9). Item 6 closed.
7. [SAMPLING] logs seed=42 but call_ollama_provider sends no seed: send it,
   or log "seed: not sent" on Ollama.
8. RoB2 on gemma: labels still contradict justifications (randomisation
   High in 4 of 5 while describing adequate methods; overall High for all 5
   via Domain 4 either way). Add a label-vs-justification check, or run
   RoB2 on qwen (goes with item 1).
   F13 (d), qwen3-vl:30b-a3b-instruct: overall High for all 5 by the domain
   rule, incl. two the model rated Low (column overall_model). The rule
   (any High domain -> High; apply_rob2_overall) follows the RoB 2
   algorithm. Open question: Domain 4 = High for self-reported pain when
   participants know their arm. Reviewer decision, not a bug; record it.
   DONE Session 43 (decision 8c): label and overall rule unchanged; the
   HTML report marks each judged D4 cell 'reviewer to confirm' with a note
   under the RoB table; REVIEWER_GUIDE 3.6 (Confirm Domain 4) and 7
   (reviewer fills in the D4 judgement). tests/test_sr_rob2_d4_reviewer.py (7).
   Still open from item 8: labels vs justifications on gemma (D1).
   D4 DECIDED Session 48 (reviewer, option A): D4 stays High for
   self-reported pain when participants know their arm (4.3 Yes, 4.4 Yes,
   4.5 Probably yes; rob2_tool.py prompt lines 42-48). No code change;
   'reviewer to confirm' D4 badge kept for future reviews. Changes no
   pooled number; Some concerns would also give no Low overall (k = 0).
9. Item 12 leftovers: c) SOURCE_CODE/providers.py line 77 still sets
   "ollama": {"vision": False, ...} for the whole provider; decide per model
   (ollama_models.model_capabilities). d) record whether OLLAMA_CONTEXT
   32768 fits 5 page images (reference runs used 64000). (f done Session 42:
   'qwen-vl-plus' appears only in comments, data_extractor.py line 28 and
   model_default.py line 3.)
10. Cleanup commit (dead code, lines at 422dc65):
    data_extractor._extract_anthropic (data_extractor.py line 2258);
    the Stage 1 anthropic upload (pipelines/sr/main.py line 550);
    RelevanceScreener.__init__ defaults model="claude-opus-4-7",
    provider="anthropic" (relevance_screener.py lines 88-89) and always
    builds an Anthropic client; the DeepSeek "Continue anyway?" block in
    run_sr_launcher (SOURCE_CODE/main.py lines 1514-1538; still lists
    anthropic at 1525). Grep again before editing.
    Session 43: 20 tracked files had no final newline (guarded edits stop on
    them); fixed, and tests/test_final_newline.py keeps it so (Readme/evidence/
    excluded). Cause: PowerShell here-strings drop the last newline - write
    files with WriteAllText(path, $t + "`n", ...).

SR - report
11. 11e (needs a run with at least 2 pooled studies): check the [SUBGROUP]
    lines, the report section, and the two-panel forest_plot_subgroups.png.
    Expected on 20261112_222233 data: top k=4 with overall diamond; bottom
    Lami only ("1 study - not pooled"), other three grey. The two-panel
    figure has only been checked against test data. Also confirm the
    Karlsson and McCrae timepoints are posttreatment.

21. F13 (b): [PLAUSIBILITY] prints |SMD|=-8.575; print the absolute value
    (8.575) inside the bars. Grep [PLAUSIBILITY] for the call site. Test-first.
    DONE Session 43: main._check_plausibility prints abs(est); the check
    already used abs(est), so only the text was wrong (console, Stage-4
    summary, plausibility_flag column). tests/test_sr_plausibility_abs.py (4).
22. F13 (c): author labels mixed ("Dennis C. Ang", "B. Karlsson", "Jensen"):
    pdf_auto gives a surname, the model a full name. Decide one display form
    (surname only?); sr_score_run already matches by surname.
    DONE Session 43 (decision 22a: surname only): _mirror_study_metadata
    shortens first_author with study_overrides._first_author_from_string;
    full name in study_metadata first_author_full; logged as [AUTHOR].
    Helper now keeps particles in given-first names (Anna van der Berg ->
    van der Berg; Le Wang stays Wang). tests/test_sr_author_surname.py (8).
(21 and 22 added Session 43; numbered after 20 so old numbers stay stable.)

SR - extraction checks
12. F8 arm-label check (old 8): needs the full arm list.

SR - carried
13. Baseline SR run on qwen3-vl-plus checked against the PDFs; rerun the
    nondet probe before REVIEWER_GUIDE section 6 claims anything about it.
14. paper_text cache: PDF hash so a replaced PDF with the same name does not
    reuse stale text; "[?] left: N" per paper; run-1 vs run-2 comparison.
    Tesseract-missing behaviour in relevance_screener.py.
    HybridTableExtractor (built only by tests): wire in or remove.
    Text-based screening/RoB2 for CBT-women and zsy234 UNVERIFIED.
15. Session 28 priorities: vote outcome_selected / timepoint_selected;
    Ang outcome change S26 -> S27 (evidence in commit b847c55); decoder
    !-for-space gap (low).

OCR
16. One-file run without SUMMARY; Tesseract as second reader for [?] left;
    leftovers: "decrease of -10.2" double negative, nested bullets in
    SUMMARY .docx, "AI answers for refused lines" message, LaTeX in fill
    answers before _accept.

Writing
17. Read input through the OCR reader so .docx tables reach the AI; a read
    error must be a [SKIP] message; `--report` path and `list_input_names`
    still skip .doc silently. Dead read: pipelines/writing/writing.py line 88
    returns SOURCE_CODE/docs/modes/writing.md/<track>, which does not exist
    (found Session 41, not fixed).

Appraisal
23. GRADE final level calculated by the app, not the model (Known Issue #70). Run 062734
    gave three downgrades from High = Moderate; three prompt-only fixes failed (cont. 29).
    Plan (test-first; read appraisal.py first and find where _clean_latex /
    _strip_fences run on the model's answer):
    a) Parse the five domains from the GRADE section (risk of bias,
       inconsistency, indirectness, imprecision, publication bias), each
       "no downgrade" / "downgrade 1" / "downgrade 2".
    b) Final level = start minus total downgrades, floored at Very Low
       (High > Moderate > Low > Very Low).
    c) The app's level is the one shown. If the model's level differs, show
       both and flag it ("Model wrote Moderate; the steps give Very Low").
       Never fix it silently.
    d) If any domain cannot be parsed: print "GRADE not calculated: <domain>
       unreadable" and keep the model's text marked unchecked. No default
       (lesson: a silent wrong answer is worse than a crash).
    Decide before coding (clinician):
    - Starting level by design: RCT = High; cohort / case-control /
      cross-sectional = Low (standard GRADE)? Systematic review (AMSTAR 2)?
    - Upgrades (large effect, dose-response, confounding) allowed, or
      downgrades only? (The guide mentions none today.)
    - Guide asks for one fixed line per domain, so parsing is reliable?
    Tests: Ang shape (3 downgrades from High -> Very Low, model's Moderate
    flagged); floor (5 downgrades -> Very Low); unparseable domain -> "not
    calculated"; observational start at Low (once decided).
    Live check: Ang rerun shows Very Low and the mismatch flag.
    DONE Session 53 (cont. 30): grade_calc.py fixed on the real report and wired
    into run_appraisal; guide asks for downgrade 1 / downgrade 2 (cont. 30 entry).
    Still open: e) live Ang rerun on gemma4:e4b (expect Very Low + mismatch flag,
    or no flag if the model now gets it right); f) upgrades -> 'not calculated'
    (scoring-criteria.md allows them for observational studies; decide whether
    the app supports them); g) the Evidence Quality Statement and plain-language
    summary can still state the model's level (the app line flags, not rewrites).
    CLOSED Session 53 (cont. 32), Known Issue 70 closed: e) live run 125445
    passed; g) app note under the Evidence Quality Statement on a mismatch;
    h) guide: a surrogate outcome alone = downgrade 1 (cont. 28 decision; run
    125445 chose 2). Kept as limitations, not bugs: f) upgrades -> 'GRADE not
    calculated' (safe); i) gemma4:e4b still invents small risk-of-bias details
    (run 125445: dropouts 'one from each group', 'one rescheduled'); the
    reviewer checks them against the PDF (DISCLOSURE).

Other
18. Menu 7 Data Analysis: design questions first.
19. Outside the repo: confirm the UptimeRobot monitor for the old Render
    URL is paused or deleted (user).
20. Done (Session 47): branch v2.10-sr-screening (merged in PR #8) deleted
    on GitHub and locally, together with v2.11-sr-local (PR #9).

---

## Session 27 Summary

Three commits, all CI green: `6813b12` (docs — close #67, open #68/#69),
`3a9081b` (#68 fix + test), `28e616e` (#69 fix + tests). 565 → 569 tests.
Three issues resolved.

- **#67 closed: Ang 2010 verified.** Two post-handoff corpus runs
  (`20260829_122447` with Lami override, `20260829_124847` without)
  showed Ang unanimous across N=3 on `-20.2 (23.9)` CBT vs `-14.9
  (16.4)` UC, `nondet_flag=[]`, `outcome_selected="Pain rating at NFR
  threshold"`, `timepoint_selected="week 6"`. Reviewer opened PDF and
  confirmed values against the paper's NFR pain rating change score
  table at week 6. No `study_overrides.yaml` entry needed — the
  extractor is now stable on this paper and picks a valid outcome. The
  S26 handoff's "table_shift on FIQ Table 2, 5-vs-6-of-12" framing
  described an older pipeline state; something between S26 and S27
  changed Ang's outcome selection without documentation. Not
  investigated further because current behaviour is stable and
  correct; if Ang starts flapping again, the S26 runs in commit b847c55
  (Readme/evidence/s26_issue11/, removed in Session 48) are the reference
  for the earlier behaviour.

- **#68 closed: Unicode minus / dash matcher gap.** The `-20.2` extracted
  value did not match `−20.2` (U+2212) in its source quote, firing the
  source-quote tripwire falsely on both arms of Ang in both S27 runs.
  Fix: `_number_in_text` translates U+2212, U+2013, U+2014, U+FE63,
  U+FF0D to ASCII `-` on both value and haystack before comparing.
  Pinned by `test_number_in_text_unicode_minus_matches_ascii_minus`
  with en/em-dash variants and a negative case. Same class of bug as
  the "decimal separator" gap the S25 lesson thought was fully closed
  — one flavour was, sign characters weren't. Left the S25 lesson as
  written; the shape is the point.

- **#69 closed: text-fallback drops surface in Stage 4.** Lami's run-2
  (`20260829_124847`, no override) had usable means/SDs from
  text_fallback but empty per-arm Ns; the effect-size loop raised
  "insufficient mean/SD/N", `logger.warning("Skip study: ...")` fired
  once mid-run, Lami dropped from the pooled estimate, and no
  Stage-4 summary line named it. New `[SKIP]` block in
  `_log_stage4_summary` separates missing-per-arm-N drops (the
  Lami-shaped failure typical of text_fallback) from other skip
  reasons and points the reviewer at `study_overrides.yaml`. Three
  tests: the Lami case, a clean run prints `0 of N`, and mixed
  reasons don't conflate. Automated N-recovery is deliberately out
  of scope: text_fallback returns means/SDs from one timepoint's
  source quote but the paper often reports Ns at multiple timepoints
  (Lami: 28/36 post vs 34/41 baseline), and a silent wrong N is
  worse than a missing one — see the durable lesson.

- **Two findings recorded in passing, not fixed.** McCrae's SDs came
  back as `None` on one of three vision runs in `20260829_124847`
  (unanimous in `20260829_122447` earlier the same day); the N=3 vote
  correctly recovered 2.36 / 2.27 from the other two and flagged
  `sd_intervention:majority`, `sd_control:majority`. This is the
  first post-#11-close real-run instance where the model returned
  `None` and the vote absorbed it — the mitigation works on live
  inputs, not just fixtures. The S25/#66 Stage-4 "cheapest first
  temperature=0" carryover is no longer relevant (closed in S26); the
  `.venv` housekeeping item from S26 was not re-verified this session.

## Session 28 Summary

Local-model recommendation changed from llama3.2 to qwen2.5:14b-instruct
(config only, no pipeline logic change). Reason: llama3.2 (3B) was too weak
for code generation - the coding Builder's Reviewer/Tester loop never
converged. qwen2.5:14b is strong on synopsis/appraisal prose (the
confidentiality-critical local use) and adequate for demo code.
qwen2.5:7b-instruct offered as the low-resource fallback.

- `.env.example`: OLLAMA_MODEL uncommented and set to qwen2.5:14b-instruct.
  Added confidentiality note on EMBEDDING_PROVIDER (keep = ollama; openai
  sends document chunks out). Added MAXITER_WARNING note for demo code.
- README: Step 2 Option A and Providers table updated to qwen2.5.
- `call_ollama_provider` (providers.py): friendlier errors - 404 now prints
  "run: ollama pull <model>"; connection-refused now says "make sure Ollama
  is running". [APPLY + add test pinning the 404->pull-message mapping;
  existing tests may assert the old "HTTP error 404" string - run suite.]
  CLOSED (Session 35): test_providers.py::test_ollama_404_tells_user_to_pull_model
  and tests/test_ollama_missing_model.py.

Verified by code review only: confirmed coding pipeline honours OLLAMA_MODEL
(coding.py uses an injected call_llm_fn, no hard-coded model); confirmed
Ollama never falls back to cloud (LOCAL_ONLY_PROVIDERS in providers.py);
confirmed DASHSCOPE_ANTHROPIC_URL / DASHSCOPE_OPENAI_URL are dead config
(unused in providers.py, main.py, streaming.py). NOT yet verified on real
hardware: a 14B pull and a demo run converging. Do before rollout.


## Session 28 priorities (history; the open ones are listed in "Next work")

1. **Vote `outcome_selected` / `timepoint_selected`.** Carryover from
   S26 priority 3 and now more urgent: today's Ang stability could be
   the extractor consistently picking the same *non-primary* outcome
   across runs, and the vote would not surface that. A normalised-label
   vote on these fields (like the group labels) with `majority` /
   `no_majority` flags would catch a run that silently switched
   outcomes. Sketch in S27's chat: normalise wording (strip
   punctuation, lowercase, whitespace), pick source string from a run
   whose normalised value matches the winner, add to
   `nondet_flag_to_cell` vocabulary. Test cases: cosmetic-only jitter
   ("FIQ pain rating" vs "FIQ pain score") is `majority` not
   MANDATORY; a real timepoint shift (week 6 vs week 12) is worth
   surfacing; three-way disagreement is `no_majority`.

2. **Investigate Ang's outcome-selection change between S26 and S27.**
   S26 evidence (in commit b847c55; folder removed S48) should show what Ang
   returned on those N=3 runs; S27 CSVs show `outcome_selected="Pain
   rating at NFR threshold"` unanimous. If S26's evidence shows FIQ,
   something changed (prompt, page selection, model behaviour) with
   no changelog entry. Worth understanding before priority 1 above,
   because whatever moved once can move again.

3. **Decoder `!`-for-space gap, low.** Unchanged from S26.

## Housekeeping (low priority, carry until done)

- Add `run_*.log` to `.gitignore` (two untracked from Session 24) and
  delete `input\s24_mccrae\` when done with it.
- Confirm `.venv\Scripts\` Python is the one resolving (a system Python
  was once seen behind a `(.venv)` prompt in S26; not re-verified in S27).
- Delete stale `%TEMP%\ai_km_run_*.bat` on any machine that ran the
  pre-v2.4.7 UI launcher (keys already rotated).
- Commit-message files: write them from an editor (UTF-8, no BOM).
  PowerShell `Out-File` adds a BOM to the subject line.

---

## Durable Lessons

- **Verify the artifact, not the summary.** Twelve documented instances
  now (Session 25 added the `main.py` ambiguity below and the "decimal
  separator differences" claim in REVIEWER_GUIDE that was already
  handled in `_number_in_text`). Session 24 added three in one file:
  a CI hash one commit stale, a cosmetic glitch that no longer
  existed, and a grep string that never existed — plus the branch
  count itself. Previously eight (Session 23 had added the phantom
  "Anthropic skips group/timepoint" claim that had been restated
  across at least two handoffs without being checked against
  `_coerce_extraction_result`). Before treating a Known Issue as
  work, read the current source of the affected file. Before citing
  a number from a prior handoff, confirm it appears in an audit CSV.
  This applies to your own outputs mid-session too.

- **When a handoff says "in main.py", verify which `main.py`.** The
  #66 item said "the four Stage-4 summary lines in main.py". The repo
  has two: the top-level CLI dispatcher (`SOURCE_CODE/main.py`) and
  the SR sub-pipeline (`SOURCE_CODE/pipelines/sr/main.py`). The
  Stage-4 code was in the latter; grepping the former for
  `SOURCE QUOTE CHECK` returned nothing. Filenames alone are not
  unique identifiers in this repo — always confirm which file a
  claim points to before starting work.

- **A silent wrong answer is worse than a crash.** Clean-looking CSV
  rows have carried wrong numbers (zsy234 g=-2.36; Ang -8.9).
  Plausibility is not evidence. Bind verification to the numbers
  (source quotes), not the labels.

- **Identical byte counts across different inputs mean a saturated cap.**

- **A fallback chain that ignores WHY a provider was chosen will violate
  the reason it was chosen.** Ollama is local-only for confidentiality;
  `LOCAL_ONLY_PROVIDERS` must never fall back. Do not undo.

- **Displayed claims that nothing re-verifies decay silently.** Parse
  version/test counts from source at display time, or do not display
  them. This applies to prose too: `REVIEWER_GUIDE.md` §2.2 described
  the source-quote tripwire as four branches when the extractor
  actually fires on five (branch 4 carrying three mutually exclusive
  sub-checks), because branches were added after the doc was last
  touched and nothing forced the doc to stay in sync. Same file, same
  session (S25): §6 listed "decimal separator differences" as a
  matcher gap that was closed in `_number_in_text` long enough ago
  that no one remembered. If a doc claims a specific count, list, or
  limitation, either derive it from source or accept that it will rot.
  (Session 24: HANDOFF said "six" while the S23 summary above said
  "five" — the same document contradicted itself one screen apart.)

- **A "confirm it works" item must name a test case that can reach the
  code.** #12 sat as High for three sessions with an instruction (run
  McCrae) that could not exercise the branch, and a grep string that
  did not exist. Before carrying a confirmation item, check: which
  input reaches this code path, and what exact line does it emit?

- **The help text is a claim too.** `--model` promised "provider's
  configured model" for as long as the flag existed; nothing delivered
  it. Handoffs said Qwen was the SR provider; the CLI had never
  completed a Qwen run.

- **A tripwire that only writes its key on failure makes "checked and
  clean" indistinguishable from "never ran".** Always set the key;
  print the zero. Corollary (S25/#66): a "clean" branch that asserts
  a positive property ("every extracted value was bound to a verbatim
  source quote") on an all-empty run does the same damage in the
  opposite direction — the assertion has no evidence behind it. The
  denominator has to say whether the zero means "checked and clean"
  or "nothing was there to check".

- **Pin the property a test exists to protect (sign, presence,
  ordering), not a specific number** — unless that number is itself
  the reviewer-verified artifact.

- **A regression fixture pins a known failure signature, not the
  failure rate.** Do not conflate "the shape is pinned" with "the
  paper extracts reliably". The fixtures only guarantee that a known
  good shape won't be falsely rejected and a known bad shape will
  still be caught; the S26 `nondet_flag` vote is what measures the
  rate on each run. The model's non-determinism itself is unchanged.

- **Measure a mitigation before carrying it.** "Try temperature=0 /
  seed" sat in the handoff for three sessions as the cheap fix for
  #11. Thirty calls showed the seed was ignored and `t=0` changed
  nothing. The vision call had also been at 0.1 the whole time — a
  fact that checklist item 4 (grep the call site) would have found in
  S24. A mitigation that has never been run is a hypothesis, and a
  hypothesis carried across sessions starts to read as a plan.

- **A majority is not evidence when the alternatives are structured.**
  Ang's two readings are the same numbers with the arms shifted; a
  2-of-3 vote picks either depending on the draw (5 vs 6 of 12). Tag
  the shape (`table_shift`) and treat it as a tie; do not trust the
  count. Corollary: a 3-of-4 field disagreement is NOT that shape —
  the 1-s2.0 paper jittered three fields by one digit with no shift,
  and a threshold rule would have false-positived it.

- **Overrides hide drift.** `MANUAL OVERRIDE` makes Lami read
  `unanimous`; the raw values in the override log line disagreed
  across runs. When a study is overridden, its `nondet_flag` describes
  the override, not the extractor. Read the log line.

- **A handoff describing a run's content is a snapshot, not an invariant.**
  S26 wrote "Ang shows table_shift on FIQ readings" as if it were a
  standing property; two S27 corpus runs on the same PDF showed
  unanimous N=3 on a different outcome entirely (NFR pain rating), no
  table_shift, and different competing readings than the S26 handoff
  named. Something changed between sessions with no changelog. A
  specific number, a specific flag, a specific competing value — none
  of these survive a code change; describe pipeline *behaviours* the
  reviewer must verify, not outputs from a run they can't reproduce.
  Bit us three times in one session (all three S27 issues turned out
  to be different problems than the S26 handoff described).

- **A patch delivered by prose across a session is fragile.** Mid-S27,
  #68's `_number_in_text` patch was written as "insert this at the top;
  the rest stays as it is." The user replaced through the `except`
  block cleanly and the tail — the entire matching logic — got
  deleted. Five previously-green tests failed. The problem is that
  "replace this region" and "keep everything else" are two
  instructions to a human diff editor and easy to conflate. Rule:
  when handing a code change across the session boundary, deliver the
  whole function, top to bottom, not a fragment plus a rule about
  what to keep.

---

- **A lookup default is a routing decision.** `dict.get(provider,
  urls["deepseek"])` looks like defensive coding, but it sends data to a
  company the user never chose. When the value decides where data goes,
  an unknown key must raise an error, not fall back. Found in SR screening
  (S29); safe only because a different file happened to call it correctly.


Durable Lessons last added: Session 29 (2026-10-22).
---

## Session - 2026-09-02 - macOS install (Issue #19) RESOLVED

Tested the macOS launchers on real hardware (Intel, macOS 11.7.11).

Root cause of #19 (chain):
- Launcher picked the first python.org/system python3.11 on PATH; on the
  test Mac only Anaconda's 3.11 existed. Anaconda's build reports platform
  tag macosx_10_9, below the floor of modern pyarrow wheels -> pip source
  build -> "can't find Rust compiler".
- pyarrow is pulled in by BOTH chromadb (requirements-base) and
  streamlit (unpinned). Even the pinned render file (streamlit 1.38.0)
  triggered a source build because the interpreter's 10.9 tag rejected the
  newer pyarrow wheel.
- MACOSX_DEPLOYMENT_TARGET was empty - the 10.9 tag came from the python.org
  3.11.9 build itself, not an env var.

Fix (generic, all Macs):
- Standardize on python.org 3.11.9 universal2 (Intel + Apple Silicon).
- New requirements-local.txt: fully pinned, pyarrow==12.0.1 (has prebuilt
  cp311 wheels for macosx_10_14_x86_64 AND macosx_11_0_arm64), chromadb==0.5.23.
  Not fully pinned: packaging/pygments floated (Session 34).
  Installs with no Rust build.
- chromadb is a HARD dependency: utils/rag.py imports it at module top level;
  main.py imports the appraisal pipeline unconditionally -> app crashes on
  ModuleNotFoundError without it. (The requirements.txt comment claiming OCR/RAG
  degrade gracefully is wrong for chromadb - fix or note this.)

Launcher changes (all four scripts, v2.4.13):
- Reject conda/anaconda pythons; require genuine 3.11.
- If none found, print friendly "install Python 3.11" message + link, then
  stop (no hang).
- Install from requirements-local.txt, drop --quiet, add "screen may look
  frozen" reassurance line.
- macOS: build .venv from the python.org framework path; run via `bash`.

Verified: launcher -> menu -> Coding pipeline ran end to end, wrote output
and reports, returned to menu. (ollama "Connection refused" is expected -
Ollama not running; app fell back and completed, so plumbing is proven.)

Setup is now documented as two steps: (1) install app, (2) choose AI engine
(Ollama OR cloud API key).

Resolved this session:
- Ollama models (offline route):
  - Chat: app auto-detects the largest pulled model; falls back to "llama3.2"
    (providers.py:211). OLLAMA_MODEL in .env overrides.
    Superseded (Session 33 commit 4): model = OLLAMA_MODEL in .env, else
    gemma4:e4b; no auto-detection.
  - Embeddings (RAG - appraisal/SR pipelines): defaults to "nomic-embed-text"
    (main.py:261, rag.py:30). EMBEDDING_MODEL in .env overrides.
  - README Step 2 tells colleagues to pull BOTH:
        ollama pull llama3.2
        ollama pull nomic-embed-text

Open follow-ups:
- Verify requirements-local.txt on Apple Silicon ...
- Consider wrapping `import chromadb` in try/except ...
- #28 Docker still unverified.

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
- main.py SR route uses raw `OLLAMA_MODEL`, not `_resolve_ollama_model()`.
- An Ollama SR run screens locally, then fails at extraction (no vision).
  It should stop at the start, like the DeepSeek warning.
- main.call_ai swallows streaming errors (`except Exception: pass`), so an
  Ollama failure waits through two timeouts. Revisit with time limits.
- RelevanceScreener defaults to provider="anthropic",
  model="claude-opus-4-7"; rct_search and main.py functions default to
  provider="deepseek".

- Local-first default: `providers.py` falls back to
  `CODE_DEFAULT_PROVIDER = "ollama"` when .env sets no DEFAULT_PROVIDER
  (or a blank one); README and .env.example now say
  `DEFAULT_PROVIDER=ollama`. Eight tests that compared the provider to
  the word "deepseek" now compare to `main.DEFAULT_PROVIDER`, so they pass
  whatever a machine's .env says (they passed before only because CI and
  the dev .env both set deepseek). New tests: the code default must be in
  LOCAL_ONLY_PROVIDERS; README and .env.example must match the code.
- Decided: Streamlit UI stays (option A). Only launcher menu item 8
  "Pipeline UI" is removed, swapped for OCR in update #5.
- Decided: cloud fallback stays (option B), but the cloud warning must
  list every provider the job may reach, built from FALLBACK_PROVIDERS.

Housekeeping added:
- CI uses `runs-on: ubuntu-latest`, moving to Ubuntu 26 from 2026-10-19.
  If "Install system dependencies" goes red with no code change, pin
  `ubuntu-24.04`.
- CI run shows 44 warnings that local runs don't (unpinned `>=` versions
  in requirements-base.txt). Not failing; look when convenient.
- main.py SR Anthropic warning cites "Known Issue #61", which is not in
  the Known Issues table; point it at REVIEWER_GUIDE.md section 6.
- Render UI provider dropdown starts on ollama (index=0) but Render has
  no Ollama; set a cloud default when running on Render.
- Cloud gate (v2.5 item 2 policy): `providers.provider_attempt_order()` is now the single source of fallback order and is used by `call_ai_with_fallback`. `main.data_destinations()` / `main.confirm_data_destinations()` list every external destination before a cloud job; `run_cli` refuses unless the user types y or passes `--confirm-cloud`; with no TTY and no flag, it refuses. SR lists only the chosen provider (no fallback chain). Search modes name PubMed / Europe PMC / DuckDuckGo even for local runs. New tests: tests/test_data_destinations.py (25). TestCliRouting tests now pass `--confirm-cloud`. Suite: 627 passed.

- UI cloud gate (commit 3): `ui/app.py` gets `_build_cli_cmd()` (one command for both launch paths; fixes dropped `--model` on Render and dropped `--sub` locally), `_cloud_destinations()` (via `main.data_destinations`, so UI and CLI cannot disagree), and a consent checkbox that disables Run until ticked. It passes `--confirm-cloud` only for cloud providers. The Render path uses `stdin=subprocess.DEVNULL`. If the destinations can't be worked out, cloud Run is disabled (fails closed). New tests: tests/test_ui_cloud_gate.py (24). Suite: 627 passed.
- Follow-ups (not urgent): Linux launcher `&& read` skips the pause when a job fails (the window closes before the error can be read); the Run success message says "new terminal window" even on Render; mojibake (`??`) in UI strings; `_is_cloud_environment()` treats `STREAMLIT_SERVER_PORT` as cloud; the UI has no Search sub-mode picker; 44 CI warnings; `rct_search.call_ai` returns a `[MOCK]` response on import failure; `.gitattributes` for CRLF.

# AI_kcMedicalResearch – v2.5 handoff (Session 29 close, 2026-10-22)

## How to work with me
- Windows, PowerShell, project root `D:\AI_kcMedicalResearch`. Every new window first:
  `cd D:\AI_kcMedicalResearch` then `.venv\Scripts\Activate.ps1` (prompt must show `(.venv)`).
- Give instructions ONE STEP AT A TIME. Read-only inspection before any edit. Test-first (failing tests, then code).
- Edit files in VS Code only, never PowerShell `Set-Content` etc. (BOM risk).
- Every change: `python scripts/check_no_bom.py` → `python -m pytest -m "not live" --tb=short -q` → update test count in README.md line 7 + HANDOFF.md → commit → push.
- If any check prints something unexpected, stop and paste it before committing.
- PowerShell: `Select-String` has no `-Recurse` (pipe from `Get-ChildItem`). CRLF→LF warnings are harmless.

## Product goal
Health professionals keep data confidential: local (Ollama) first. Cloud providers are optional, chosen per job,
with an explicit warning + consent. Local model choice exists so users can match the model to their hardware.

## Repo / branch state
- GitHub: https://github.com/KW75/AI_kcMedicalResearch ; Render (deploys from main): https://ai-kcmedicalresearch.onrender.com
- `main` at `d20cae8` (Ollama fallback default → OLLAMA_DEFAULT_MODEL = qwen2.5:14b-instruct). CI green, Render health ok.
- Working branch `v2.5-major-updates`; draft PR #1 "v2.5: local-first major updates": https://github.com/KW75/AI_kcMedicalResearch/pull/1
  (CI only runs on push to main / PRs into main.)
- Branch commits: `0640741` SR screener refuses unrouted providers (was sending text to DeepSeek) ·
  `8c7b97a` DEFAULT_PROVIDER falls back to ollama; tests independent of .env ·
  `7bbf1b4` CLI cloud gate ([y/N], `--confirm-cloud`, `provider_attempt_order`) ·
  `eb6661e` UI cloud gate (consent checkbox, `_build_cli_cmd`, stdin=DEVNULL on Render).
- Tests: 723 passed, 3 skipped, 11 deselected (local + CI). CI shows 44 warnings (not urgent).

## Open items to confirm first
1. DONE (Session 30): README test count corrected to 624 and committed together with this handoff block.
2. DONE (Session 30): browser check passed. ollama: no warning, Run enabled. deepseek: warning lists DeepSeek and Qwen (Alibaba), Run disabled until consent ticked.
3. Decide: merge PR #1 now (local-first work is complete) or keep it open until all 5 updates are done.

## Durable policies (decided)
- Ollama = code default (`providers.CODE_DEFAULT_PROVIDER`); never falls back to cloud (`LOCAL_ONLY_PROVIDERS`).
- Cloud only by explicit per-job choice. Warning lists every destination (chosen provider + FALLBACK_PROVIDERS backups,
  read at run time). Enter = cancel. With no keyboard and no `--confirm-cloud`, the job is refused. Consent is never saved.
- SR lists only the chosen provider (no fallback chain); SR needs vision (Qwen/OpenAI/Anthropic/Groq). Ollama/DeepSeek blocked.
- Search modes always send search terms to PubMed/Europe PMC (+DuckDuckGo for Search); the banner says so even for local runs.
- The UI reuses `main.data_destinations()` (one source of truth). If destinations can't be worked out, cloud Run is disabled (fails closed).
- Streamlit stays (option A): remove only launcher menu option 8 "Pipeline UI" (replaced by OCR, update #5). Keep `--ui` and Render.
- Lesson: a lookup default is a routing decision (`dict.get(provider, urls["deepseek"])` leaked data).

## Remaining v2.5 updates (suggested order)
1. **#1 Ollama model picker**: list pulled models with sizes (from `/api/tags`), skip embedding models (embed/nomic/all-minilm),
   default `OLLAMA_DEFAULT_MODEL`. Places: `scripts/launcher.py` `pick_provider` (~line 353), `SOURCE_CODE/ui/app.py` Provider selectbox (~line 926),
   `providers._ollama_detect_best_model`. Thinking mode DONE (Session 30): every Ollama request sends `think: false`. Measured on Ollama 0.40.8: qwen3:8b used 229 tokens without it and 3 with it, same answer; qwen2.5 accepts it without error.
   Review OLLAMA_CONTEXT=32768 for small hardware.
   Pulled locally: gemma4:e4b 6.6 GB, qwen3:8b 5.2 GB, qwen2.5:14b-instruct 9.0 GB, llama3.2:latest 2.0 GB, nomic-embed-text 274 MB.
2. **#3 Writing mode**: RESOLVED in Session 32 (branch v2.6-ocr-editor): one-pass flow, four tracks, files question. See the Session 32 log.
3. **#2 Time limit per action/iteration**: default 15 min; options 30 min, 1 hr, until finished; needs clean cancel.
   (UI cloud path currently uses `UIConfig.TIMEOUT`.)
4. **#5 OCR** replaces launcher option 8 "Pipeline UI" (pytesseract already used in `relevance_screener.py`).
5. **#4 Data Analysis pipeline** replaces Dry Run (launcher option 7 / `--dry-run`): data file → Python/R/Excel statistics →
   Ollama model explains/checks/reports.

## Follow-ups (not urgent)
- Linux launcher `&& read` skips the pause when a job fails (window closes before the error can be read).
- Run success message says "new terminal window" even on Render.
- Mojibake (`??`, odd characters) in app.py UI strings.
- `_is_cloud_environment()` treats `STREAMLIT_SERVER_PORT` as cloud.
- UI has no Search sub-mode picker.
- `rct_search.call_ai` returns a `[MOCK]` response if its import fails (should raise).
- 44 CI warnings (unpinned `>=` versions in requirements-base.txt).
- Add `.gitattributes` for line endings.
- ubuntu-latest moved to Ubuntu 26 (Oct 2026). If "Install system dependencies" fails, pin `runs-on: ubuntu-24.04`.

## Environment notes
- Local `.env`: DEFAULT_PROVIDER=deepseek (overrides code default; consider changing to ollama), FALLBACK_PROVIDERS=deepseek,qwen,
  EMBEDDING_PROVIDER=ollama. `.env` is never committed.
- `.env.example`: DEFAULT_PROVIDER=ollama, FALLBACK_PROVIDERS=deepseek,qwen,groq.

## First request for the new chat
"Confirm the open items above, then start update #1 (Ollama model picker), one step at a time, read-only first."

## Session 30 - 2026-10-23 - branch v2.5-major-updates

- `3485d34`: README test count 624; Session 29 handoff block committed.
- Browser check of the UI cloud gate passed (open item 2).
- Ollama thinking off: `"think": False` added to all three Ollama requests
  (`providers.ollama_probe_performance`, `providers.call_ollama_provider`,
  `streaming._stream_ollama`). qwen3 and gemma4 think by default
  (`ollama show`: thinking default true). Streaming especially needed it:
  while a model thinks, Ollama leaves `response` empty, so the user saw
  nothing. Tests: `TestOllamaThinkOff` (2) in test_providers.py and
  `test_ollama_streaming_sends_think_false`. Suite: 627 passed.
- Noted, not fixed: `_stream_ollama` uses raw `OLLAMA_MODEL`, not
  `_resolve_ollama_model()`, so it sends an empty model name when .env sets
  none. Fix in the model-picker commit.
- Next: update #1 model picker. Default becomes gemma4:e4b. Ranks come from
  the 2026-10 model comparison doc (1 = best); params, size, context,
  vision and thinking are read live from Ollama. gemma4 vision is not used
  yet: `call_ollama_provider` sends text only, so OCR waits for update #5.
- `f836106`: think=false commit (above).
- Default local model -> gemma4:e4b. New `SOURCE_CODE/ollama_models.py`
  (stdlib only, so the launcher can import it) holds OLLAMA_DEFAULT_MODEL,
  MODEL_RANKS (2026-10 comparison, 1 = best), list_ollama_models (/api/tags,
  skips embedding models, smallest first), model_capabilities (/api/show),
  choose_default (default if pulled, else largest), rank_label,
  missing_ranked, describe. providers.py imports the default from it;
  _ollama_detect_best_model now uses choose_default. README Step 2,
  Providers row, sample .env and .env.example now name gemma4:e4b
  (needs Ollama 0.30.9+; qwen3:4b as low-resource option). Docs do NOT
  mention the picker yet: it is not built. Tests: tests/test_ollama_models.py
  (21). Suite: 648 passed.
- Next: launcher picker (pick_provider returns
  '--provider ollama --model <name>'; caller at launcher.py ~614 joins and
  splits flags, so this is safe), then UI dropdown (app.py ~951 text box
  -> selectbox when provider is ollama and models are found; text box
  otherwise, e.g. Render), then fix _stream_ollama raw OLLAMA_MODEL.
- Noted: the launcher does not load .env, so ollama_models uses
  OLLAMA_HOST from the process environment or localhost:11434.
- `1df6081`: gemma4 default + ollama_models.py commit (above).
- Launcher model picker: `pick_ollama_model()` in scripts/launcher.py lists
  pulled models (describe line, `(default)` mark, `ollama pull` hints for
  ranked models not pulled). Enter = default. If Ollama is unreachable it
  warns and returns '' (no --model; the app picks). `pick_provider` asks
  only after the SR block, and returns '--provider ollama --model <name>'.
  The launcher imports ollama_models by appending SOURCE_CODE to sys.path.
  First launcher tests: tests/test_launcher_model_picker.py (9), which load
  the launcher by path with a dummy colorama. Checked by hand on the dev
  machine: 4 models listed, gemma4 default with Image/OCR yes, llama3.2 not
  ranked, pull hints shown, command included --model gemma4:e4b.
  README Step 2 item 5 mentions both the launcher and the UI. Suite: 657 passed.
- Next: UI dropdown (app.py ~951: selectbox when provider is ollama and
  models are found; text box otherwise, e.g. Render), then fix
  _stream_ollama raw OLLAMA_MODEL, then update #2 time limit.
  UI model picker: _ollama_model_choices() (lazy import of ollama_models, never queried for cloud providers or on Render); dropdown replaces the text box for Ollama; _local_run_blocked() disables Run when no local model is found. Bug found in browser check: local_block assigned inside the cloud-gate if (UnboundLocalError on every Ollama page). Fixed, and test_every_mode_page_renders_with_ollama_down (Streamlit AppTest) now renders every mode page so this kind of bug fails the suite. Tests tests/test_ui_model_picker.py (11). Suite: 668 passed.
  Time limit (backend): new stdlib-only time_limits.py (choices 15/30/60/none, default 15; wait_for() joins in 1 s steps so Ctrl+C works). main.parse_args() reads --time-limit and calls set_limit() once. The coding/writing watchdogs, the Ollama call and all three streaming urlopen timeouts read get_limit(); no hard-coded 900 s left. Error message names the actual limit. Limitations: (1) a timed-out call keeps running on its daemon thread, so Ollama keeps generating and the next call waits behind it; (2) a streaming timeout is the longest gap between chunks, not the total time; (3) with none, Ctrl+C may not interrupt a non-streaming Ollama call outside coding/writing on Windows, but closing the window always works. Launcher question and UI dropdown: next commit. Tests test_time_limits.py (23), test_time_limit_wiring.py (18). Suite: 709 passed.
  Time limit (launcher + UI): launcher pick_time_limit() asked after provider/model (Enter = 15 min adds no flag; skipped for --dry-run via time_limit_flag()); UI 'Time limit per AI call' dropdown (time_limits lazy-imported like ollama_models), passed through _launch_terminal to both _launch_terminal_local and _run_cli_cloud, then _build_cli_cmd(time_limit=...), which adds --time-limit only when not 15. Fixed during work: launcher from time_limits import had been indented inside the sys.path if-block. Tests: launcher +6, test_ui_time_limit.py (8). Suite: 723 passed.
  ## Session 31 handoff: OCR pipeline + Editor mode (written end of Session 30)

### State at end of Session 30
- Repo: D:\AI_kcMedicalResearch, Windows, PowerShell, `.venv`, Python 3.11.
- Branch `v2.5-major-updates`, HEAD `a375494`, PR #1 open with 8 commits.
- Tests: 723 passed, 3 skipped, 11 deselected (`python -m pytest -m "not live" --tb=short -q`).
  CI was green up to `f58bad6` (709). CI on `a375494` (723) not yet confirmed.
- Ollama 0.40.8. Pulled: gemma4:e4b (default, 7.5B, vision), qwen3:8b,
  qwen2.5:14b-instruct, nomic-embed-text.
- Done in v2.5 (all on PR #1):
  - local-first default and cloud gate;
  - `think: false` on all Ollama requests (`f836106`);
  - gemma4:e4b default and `ollama_models.py` (`1df6081`);
  - launcher model picker (`170c16b`);
  - UI model dropdown and Run blocked when no local model (`1acb851`);
  - time limit 15/30/60/none via `--time-limit`, `time_limits.py` (`f58bad6`);
  - launcher and UI time limit (`a375494`).

### Open items to settle first
1. Confirm CI green on `a375494` (expect 723 passed).
2. Decide: merge PR #1 into `main` before starting new work (recommended: OCR and
   Editor are new features, so they belong on a fresh branch, e.g. `v2.6-ocr-editor`),
   or keep adding to PR #1. Bump `Version: 2.4.13` in README/main.py at release.
3. Decide the order. Editor mode is text-only and touches fewer files; OCR needs
   design decisions first (see A1).

### Working rules (keep these)
- Read-only inspection first, then a failing test (check it fails for the right
  reason), then the code, then the full suite, docs, commit and push, then CI.
- Give edits as "select lines X-Y, paste this full block". Don't describe partial
  edits in words. When editing several places in one file, work from the bottom up.
- Don't claim a test result unless it was pasted. A page change needs both the
  AppTest render test and a browser check.
- After each commit: update the count in README.md line 7 and in the Current State
  table in HANDOFF.md (line 48) only. Counts inside session blocks are history:
  leave them, and add a new session note instead. Then run `python scripts/check_no_bom.py`.
- Modules the launcher imports must be stdlib-only (like `ollama_models.py`, `time_limits.py`).
- `ui/app.py` must lazy-import SOURCE_CODE modules (`_cli_module()`,
  `_ollama_models_module()`, `_time_limits_module()`). conftest.py hides a missing
  path, so tests pass but the real app crashes.
- Ollama is in `LOCAL_ONLY_PROVIDERS`: it never falls back to cloud. Keep it that way
  for any mode that handles patient documents.

### Task A: OCR pipeline (local, gemma4:e4b)
Known facts:
- `ollama show gemma4:e4b` lists capabilities: completion, vision, audio, tools,
  thinking, with a clip projector. Ollama `/api/generate` accepts `"images": [<base64>]`.
- The app sends no images to Ollama today. `call_ollama_provider`
  (providers.py) and `_stream_ollama` (streaming.py) send text only.
- `providers.PROVIDER_CAPABILITIES["ollama"]["vision"]` is False for every model.
  `ollama_models.model_capabilities(host, name)` (/api/show) already tells
  per model whether it has vision. Use that, not a fixed flag.
- Launcher `BLOCKED_FOR_SR = {'ollama','deepseek'}`; main.py ~1495-1520 warns that SR
  needs vision. Unblocking SR for vision-capable Ollama models is a separate decision.
- The time limit applies (images are slower; users may need 30/60/none).

Decisions needed (ask the user before writing code):
- A1. A new mode `--mode ocr` (input/ocr -> output/ocr), or OCR as a step inside other
  modes (e.g. scanned PDFs in SR/appraisal)? Or both: the mode first, reused later?
- A2. Input types: images only (png/jpg), or scanned PDFs too? PDFs need page
  rendering. Check which library is already installed before adding one.
- A3. Output: plain text, markdown, or both? One file per input, or per page?
- A4. Ollama only (confidential documents), or allow cloud vision providers behind the
  cloud gate?
- A5. If the chosen model has no vision: block Run with a warning, the same pattern
  as `_local_run_blocked()`.

First read-only commands:
    Get-ChildItem -Path SOURCE_CODE -Recurse -Include *.py | Select-String -Pattern "fitz|pdf2image|PIL|Image\.open|pytesseract|base64|supports_vision|\"images\"" | Select-Object Path, LineNumber, Line | Format-Table -Wrap
    Select-String -Path requirements*.txt -Pattern "pymupdf|fitz|pdf2image|pillow|tesseract" 
    Select-String -Path SOURCE_CODE\providers.py -Pattern "def call_\w+_provider|def call_ai|vision" | Select-Object LineNumber, Line

Places a new mode must be added (found in Session 30):
- main.py `--mode` choices (~line 2266) and the dispatch block (~2398-2442);
- launcher `MODES`, `_MODE_INPUT_MAP`, `show_help()` entries;
- ui/app.py `MODES` (the AppTest render test loops over it automatically);
- `main.data_destinations` / `SEARCH_SERVICES` (cloud gate);
- README modes table; help guide (`Readme/flashcard-help.html`).

### Task B: Editor mode -> DONE in Session 32 (kept the name "Writing mode")
B1 name kept (`--mode writing`); B2 one AI pass; B3 tracks: Topic, Article,
plus new Report and Synopsis; B4 document and review as two files.
Details, commits and follow-ups: see "Session 32" at the end of this file.


### Known limitations carried forward
- A timed-out call keeps running on its daemon thread. Ollama keeps generating and
  the next call waits behind it.
- A streaming timeout is the longest gap between chunks, not the total time.
- With `--time-limit none`, Ctrl+C may not interrupt a non-streaming Ollama call
  outside coding/writing on Windows. Closing the window always works.
- CI shows 44 warnings (unpinned versions); not urgent.

## Session 31 - 2026-10-26 - branch v2.5-major-updates

- `_stream_ollama` (streaming.py) now uses `_resolve_ollama_model()` instead
  of the raw `OLLAMA_MODEL`. Before, with no `--model` and no OLLAMA_MODEL in
  .env, streaming sent an empty model name, while the batch route
  auto-detected. The launcher and UI pickers usually pass `--model`, which hid
  the bug. Session 30 planned this fix for the model-picker commit, but it was
  never made; a grep at session open found it. Tests:
  `test_ollama_streaming_resolves_model_when_none_configured` (failed before
  the fix with `'' == 'sentinel-model:1b'`) and
  `test_ollama_streaming_explicit_model_wins`.
  Suite: 725 passed, 3 skipped, 11 deselected.
- Follow-up: streaming.py probably no longer uses `OLLAMA_MODEL`. If you drop
  it from the import, also remove the two
  `monkeypatch.setattr(streaming, "OLLAMA_MODEL", "")` lines in
  tests/test_streaming.py, or they fail with AttributeError.
- Doc drift noted, not fixed: line 479 (Session 29 close block) says
  723 passed, but the suite was about 624-627 then. The old rule "update lines
  48 and 479" overwrote it. Fix it in a separate docs commit.
- CI on `a375494` still not confirmed.
- Cleanup: `Readme/REVIEWER_GUIDE.md` moved to `docs/sr/REVIEWER_GUIDE.md`
  (exact copy, recorded as a rename). `tests/test_source_quote_doc_sync.py`
  finds it with rglob, so it needs no change, but it fails if two copies exist.
  The SR messages in `pipelines/sr/main.py` (3) and the comment in
  `data_extractor.py` still say just `REVIEWER_GUIDE.md`; add the folder later.
- `docker/` removed; #28 closed as Won't do (in RESOLVED_ISSUES). Render was
  confirmed as `runtime: python` in render.yaml. Removed with it: the README
  "Local with Docker" quick start and its "not verified" line, the "Ollama in
  Docker" note, and the flashcard Docker block (its two scripts were already
  missing).
- The archive, RESOLVED_ISSUES.md and the S26 evidence JSONs had been deleted
  by accident; restored. The evidence is needed for Session 28 priority 2.
- Noted, not fixed: the flashcard-help.html footer says v2.4.6, 401 tests and
  "DeepSeek default". Update it in its own commit.
- Noted, not fixed: `Get-Content -Index` and `Select-String` give different
  HANDOFF line numbers after line 48 (off by 2), probably a stray line-break
  character. Search by text, not by line number, until it is found.
- Hosted app's Provider dropdown no longer starts on Ollama. New
  `_default_provider_index()` in ui/app.py: locally always Ollama (even if
  .env sets DEFAULT_PROVIDER or STREAMLIT_SERVER_PORT is set); on Render (only
  the RENDER* variables count) a cloud DEFAULT_PROVIDER if set, else the first
  cloud provider in PROVIDERS. Before, Render visitors landed on Ollama with
  Run blocked. This closes the Session 29 follow-up "Render UI provider dropdown
  starts on ollama". render.yaml does not set DEFAULT_PROVIDER; check the
  Render dashboard, since the fallback (openai) needs an OpenAI key there.
  Tests: TestDefaultProviderIndex (6) and
  test_render_page_does_not_start_on_ollama (AppTest; failed before the fix
  with 'ollama' not in {'ollama'}). Browser check: local starts on ollama,
  RENDER=true starts on a cloud provider. Suite: 732 passed, 3 skipped, 11 deselected.
- Noted, not fixed: on the home page the Systematic Review card is taller
  than the other five (icon/text sit lower), so its buttons do not line up.
  Cosmetic; fix the card CSS in app.py in its own commit.
- Version bumped 2.4.13 -> 2.5.0 for the v2.5 merge: main.py VERSION, README
  line 6, and the four launcher scripts (header comment + banner each).
  Historical mentions of 2.4.13 (archive, RESOLVED_ISSUES, REVIEWER_GUIDE,
  test comments) left as they are. The flashcard footer still says v2.4.6.
- Merged PR #1 into main (`55d4fd3`); suite 732 on main. New branch
  `v2.6-ocr-editor` for the work below and for OCR / Editor mode.
- BOM checker blind spot: `check_no_bom.py` filtered by `path.suffix`, and
  Python gives dotfiles no suffix (`Path(".gitattributes").suffix == ""`), so
  no dotfile was ever checked. The real `.gitattributes` had a BOM: git read
  BOM + `#` as a rule and printed "Default: is not a valid attribute name" on
  every command. Fix: `CHECK_NAMES` (.gitattributes, .gitignore, .env.example,
  .editorconfig; never .env) in both check_no_bom.py and strip_bom.py.
  strip_bom.py had its own copy of the lists and the same blind spot, so the
  checker's "Fix with strip_bom.py" advice would have skipped the file.
  BOM removed with strip_bom.py itself. Tests:
  `test_dotfiles_without_a_suffix_are_scanned`, new tests/test_strip_bom.py
  (list sync with check_no_bom.py + dotfile strip). All failed before the fix.
  Suite: 735 passed, 3 skipped, 11 deselected.
- Corrects the follow-up "add .gitattributes for line endings": it exists
  (`* text=auto`, `*.sh eol=lf`, `*.bat eol=crlf`, ...); only the BOM was wrong.
- Render fix: utils/rag.py imported chromadb at module level; requirements-render.txt omits it, so the UI cloud gate (imports main -> pipelines -> utils.rag) failed and every hosted cloud run was blocked ("Could not determine where this job's data would be sent"). Import moved into _get_client(); all three RAG call sites in main.py already catch errors, so hosted runs print "[RAG] Indexing skipped" and continue. tests/test_render_without_chromadb.py hides chromadb in a subprocess (local and CI both install it, so nothing else could catch this). Suite: 737 passed.
- Lesson: render.yaml is not applied (service created by hand); the Render dashboard is the source of truth for env vars.
- Lesson: Render env vars go on the web service's own Environment tab (service → left menu → Environment → Edit), not a project environment, an env group, or the "+ New" service form. Changes need Save, rebuild, and deploy. Never paste keys into chat; one was exposed and rotated this session.
- input/ guard: tests/test_gitignore_input.py pins that user data in input/ is ignored and only input/sr/pico_sample.json and input/sr/study_overrides.yaml stay committable (rules were already in .gitignore). Verified by commenting out input/* (coding and writing paths then failed). Note: `git check-ignore input` tests the folder name and prints nothing for `input/*`; test a file path instead. Suite: 743 passed.
- Open: "Apply PICO" (ui/app.py ~line 1101) overwrites tracked SOURCE_CODE/pipelines/sr/config/prisma_criteria.yaml; should write to a user file instead. Until fixed, `git restore` it if it shows as modified.

## Session 32 - 2026-10-27 - branch v2.6-ocr-editor

- Task B (Editor mode) DONE. Name kept as "Writing mode" (`--mode writing`);
  the user does not need to see an "editor" label. main and Render unchanged
  (main = origin/main = 2a37319); all work is on branch v2.6-ocr-editor.
- Decisions:
  - One AI pass per job: writer, editor and reviewer in one prompt
    (`run_one_pass`, `run_synopsis` in pipelines/writing/writing.py).
  - Two output files: document (`.docx` + `.md`) and a separate `_REVIEW.md`,
    all in output/writing/. Nothing is written to reports/writing/.
  - Four tracks: 1 Topic (editorial / opinion, 800 words), 2 Article (medical
    research article, 3,500), 3 Report (abstract / report, 500), 4 Synopsis
    (one document summarising ALL files in input/writing/, 1,500). Word limit
    is always asked; Enter keeps the default.
  - Files question: files in input/writing/ are listed, then
    "Use these files? [Y/n]". "n" ignores them for this run only; files are
    never moved or deleted. Empty folder: a new document is written
    (Synopsis stops: "Synopsis needs files in input/writing/").
  - Cloud warning applies to the whole Writing mode (confirm_data_destinations
    runs before any AI call), because users may type confidential text.
  - Synopsis on Ollama stops before the AI call above 80,000 characters
    (`SYNOPSIS_LOCAL_MAX_CHARS`; num_ctx 32768 minus ~8192 for the answer):
    "Remove some files from input/writing/ or change to a cloud provider."
    The file list shows characters per file, the total and the limit;
    unreadable files are marked "(unreadable - will be skipped)".
- writing.py details:
  - The answer is split at a line `=== REVIEW ===` (`_split_document_and_review`).
    Fallback: split at a "Stage 3" / "QA Report" heading; if neither is found
    the document keeps all text and the review says "Review missing: ...".
  - The prompt no longer contains `## Stage N` headings. gemma4:e4b copied
    them and wrote the report twice (1,335 words); after the fix the Report
    track gave 478 words against a 500 target.
  - `_unreadable_reason` skips placeholder/empty files with `[SKIP] <file>`.
- Real runs on Ollama gemma4:e4b, all OK: Topic (655/800 words), Article,
  Report from a 37,395-character PDF, Synopsis from 3 PDFs.
- Commits: 6d7e666, 49cff65, 6dde284, cef5a8a, fa6f7b2, 8bb2be8, 9750db0,
  ffc0708, 9e8c9e7, 06f0031, bfefcc7, 6c73d08, 166f038, c303726, 99be9e2
  (docs), 1f8df30 (HANDOFF tables), plus this log.
- Tests: 743 -> 816 passed, 3 skipped, 11 deselected. New files:
  tests/test_writing_one_pass.py, tests/test_writing_menu.py.
- Follow-ups:
  - Reviewer is lenient ("FAIL items: None"); consider a stricter QA prompt.
  - LaTeX such as `$\rightarrow$` appears in output and in Word.
  - project-brief.md is loaded twice by `_load_guidelines` (harmless).
  - `_strip_boilerplate` cuts at fixed headings; review whether still needed.
  - Remove legacy run_writer / run_editor / run_qa and their tests in
    tests/test_writing.py (still exported by pipelines/writing/__init__.py).
  - `--mode writing --report` not checked against the new flow.
  - Render cannot answer terminal menus; hosted Writing mode needs a UI path.
  - Deferred: pick Synopsis files by number; size check for tracks 1-3.
- Lessons:
  - Check syntax after editing main.py:
    `python -c "import ast; ast.parse(open('SOURCE_CODE/main.py', encoding='utf-8').read()); print('syntax OK')"`
  - When replacing an import block, delete the old `try:` too (one stray
    `try:` broke collection of 5 test files).
  - PowerShell: put `Get-Content ... -Raw` in brackets before `-split`; use
    single quotes for regex patterns containing double quotes; paste long
    commands once (a double paste gave `-WrapGet-ChildItem`).
  - For multi-part edits, compare `git diff --stat` with the expected size
    before committing: 1f8df30 (+13/-43) was missing this whole log.

## Session 33 handoff: "UI startup" (written end of Session 32)

- State at end of Session 32: main = origin/main = fa4edb9 (PR #3 merged:
  Writing mode one-pass, four tracks). v2.6-ocr-editor = fa4edb9 + HANDOFF
  commits (not yet on main; they go with the next PR). Tests: 816 passed,
  3 skipped, 11 deselected (local and CI on PR #3). Version stays 2.5.0;
  bump to 2.6.0 after OCR is merged.
- Not yet confirmed: Render "Deploy live" hash (expected fa4edb9; the user saw
  the live app's API working); CI run on main for fa4edb9 (expected 816).
- JOB (user's words): Rename this pipeline to "UI startup". It provides users
  who have difficulty to locate where to put their input files and find the
  output files, set up API's. The work button will bring users to the
  corresponding CLI pipelines. This applies to all the pipelines in the UI
  with minimal coding.
- Meaning: the Streamlit UI is a front door, not a place where pipelines run.
  It handles (1) input: upload or locate files in input/<mode>/, (2) output:
  the output browser for output/<mode>/, (3) API keys: sidebar, kept in
  st.session_state, passed to the CLI via env= (never written to disk).
  Run opens the matching CLI pipeline in a terminal, where all menus are
  answered. No per-mode UI controls and no new CLI flags: the Session 32 idea
  of --track / --word-limit / --instructions / --no-files is DROPPED.
- DECISION 1 (ask the user first): Render has no terminal. _run_cli_cloud
  uses stdin=subprocess.DEVNULL (ui/app.py line 638), so menu modes stop at
  their first input() (Writing: "Select track [0-4]" main.py line 1943;
  also Appraisal and Search). Options: (a) on Render, UI startup shows
  guidance + output browser only and Run explains the pipelines run locally;
  (b) allow hosted Run only for modes that ask no questions; (c) flags later.
- DECISION 2 (DECIDED by the user, end of Session 32): launcher menu becomes
  7 Data Analysis (new), 8 OCR (new), 9 Dry Run (was 7), 10 Startup UI
  (was 8 "Pipeline UI", renamed). Dry Run and the UI are KEPT, not replaced;
  this supersedes the older plan (#4 Data Analysis replaces Dry Run, #5 OCR
  replaces option 8). Name: user said "UI startup" first, then "Startup UI";
  use "Startup UI" unless the user says otherwise (confirm once).
- Menu work order: (1) renumber 9 Dry Run and 10 Startup UI, and add
  placeholders for 7 and 8 that print "coming soon" and return to the menu.
  Test-first: pin the new numbers and labels in launcher tests, and update
  any existing tests that expect 7 = Dry Run or 8 = Pipeline UI. (2) Startup
  UI job (above). (3) OCR as option 8 (Task A). (4) Data Analysis as
  option 7 (#4: data file -> Python/R/Excel statistics -> Ollama model
  explains/checks/reports; needs its own design questions first).
- Places a new menu number touches: scripts/launcher.py MODES / menu
  numbers / _MODE_INPUT_MAP / show_help(); README launcher table;
  Readme/flashcard-help.html; the four launchers (.bat etc.) if they print
  the menu. First read-only check:
  `Select-String -Path scripts\launcher.py -Pattern 'Dry Run|Pipeline UI|"7"|"8"|def show_help|def main_menu|MODES' -Encoding utf8 | Select-Object LineNumber, Line`
- Known facts (Session 32, ui/app.py): "in the terminal" help text at lines
  89, 113, 130, 147, 149; launch messages at 1207-1208 ("session launched in
  a new terminal window"); _build_cli_cmd 484 (passes --sub at 496);
  RENDER* detection 475-477 and _RENDER_VARS 534; _launch_terminal 598;
  _run_cli_cloud 607; _launch_terminal_local 666; file_uploader on home
  page 936, SR page 1071, mode page 1122; hosted-upload note 1172.
- First read-only commands:
  `Select-String -Path SOURCE_CODE\ui\app.py, scripts\launcher.py, README.md, Readme\flashcard-help.html -Pattern 'Pipeline UI|Streamlit|page_title|--ui|option 8' -Encoding utf8 | Select-Object Filename, LineNumber, Line`
  Rename places expected: app.py page title/header (_render_header ~387),
  launcher menu label + show_help(), README, flashcard-help.html, HANDOFF.
- Working rules unchanged: read-only first, failing test (fails for the
  right reason), code, full suite, check_no_bom.py, docs, commit/push.
  CI runs only on PRs to main (ci.yml lines 4-7). Merging to main deploys
  to Render. Check syntax after editing main.py/app.py with ast.parse.
- After UI startup: Task A OCR (search HANDOFF for "Task A").
- Rule for every new mode: decide its UI startup entry (input folder,
  output folder, Run -> CLI) and its Render behaviour.

## Session 33 - 2026-10-27 - branch v2.6-ocr-editor

Decisions (these replace the "Session 33 handoff" plan above: DECISION 1 and
the Startup UI job are dropped):
- Streamlit UI removed completely (replaces the Session 29 decision to keep it).
  Without Run, uploads or keys it added nothing the launcher and Help don't.
- Render service deleted. It held no API keys, only `DEFAUL_PROVIDER`
  (misspelt, so never read) and `PYTHON_VERSION`. Steps: auto-deploy off,
  suspend (health 503), check no local Streamlit (port 8501 free), delete
  (health 404).
- Launcher menu: 7 Data Analysis (coming soon), 8 OCR (coming soon),
  9 Dry Run, 10 Setup.
- Setup sub-menu: 1 API keys (getpass, written to .env, only that line
  changed, .env.example copied if no .env, UTF-8 no BOM); 2 Local AI
  (check Ollama installed/running, choose default model, pull a new model);
  3 Open Help (Readme/flashcard-help.html, path relative to the launcher).
  All .env reading/writing goes in a new stdlib-only SOURCE_CODE/env_file.py.
- Model list: live facts only. MODEL_RANKS and "Not pulled yet" hints are
  dropped. A model is selectable only if /api/show lists `completion`
  (embedding models are excluded by capability, not by name).
- Default model: OLLAMA_MODEL from Setup, else gemma4:e4b
  (OLLAMA_DEFAULT_MODEL, the only model name left in code). `--model` or a
  job-time pick applies to that job only. The .env.example OLLAMA_MODEL line
  gets commented out so an unset value means "built-in default".
- If the default model isn't pulled: the launcher offers "pull it now" or
  "choose a pulled model for this job only". With no TTY, the job stops:
  "Run `ollama pull <model>` or choose another in Setup". No silent switch
  to the largest model (replaces choose_default's fallback).
- Pulling: Setup runs `ollama pull <name>` (name checked against a pattern,
  no shell, [y/N] size warning, Ctrl+C cancels, then "make it default?").
  It also offers to pull the embedding model (EMBEDDING_MODEL or
  nomic-embed-text). Setup points users to ollama.com/download and never
  installs Ollama itself.

Commit 0 (this commit): path_utils.py no longer creates data/ or docker/,
and docker_dir, data_dir, get_docker_path() and get_docker_file() are
removed. Nothing else used them. PATH_MANAGER = PathManager() runs
_ensure_directories() on import, which is why deleting the empty folders
by hand never stuck. Verified: after importing utils.path_utils,
Test-Path data, docker -> False, False. tests/test_path_utils_dirs.py (3;
2 failed with AssertionError before the fix). Suite: 816 -> 819 passed.

Order of work: 1 menu renumber + Setup/Open Help; 2 env_file.py + API keys;
3 ollama_models.py cleanup (ranks out, capability filter, default rule);
4 Setup -> Local AI; 5 remove Streamlit and Render; 6 update flashcard-help.html.

Commit 5 list (remove together): ui/app.py, tests/test_ui.py and the other
UI tests (test_ui_cloud_gate, test_ui_model_picker, test_ui_time_limit,
AppTest renders), --ui in main.py and the launcher, streamlit in the
requirements files, .streamlit/ (config.toml, secrets.toml.example) and
.gitignore line `.streamlit/secrets.toml`, render.yaml,
requirements-render.txt, tests/test_render_without_chromadb.py, the whole
assets/ folder, and in path_utils.py the ui_dir and assets_dir mkdir entries
plus get_assets_path()/get_assets(). Keep: streaming.py (not Streamlit),
the pyarrow==12.0.1 pin (chromadb needs it), `.gitattributes` `*.ico binary`.
Expect a large test-count drop; record before/after.

Notes:
- assets/icon_AI_kcMedicalResearch.ico was used only by the user's desktop
  shortcut; copied outside the repo before commit 5. No script uses it.
- The two untracked PNGs (icon_Data_Analysis, logo_OCR) were deleted;
  made for the dropped UI.
- Forest plot path disagrees: flashcard-help.html line 273 says
  output/figures/, README line 226 says output/sr/figures/. Check
  mirror_figures (main.py ~1569) in commit 6.
- Still stale (from the session-open read): #19 is RESOLVED but still in the
  Open Issues table; Providers row lists Ollama twice; Session 28 "[APPLY +
  add test pinning the 404->pull-message mapping]" not confirmed; Session 28
  priority "vote outcome_selected/timepoint_selected" never closed; the
  2026-09-02 notes still say llama3.2. Fix in a docs commit.

### Commit 1 - launcher menu
- Menu: 1-6 pipelines, 7 Data Analysis (coming soon), 8 OCR (coming soon), 9 Dry Run, 10 Setup; C Custom flags (was 9), H Help, X Exit.
- Setup sub-menu: 1 API keys (coming soon - commit 2), 2 Local AI (coming soon - commit 4), 3 Open Help, 0 Back.
- run_ui() and the --ui launch removed from the launcher; show_help() replaced by open_help() using HELP_FILE = Readme/flashcard-help.html.
- Banner: Render "Deploy" line replaced by "Runs  local first / cloud API"; Modes line 2 is now `rct_search  sr  data_analysis  ocr` (ui and dry-run dropped).
- tests/test_launcher_menu.py (20 tests) incl. a banner width guard, proven to fail when the padding is off by 2.
- Desktop shortcut checked: targets scripts/windows/AI_kcMedicalResearch_CLI.bat, icon C:\icon_AI_kcMedicalResearch.ico (outside repo) - unaffected by commit 5.
- Added to the commit 5 list: scripts/windows/AI_kcMedicalResearch_UI.bat, scripts/macos/Mac_kcMedicalResearch_UI.sh, assets/ (via git rm -r, plus assets_dir/get_assets* in path_utils.py), README lines 92/140 (web UI text), README line 186 (keep, reword).

### Commit 2 - Setup -> API keys
- New SOURCE_CODE/env_file.py (stdlib only): read_values, set_value, mask. set_value changes only the target key's active lines (all duplicates), appends a missing key, leaves comments/blank lines/order alone, keeps CRLF or LF, writes UTF-8 without BOM, copies .env.example if .env is missing, saves via temp file + os.replace (temp name .env.<random>.tmp is covered by .gitignore '.env.*'). Rejects bad key names and values with spaces, quotes or line breaks; error messages never include the value.
- Launcher Setup item 1 is live: api_keys_menu() lists Qwen (DASHSCOPE_API_KEY), Groq, DeepSeek, OpenAI, Anthropic with masked values (****abcd / (not set)); key typed hidden via getpass; Enter keeps the current key; Ctrl+C cancels; "Saved" message reads the value back from .env and shows only the mask; warns if the same name is also a system environment variable (load_dotenv does not override those).
- No "clear key" option yet (edit .env by hand). Ollama has no key; its model setting is Setup item 2 (commit 4).
- Checked 2026-10-28: no *_API_KEY / DEFAULT_PROVIDER / OLLAMA_MODEL system environment variables on this machine; user's .env is CRLF and lacks GROQ/OPENAI/ANTHROPIC key lines (appended on first save).
- Tests: tests/test_env_file.py (26), tests/test_launcher_api_keys.py (10, temp .env only - real .env never touched); test_setup_items_1_and_2_are_placeholders narrowed to item 2.
- Commit 3 note: .env.example is stale - v2.4.6 header (line 3), "ranked best" text (67-69), "let the app pick ... largest model" (76-77, contradicts no-silent-switch), Docker note (85-86).

### Commit 3 - remove Streamlit UI and Render deploy
- Commit order changed: 3 = Streamlit/Render removal (was 5), 4 = ollama_models tidy + default-model rule + .env.example (was 3), 5 = Setup -> Local AI (was 4), 6 = flashcard-help.html + forest-plot path. Reason: ui/app.py and test_ui_model_picker.py used RANKS_SOURCE/choose_default, so removing them first avoids editing code that is about to be deleted.
- git rm (22 files): SOURCE_CODE/ui/, .streamlit/, assets/, render.yaml, requirements-render.txt, scripts/windows/AI_kcMedicalResearch_UI.bat, scripts/macos/Mac_kcMedicalResearch_UI.sh, SOURCE_CODE/pipelines/sr/run_sr_ui.bat (dead: launched sr/src/ui/app.py, removed in Session 4), tests/test_ui.py, test_ui_cloud_gate.py, test_ui_model_picker.py, test_ui_time_limit.py, test_render_without_chromadb.py (84 tests).
- main.py: --ui flag and Streamlit launch block removed; Search-mode cloud detection (RENDER / STREAMLIT_* -> default Topic Search) removed, so Search always asks or uses --sub.
- path_utils.py: ui_dir, assets_dir, get_assets_path, get_assets removed; import no longer creates assets/.
- streamlit removed from requirements-base.txt, requirements-local.txt, SOURCE_CODE/pipelines/sr/requirements.txt; Render notes removed from requirements*.txt and rag.py comment; .gitignore .streamlit line removed. pyarrow==12.0.1 pin KEPT (chromadb). streaming.py kept.
- README: Render links, hosted-app line, web-UI sentences and Deployment (Render) section removed; pre-v2.4.7 key-rotation note kept and reworded.
- Guard: tests/test_no_streamlit.py (9 tests: files gone, no --ui/streamlit/is_cloud in main.py, no ui/assets in PathManager, no streamlit in requirements, pyarrow pin kept, .gitignore, README).
- Left for commit 4: README lines on model ranks and "ollama pull" hints, ollama_models.py docstring mentioning ui/app.py.

### Commit 4 - Ollama default-model rule, no rankings
- Rule: model = OLLAMA_MODEL in .env, else OLLAMA_DEFAULT_MODEL (gemma4:e4b). No auto-detection and no silent switching. A model that is not pulled fails with the plain-language 404 message ("ollama pull <model>").
- providers.py: _resolve_ollama_model() = OLLAMA_MODEL or default (no network call, no cache). Deleted _ollama_detect_best_model and _OLLAMA_MODEL_RESOLVED. get_default_model("ollama") returns the real model; the startup probe uses the same rule.
- ollama_models.py: deleted MODEL_RANKS, RANKS_SOURCE, rank_label, missing_ranked, choose_default, _norm, _SKIP_PATTERNS. list_ollama_models lists every model; describe() has no rank text.
- launcher.py pick_ollama_model: default read from .env each time the picker opens; lists only models with the 'completion' capability (embedding models hidden); Ollama unreachable or no chat model -> returns ''. Default not pulled -> warning, still the Enter choice. No ranks, no pull hints.
- main.py: new _sr_default_model(provider). The SR route (--mode sr --provider ollama) used raw OLLAMA_MODEL and sent an empty model name when unset; fixed. README "Noted, not fixed" line removed.
- sr/main.py: docstring only (resolve_model now never stops for Ollama).
- .env.example: removed v2.4.6 header, ranking text and Docker note; OLLAMA_MODEL comment explains the rule. README Step 3/5 and the v2.5 note rewritten.
- Tests: test_providers TestOllamaModelRule; test_streaming 3 tests; test_sr_cli_model_resolution (placeholder test replaced by 2); test_launcher_model_picker rewritten (10 picker tests, autouse temp .env); test_ollama_models (9 rank/choose_default tests deleted, TestNoRankings added); new tests/test_sr_default_model.py (4). Suite 799 -> 802.
- Note: tests/test_main.py::TestMainProviderCalls::test_call_ai_fallback_to_ollama is a live test (real DeepSeek call, got 400 on 2026-10-28). Always run test_main.py with -m "not live".
- Deferred to commit 5 (Setup -> Local AI): pull offer [y/N], 404 message to mention Setup, plain-language 404 in streaming.py (currently raw "Ollama streaming error 404").

### Commit 5 - Setup -> Local AI (Ollama)

- Setup item 2 now opens `local_ai_menu()` in scripts/launcher.py (was "coming soon").
- Status line: Ollama version (new `ollama_version()` in ollama_models.py, GET /api/version)
  and the default model (`OLLAMA_MODEL` in .env, else gemma4:e4b), marked pulled / NOT pulled yet.
- Not installed (`_ollama_exe()`: PATH, then %LOCALAPPDATA%\Programs\Ollama\ollama.exe):
  shows https://ollama.com/download and no menu. Installed but not running: says so, no menu.
- 1 Change default model: lists pulled models whose /api/show capabilities include
  `completion` (embedding models hidden), saves `OLLAMA_MODEL` via env_file.set_value.
  Enter cancels. Warns if a Windows/system `OLLAMA_MODEL` variable would override .env.
- 2 Pull a new model: name checked against `^[A-Za-z0-9][A-Za-z0-9._:/-]{0,199}$`
  (no spaces, cannot start with `-`), size warning, `Download <name>? [y/N]` (Enter = no),
  runs `[ollama, "pull", name]` as a list (no shell). Ctrl+C stops; non-zero exit = "failed".
  Only after a successful pull: `Make <name> the default model? [y/N]`.
- Tests: tests/test_launcher_local_ai.py (15, nothing touches real Ollama or .env),
  TestVersion in tests/test_ollama_models.py (2); deleted the item-2 placeholder test
  in tests/test_launcher_menu.py. Full suite 818 passed, 3 skipped, 10 deselected (2026-10-28).
- Still open: streaming.py `_stream_ollama` shows a raw HTTP 404 when the model is not
  pulled; providers.py already says "ollama pull <model>". Next commit.

### Commit 6 - same "model not pulled" message when streaming

- New `ollama_model_missing_message(model)` in providers.py: "The local AI model '<model>'
  is not installed yet", the `ollama pull <model>` command, and the launcher route
  (10 Setup -> 2 Local AI -> 2 Pull a new model).
- Used by the Ollama call in providers.py and by streaming._stream_ollama on HTTP 404.
  Before this, streaming showed the raw "Ollama streaming error 404". Other HTTP codes unchanged.
- Tests: tests/test_ollama_missing_model.py (3, urlopen patched). Full suite 821 passed,
  3 skipped, 10 deselected (2026-10-28).
- Closes the "Still open" item in Commit 5.

## Session 33 handoff - for the next chat (2026-10-28)

Repo D:\AI_kcMedicalResearch, branch `v2.6-ocr-editor`, Windows PowerShell, `.venv`.
`main` is still at fa4edb9 (PR #3, 816 tests). The branch has 8 commits (7 code + this
handoff), all pushed, **not merged yet** (no PR opened).

### Session 33 commits

| Commit | What |
|---|---|
| e4d57cd | path_utils stops creating `data/` and `docker/` |
| c297396 | Launcher menu: 7 Data Analysis, 8 OCR, 9 Dry Run, 10 Setup |
| 982c46b | Setup -> API keys saved to `.env` (new `SOURCE_CODE/env_file.py`) |
| 1264d0c | Removed Streamlit UI and Render deploy (local-first CLI only) |
| 7fff199 | Ollama: `OLLAMA_MODEL` else gemma4:e4b, no rankings or auto-detect |
| 189491a | Setup -> Local AI: Ollama status, change default model, pull models |
| b67873e | Same "model not pulled" message when streaming |

Tests: **821 passed, 3 skipped, 10 deselected** (`python -m pytest -m "not live" --tb=short -q`).

### Where things stand

- **CLI only.** The Streamlit UI, `--ui`, `SOURCE_CODE/ui/`, `assets/`, `.streamlit/`, `render.yaml`,
  `requirements-render.txt`, `*_UI.bat`/`*_UI.sh` and `run_sr_ui.bat` are gone. The Render service
  was deleted (the health URL returns 404). README line ~179 still mentions the old Streamlit
  interface on purpose (it's the API-key rotation note).
- **Launcher menu** (`scripts/launcher.py`): 1 Coding, 2 Writing, 3 Appraisal, 4 Search,
  5 RCT Search, 6 SR Pipeline, 7 Data Analysis (coming soon), 8 OCR (coming soon), 9 Dry Run,
  10 Setup, C Custom flags, H Help (`Readme/flashcard-help.html`), X Exit.
- **Setup (10):**
  - 1 API keys: 5 keys typed hidden (getpass), saved by `env_file.set_value`, shown masked.
    Warns if a system environment variable would override `.env`.
  - 2 Local AI: `local_ai_menu()` shows the Ollama version and the default model.
    1 Change default (chat models only), 2 Pull a model (name checked, `[y/N]`, no shell).
    If Ollama is not installed it shows https://ollama.com/download; if not running it says so.
  - 3 Open Help.
- **Ollama model rule:** `OLLAMA_MODEL` from `.env`, else `OLLAMA_DEFAULT_MODEL = "gemma4:e4b"`
  (`ollama_models.py`). No auto-detection and no silent switching. A model that isn't pulled
  gives `ollama_model_missing_message()` (providers.py), used by both the normal and the streaming call.
- **`ollama_models.py`** (stdlib only): `list_ollama_models` (/api/tags),
  `model_capabilities` (/api/show), `ollama_version` (/api/version), `describe`.
  "Chat model" = capabilities include `completion`.
- **Safety rules kept:** Ollama never falls back to a cloud provider (`LOCAL_ONLY_PROVIDERS`).
  The SR pipeline blocks ollama and deepseek (no image input).
- **`env_file.py`** keeps `.env` CRLF/LF line endings, never writes a BOM, and saves through a temp
  file + `os.replace` (`.env.*.tmp` is gitignored).

### Working rules (same as before)

- Test-first, one step at a time: write a failing test, run it, then edit the code, then run the full suite.
- Edit bottom-up so line numbers stay valid. Save as UTF-8 without BOM; run
  `python scripts/check_no_bom.py` after every edit.
- Always use `-m "not live"`. `test_main.py::test_call_ai_fallback_to_ollama` makes a real
  DeepSeek call (it returned 400 on 2026-10-28).
- Use `git --no-pager ...`. In `git grep`, put patterns that start with `-` after `-e`.
- Commit with `git commit -F D:\commit_msg.txt`, and **check its first line first**
  (`Get-Content D:\commit_msg.txt -TotalCount 1`). f1dbc36 went out with a stale message and
  had to be amended and force-pushed (now c297396).
- On split imports inside `( ... )`, check that each line ends in a comma, not a full stop.
- The launcher tests load `scripts/launcher.py` by path with colorama mocked. The Local AI tests count
  `safe_input` calls, so don't add "Press Enter" prompts after actions there.
- CRLF->LF warnings on `git add` for new test files are harmless.
- Line viewer helper (define it once per PowerShell window):
  `function Show($f, $a, $b) { "--- $f ($a-$b)"; $i = 0; Get-Content $f -Encoding utf8 | ForEach-Object { $i++; if ($i -ge $a -and $i -le $b) { "${i}: $_" } } }`

### Next options (user to choose)

1. **Open a PR `v2.6-ocr-editor` -> `main`.** After the merge, update the Tests row
   ("816 on main") to 821.
2. **8 OCR.** gemma4:e4b can read images, but the app doesn't send images to Ollama yet:
   `call_ollama` and `_stream_ollama` are text-only. `.env` has TESSERACT_PATH and POPPLER_PATH;
   `utils/document_reader.py` already accepts image extensions. Start with read-only checks.
3. **7 Data Analysis** (placeholder).

Outside the repo (user): pause or delete the UptimeRobot monitor for the deleted Render URL.
The desktop shortcut icon now lives at `C:\icon_AI_kcMedicalResearch.ico`, so it wasn't affected
when `assets/` was removed.

### First commands for the next session (read-only)

```powershell
git status -sb
git --no-pager log --oneline -9
python scripts/check_no_bom.py
python -m pytest -m "not live" --tb=line -q
```
Expected: a clean tree in sync with origin, the top commit is this handoff, and 821 passed,
3 skipped, 10 deselected.

## Session 34 - 2026-11-06 - branch v2.6-ocr-editor

- Dev machine: every console script in .venv\Scripts failed with "Fatal error
  in launcher". The venv was created at D:\ai-automation-tool and the folder
  was later renamed; pip's .exe stubs store the absolute interpreter path.
  `python` and `python -m ...` kept working (pyvenv.cfg `home` is what Python
  uses), which is why nothing in the handoff commands noticed.
  Fixed in place: `pip freeze --exclude-editable` to D:\frozen.txt, then
  `python -m pip install --force-reinstall --no-deps -r D:\frozen.txt`
  (129 packages, same versions, from cache). Scan for the old path: 31 stale
  stubs before, 0 after. Suite unchanged (821).
- pyvenv.cfg `command` line still named D:\ai-automation-tool after the
  reinstall (pip never rewrites it). Edited by hand to
  D:\AI_kcMedicalResearch\.venv; Python does not read that line.
- Launchers (Windows .bat and macOS .sh):
  A. pip is called as `python -m pip`, never through the pip stub.
  B. New moved-folder check: reads the `command` line in .venv\pyvenv.cfg; if
     it does not name this folder's .venv, prints "This app folder was moved
     since setup" and asks "Rebuild the app environment now? [Y/n]". Yes
     renames .venv to .venv.old, rebuilds from requirements-local.txt, and
     deletes .venv.old only after a successful install; any failure restores
     .venv.old. An existing .venv.old stops the launcher with an explanation.
  Tests: tests/test_launcher_venv_move.py (12; 10 failed before the change).
  Suite: 821 -> 833 passed, 3 skipped, 10 deselected.
  Checked by hand on Windows: real folder -> no box, straight to the menu;
  copy at D:\kc_move_test -> box shown, rebuild ran, new `command` names the
  copy, .venv.old removed, no stub points at the old folder,
  pyarrow 12.0.1 / chromadb 0.5.23 installed, no streamlit.
  macOS script: `bash -n` syntax check only; not run on a Mac.
- FOUND, NOT FIXED (next commit): a fresh install from requirements-local.txt
  breaks every OpenAI-compatible and Anthropic call. It pins openai==1.43.0
    and anthropic==0.34.2 but not httpx; pip installs httpx 0.28.1, which
  removed `proxies`, and the old SDKs crash with
  "Client.__init__() got an unexpected keyword argument 'proxies'".
  89 errors/failures in the copy's test run. Ollama unaffected (urllib).
  Fix to test: pin httpx<0.28 in requirements-local.txt, then rerun in the copy.
- requirements-local.txt is NOT fully pinned (the 2026-09-02 note says it is):
  packages it does not name float to the newest version (the copy got
  packaging 26.3, pygments 2.21.0).
- Dev venv drift: this machine's venv has pyarrow 24.0.0, chromadb 1.5.9,
  openai 2.41.1, anthropic 0.120.0 and still has streamlit 1.60.0. Colleagues
  get the pinned versions above, so local test runs do not represent them.
  Consider rebuilding the dev venv from requirements-local.txt plus pytest.
- Other failures in the copy, not colleague-facing: test_gitignore_input.py
  (4) needs a .git folder; test_main.py::TestMainValidation::
  test_validate_api_keys_qwen_with_key failed without .env (check whether it
  depends on the developer's real .env).
- Follow-up C (not done): the launcher only runs setup when .venv\Scripts\
  python.exe is missing, so a setup interrupted halfway is never retried.
  Needs a success marker and a rule for existing venvs without one.
- To delete when done: D:\kc_move_test (copy, about 1 GB plus rebuilt venv),
  D:\frozen.txt.
- Lesson: a pip reinstall regenerates the stubs but not pyvenv.cfg. Any check
  that reads pyvenv.cfg sees the original creation path until it is edited
  or the venv is rebuilt.

### Session 34 commit 2 - httpx pin for colleagues' installs
- Launcher commit 2c7c57f pushed (821 -> 833).
- requirements-local.txt: added httpx==0.27.2 (fixes the FOUND item above).
  Checked in D:\kc_move_test: 89 `proxies` errors -> 0; 828 passed, 5 failed
  (the 4 .git + 1 .env failures, as expected); pyarrow/chromadb unchanged.
  Tests: tests/test_requirements_local_pins.py (2; both failed before).
  Suite: 833 -> 835 passed, 3 skipped, 10 deselected.
- Why CI missed it: CI installs requirements-ci.txt -> requirements-base.txt
  (newest SDKs); dev uses requirements.txt -> base too. Nothing installs
  requirements-local.txt, the file colleagues get. Follow-up: a CI job that
  installs requirements-local.txt and runs the suite.
- Follow-up: SR requirements.txt wants anthropic>=0.40.0; requirements-local
  pins 0.34.2. Raising it needs its own test in the copy.
- Push 403 (fixed): git uses `store --file=C:/Users/user/.git-credentials-github`
  for github.com (one token for every repo). On 31 Oct a fine-grained token
  for another KW75 repo replaced it. Fix: added AI_kcMedicalResearch to that
  token (Contents: Read and write). Lesson: a token made for one repo
  must list every repo pushed from this machine.
- Still to delete: D:\kc_move_test, D:\frozen.txt, D:\commit_msg.txt.


### Session 34 close
- Cleanup done: D:\kc_move_test, D:\frozen.txt, D:\commit_msg.txt deleted.
- Dev venv: activate.bat and activate (bash) also had the old path; fixed by
  hand (local only, .venv is untracked). PowerShell Activate.ps1 was fine.
  pip.exe runs from this folder. Housekeeping item "confirm .venv\Scripts\
  Python is the one resolving" is confirmed: cmd and PowerShell both
  resolve .venv\Scripts\python.exe first.
- This machine also has Python 3.14; rebuild the dev venv with py -3.11.
- Follow-ups (not urgent, suggested order):
  1. CI job that installs requirements-local.txt (+ pytest) and runs the
     suite; today nothing tests the file colleagues install.
  2. macOS launcher moved-folder check verified by `bash -n` only; run it
     on a Mac.
  3. SR requirements.txt wants anthropic>=0.40.0; requirements-local pins
     0.34.2. Raise it only after a fresh-copy test.
  4. requirements-local.txt is not fully pinned (unnamed packages float).
  5. Some tests write real files to output/writing/ and reports/rct_search/
     instead of tmp_path; check .gitignore covers output/ and reports/.
  6. Launcher follow-up C: retry a setup that failed halfway.
  7. Dev venv drift: newer pyarrow/chromadb/SDKs and still streamlit.
  8. test_validate_api_keys_qwen_with_key may depend on the developer's .env.

## Session 34 (cont.) - 2026-11-06 - folders for planned OCR / data_analysis
- The app now creates input\, output\ and reports\ ocr and data_analysis
  folders itself. path_utils.py has future_mode_subdirs = ['ocr',
  'data_analysis'] (input/output/reports only, no docs/). Git ignores
  input/*, output/ and reports/, so a fresh clone gets them on first run.
- Tests: test_path_utils_dirs.py +2 (folders created; no docs/ folder yet).
  Suite: 835 -> 837 passed, 3 skipped, 10 deselected.
- Found: the 10 .gitkeep files in output\ and reports\ exist only on this
  machine. .gitignore lines 13-14 ignore them, so they do nothing.
- main.py lines 187-202 is a second, partial folder list (sr missing from
  reports). Left unchanged because path_utils runs at every start.
- When OCR or data_analysis code is written: move the name into
  mode_subdirs, add it to the main.py --mode choices and _MODE_EXTENSIONS,
  and add it to the mode list in test_e2e.py line 269.

## Session 34 (cont.) - 2026-11-06 - test cleanup, Gemini checked
- Checked tests for leftovers from the removed Streamlit UI: none are
  redundant. The UI matches in test_launcher_menu.py, test_ollama_models.py
  and test_no_streamlit.py are guards that stop the UI coming back; keep
  them. Other matches ("render") are about report output, not UI.
- Deleted 3 placeholder tests from test_main.py (TestMainProviderCalls):
  two Ollama, one OpenAI. Each was @pytest.mark.skip with body `pass`;
  real calls are covered by test_live_providers.py.
  Suite: 837 passed, 3 skipped -> 837 passed, 0 skipped, 10 deselected.
- Found, not fixed: test_call_openai_provider_missing_key is marked
  @pytest.mark.live but makes no network call, so it never runs. Its patch
  target SOURCE_CODE.main.OPENAI_API_KEY may also be wrong (the Anthropic
  test below patches the provider module). Remove the mark and fix the
  patch target, test-first.
- Gemini API is not available in our region (checked 2026-11-06), so the
  planned Anthropic -> Gemini move was stopped. Anthropic kept (needs VPN).
  No-VPN options: DeepSeek (text only), Qwen (has a vision model), Ollama.

## Session 35 - 2026-11-06 - branch v2.6-ocr-editor

- Session-opening checklist, all four items run:
  1. Test count: 837/847 collected (10 deselected) = README line 7.
  2. Closed-issue citations: 55 RESOLVED_ISSUES rows, no `(#N)` in README.md
     or HANDOFF.md. Note: the pattern `#(\d+)` only finds numbers cited in
     passing (5 of them), not the table rows. Use `^\|\s*(\d+)\s*\|` and
     print the count, so "clean" cannot mean "never ran".
  3. Open Issues tables matched (#19, #2, #3). #19 was RESOLVED but still
     listed: moved to RESOLVED_ISSUES.md and removed from both tables.
  4. Spot check found the #61 warning (below).
- Gaps in issue numbers (53-60, 63-65) are not lost rows. The archive
  renumbering table maps old 53/54/60 to new 43/44/49; #63/#64 were working
  numbers for #51/#52.
- Current State table updated to Session 34 (no Render; 15 branch commits not
  through CI; providers). Anthropic AND Gemini are geo-restricted on the dev
  machine (#3); the Anthropic -> Gemini switch is on hold.
- Session 28 "[APPLY + add test pinning the 404->pull message]" CLOSED (Session 35): test_providers.py::test_ollama_404_tells_user_to_pull_model and tests/test_ollama_missing_model.py.
- Session 28 priorities still open: 1 vote outcome_selected /
  timepoint_selected; 2 Ang outcome change S26 -> S27; 3 decoder `!` (low).
- Corrections to the 2026-09-02 notes (left as history): the Ollama model is
  OLLAMA_MODEL in .env, else gemma4:e4b (no llama3.2, no auto-detect);
  requirements-local.txt is NOT fully pinned (unnamed packages float; httpx
  pinned in Session 34).
- Forest plot: primary copy reports/sr/<RUN_ID>/output/figures/, mirror shown
  to the user output/sr/figures/ (project_layout.py; main.py mirror_figures).
  README is right; flashcard-help.html "output/figures/" is wrong. Fix in the
  flashcard commit.
- Found, fixed next commit: main.py SR Anthropic warning (~line 2351) says the
  Anthropic path runs without the source-quote, SD/SE and group-timepoint
  tripwires, and cites resolved #61. In the code, _extract_anthropic calls
  _flag_suspect_source_quotes and (per #50) group/timepoint runs; only the
  text-line SD/SE check cannot run (REVIEWER_GUIDE §6). This is the same
  claim the S23 lesson called false, still printed to users.
- SR Anthropic warning corrected. New main.sr_provider_warning(mode, provider);
  run_cli prints it. It now says only two checks cannot run on
  --provider anthropic (verbatim quote-in-source, text-line SD/SE) and that the
  rest still run, and points to docs/sr/REVIEWER_GUIDE.md section 6 instead of
  closed #61. tests/test_sr_anthropic_warning.py (5); seen failing first
  (4 AttributeError + 1 on "Known Issue #61"). Suite: 837 -> 842.
- Noted, not fixed: REVIEWER_GUIDE section 6 "Quote-check number matching" row
  says unicode-vs-ASCII minus signs can still miss; #68 (Session 27) fixed that
  in _number_in_text. Thousands-separator claim not yet checked. Separate docs
  commit after grepping _number_in_text.
- Draft PR #4 opened (v2.6-ocr-editor -> main); CI green, 842 passed,
  10 deselected, 44 warnings (same unpinned-version warnings as Session 29).
- New CI job test-local-pins: installs requirements-local.txt exactly as both
  launchers do (pip upgrade, then -r requirements-local.txt; no build-essential),
  runs pip check, logs pip freeze, then the not-live suite. No pysqlite3-binary
  (colleagues never get it). tests/test_ci_matches_launchers.py (3; 2 failed
  first) pins that a CI job installs the launchers' file. Suite: 842 -> 845.
- CI on d7f11f1 (PR #4): both jobs green, 845 passed. test-local-pins shows
  57 warnings vs 44 (older pinned versions; not failing, look when convenient).
- REVIEWER_GUIDE section 6 "Quote-check number matching" row corrected:
  unicode minus/dash signs now match (#68, _number_in_text lines 1144-1145);
  thousands separators still miss (1234 vs 1,234 or 1 234), since [.,] is only
  allowed when the value has a decimal point (line 1156). Docs only.
  
### OCR design (agreed Session 35, not built yet)
- `--mode ocr`, launcher menu 8. Both functions use the same flow:
  OCR -> record (summary of the file at the top + full OCR text below) in
  output/ocr/records/ -> summary output in output/ocr/.
  1 Single file: choose one file from input/ocr/. Record saved to
    output/ocr/records/; that file's summary saved to output/ocr/.
  2 Document set: every file in input/ocr/ (any stack of documents, e.g.
    patient records or lecture notes). One record per file in
    output/ocr/records/; then one synopsis built from the per-file summaries
    (not the full texts, so more files fit locally) saved to output/ocr/.
    Each synopsis point names its source file. Records are kept if the
    synopsis fails.
- Records: one heading per page ("Page 3") in the full-text part.
  All outputs are .docx + .md.
- Names: the user types a short name (e.g. PT0123, Cardio_lectures); the app
  adds the date: records <name>_<YYYY-MM-DD>_<original>.docx; output
  <name>_<date>_SUMMARY.docx (function 1) or <name>_<date>_SYNOPSIS.docx
  (function 2). Enter = OCR_<date>_<time>. Advise against real patient names
  in file names.
- Input from input/ocr/: .pdf, .jpg, .jpeg, .png, .tif, .tiff, .bmp, .gif,
  .webp (.docx also read as text in a set). Images are converted to PNG before
  sending to the model. PDF pages with a text layer are read directly (no AI);
  only pages without text go to the model. pymupdf renders pages, pillow reads
  images (both in requirements-local.txt). Input files are never moved.
  Later option: .heic (needs pillow-heif, a new package).
- Providers: same routine as other pipelines. Ollama default; cloud only per
  job behind the consent warning. Like SR: only the chosen provider (no
  FALLBACK_PROVIDERS chain), DeepSeek blocked (no image input).
- Models: any pulled Ollama model whose /api/show capabilities include
  `vision` (gemma4:e4b confirmed: completion, vision, audio, tools, thinking).
  No fixed model list, so larger vision models on newer hardware work with no
  code change. The list shows sizes. No vision model -> stop before the job,
  point to Setup -> Local AI -> Pull a new model. qwen3:8b and
  qwen2.5:14b-instruct are text-only.
- Synopsis size limit on Ollama: decide when building (app sends
  num_ctx 32768; gemma4:e4b supports 131072).
- Later: amend the SR pipeline to use the same vision-capability check for
  Ollama instead of blocking all Ollama models.
- OCR step 1 done: providers.call_ollama_provider takes optional
  images=[png_bytes, ...], sent base64 in the "images" field of /api/generate.
  Text-only calls send no "images" key (request unchanged).
  tests/test_ollama_images.py (3; 2 failed first with "unexpected keyword
  argument 'images'"). Suite: 845 -> 848. Not yet: streaming.py image input
  (OCR will use the non-streaming call).
- OCR step 2 done: new SOURCE_CODE/pipelines/ocr/ (__init__.py, reader.py).
  list_inputs(folder): supported files, name order, any-case extension.
  read_input(path): pages {"page", "text", "png"}, exactly one set. PDF page
  with >= 20 characters of text is read directly; otherwise rendered to PNG
  at 200 dpi. Images (.jpg .jpeg .png .tif .tiff .bmp .gif .webp) converted
  to PNG; multi-page TIFF gives one page per frame. Unsupported -> ValueError.
  tests/test_ocr_reader.py (13; failed first with "No module named
  'pipelines.ocr'"). Suite: 848 -> 861. Not yet: .docx in a set.
- OCR step 3: pipelines/ocr/output.py writes records and the SUMMARY /
  SYNOPSIS as .docx + .md. Header = typed name + date (blank ->
  OCR_<date>_<time>). Record names keep the extension
  (<header>_<file>_<ext>) so scan01.pdf and scan01.png never clash. OCR text
  is written verbatim (no markdown-to-Word conversion); every file ends with
  an AI note naming the model. tests/test_ocr_output.py (9; failed first with
  "cannot import name 'output'"). Suite: 861 -> 870.
- OCR design update: inputs also include .txt, .doc and .docx. They are read
  as text (no AI reading), then summarised like any other file. .doc reading
  uses pywin32 (Windows only), so check the Mac behaviour. Not built yet.
- OCR step 4: pipelines/ocr/engine.py. run_single (function 1) and run_set
  (function 2) share _process_file: text-layer pages are kept as they are,
  PNG pages go to the vision model (TRANSCRIBE_PROMPT: "do not summarise"),
  then the file is summarised and the record is written. One bad file does
  not stop a set; no SYNOPSIS if every file fails. Default AI is the local
  Ollama model; tests use a fake. tests/test_ocr_engine.py (8; failed first
  with "cannot import name 'engine'"). Suite: 870 -> 878.
  Not yet: real Ollama run, --mode ocr / menu 8. A long set may go over
  num_ctx 32768 when summarised.
- OCR step 5a: --mode ocr in main.py; prompts in pipelines/ocr/cli.py
  (function 1/2 -> file -> name -> vision model). Only models reporting
  'vision' are listed; default OLLAMA_MODEL if it has vision, else
  gemma4:e4b. Checks that need no typing run first (no input files, no
  vision model -> "ollama pull gemma4:e4b"). data_destinations: ocr lists
  only the chosen provider, like sr. Cloud OCR refused for now
  (ocr_provider_error). tests/test_ocr_cli.py (16). Suite: 878 -> 894.
  Not yet: launcher menu 8 (5b), cloud OCR with consent, real-scan test.
- OCR prompts simplified (user request): input/ocr/ decides the function -
  one file -> record + SUMMARY, several -> records + SYNOPSIS. The "Choose
  1 or 2" and "File number" questions were removed. Questions left: "Scan
  title/name" (header; spaces -> _, capitals kept) and model.
  tests/test_ocr_cli.py rewritten (still 16). Next: .txt/.docx in a set.
- OCR records folder (user request): engine takes records_root; records go
  to <records_root>/<header>/ (CLI will pass reports/ocr). A header already
  used (records folder or SUMMARY/SYNOPSIS exists) gets _2, _3 ... (typed
  name or blank default OCR_<date>_<time>), so a repeat scan never
  overwrites. output.write_record takes rec_dir. tests/test_ocr_engine.py
  +3 (failed first on 'records_root'). Suite: 894 -> 897.
  Not yet: cli.py passes reports/ocr (prompts still use output/ocr/records).
- OCR CLI: cli.py passes records_root=reports/ocr, so --mode ocr writes
  records to reports/ocr/<header>/ and the SUMMARY/SYNOPSIS to output/ocr/.
  "Done" line shows the records folder. tests/test_ocr_cli.py +2 (failed
  first, records_root was None). Suite: 897 -> 899.
- OCR real-file test (Session 35): --mode ocr --provider ollama with
  gemma4:e4b works for one file (record + SUMMARY) and several files
  (records + SYNOPSIS). Records in reports/ocr/<header>/, repeat header
  gets _2. Still to check: a photo/scan page (AI read path) on real input.
  Next: .txt/.docx/.doc in a set, then launcher menu 8 (5b).
- OCR text inputs: reader.py reads .txt (UTF-8 with/without BOM, else
  cp1252) and .docx (paragraphs + tables in document order, row ->
  "cell | cell", merged cell once) as one text page, no AI. A file with no
  text raises ValueError, so it is listed as failed. .doc is refused with
  "save it as .docx". Correction to the earlier note: the app has NO
  pywin32 .doc reader; utils/document_reader.py tries textract (not in any
  requirements file) and silently falls back to _extract_with_alternative.
  main._read_docx not reused: it hides errors as text and skips tables.
  tests/test_ocr_reader_text.py (8); test_ocr_reader.py examples changed
  from .txt/.docx to .xyz/.xlsx. Suite: 899 -> 907.
  Next: launcher menu 8 (5b). Later: .doc support.
- OCR real-file test, text inputs (Session 35): a set of PDF + .txt +
  .docx (with table) works; text files go straight to summarising (no AI
  reading), records and SYNOPSIS written as expected.
- OCR .doc real test: refused with "save it as .docx", nothing crashed.
  Fixed two output issues it showed: the file name was printed twice
  (reader messages no longer include the name) and "Done: 0 record(s) in
  <folder>" named a folder that was never created (now "No records
  written."). +2 tests. Suite: 907 -> 909. Next: launcher menu 8 (5b).
- Cloud OCR step 1: call_openai_provider and call_qwen_provider accept
  images (shared _user_content: one image_url part per page as
  data:image/png;base64, then the prompt; same format as SR's
  _call_vision_api). No images -> request unchanged. Qwen with images and
  no --model uses QWEN_VISION_MODEL (qwen-vl-max). tests/test_cloud_images.py
  (7; 4 failed first on 'images'). Suite: 909 -> 916.
  Agreed design (user): no local vision model / Ollama not running ->
  offer pull or cloud (Qwen default, OpenAI); [CLOUD] confidentiality
  banner + typed "y" / --confirm-cloud; chosen provider only, no fallback;
  DeepSeek blocked. Groq/Anthropic later (Groq default model likely
  text-only; Anthropic uses a different image format, geo-restricted).
  Notes for later: PROVIDER_CAPABILITIES marks ollama vision False
  (outdated, per-model); SR uses qwen-vl-plus vs providers default
  qwen-vl-max.
  Next: OCR offers cloud when no local vision model, then menu 8 (5b).
- Cloud OCR step 2 (main.py): ocr_provider_error allows ollama, qwen and
  openai (OCR_PROVIDERS); other providers refused ("cannot be used to read
  page images"). The [CLOUD] banner adds "For OCR this means page images of
  your documents." Suite: 916 -> 917. Not yet: cli.py still runs Ollama only,
  so --provider qwen/openai shows the cloud banner but reads locally. Next:
  cli.py offers qwen/openai when no local vision model, after typed "y".
- Cloud OCR step 3: cli.run takes provider + confirm. --provider qwen/openai
  sends page images to that provider (run_cli already showed [CLOUD] and got
  "y"); Ollama is not asked. --provider ollama with no local vision model
  offers qwen/openai (only those with an API key set); runs only after the
  [CLOUD] banner and typed "y", Enter cancels. engine.cloud_call(provider,
  model) wraps call_qwen_provider/call_openai_provider. The AI note names
  e.g. "qwen-vl-max (qwen, cloud)". tests/test_ocr_cli_cloud.py (7; all
  failed first). Suite: 917 -> 924. Not yet: real cloud OCR run; menu 8 (5b).
- Cloud OCR real test works: --provider qwen, one photo (.jpeg) -> record
  (Page 1 AI read) + SUMMARY, AI note "qwen3-vl-plus (qwen, cloud)".
- Qwen vision model fix: qwen-vl-max and qwen-vl-plus return 404 "Model not
  exist" on our key (dashscope-intl); qwen2.5-vl-* and *-latest return 403.
  Only qwen3-vl-plus and qwen-vl-ocr work (probe 2026-11-07, /models list).
  providers.py line 41 default QWEN_VISION_MODEL -> qwen3-vl-plus. An env
  QWEN_VISION_MODEL still overrides it (a leftover session variable caused
  one false 404 during testing).
- TODO SR (next chat, do in this order):
  1. Qwen defaults: main._sr_default_model("qwen") already uses
     providers.QWEN_VISION_MODEL (qwen3-vl-plus). Leftover hard-coded
     qwen-vl-plus (404 model_not_found on this key): data_extractor.py 199,
     table_extractor.py 14 and 279, scripts/nondet_probe.py 145 -> use the
     constant. Verified SR results (e.g. Ang 2010, unanimous N=3) came from
     an older Qwen vision model: re-check the next real SR run vs the PDFs.
  2. Broken PDF text layers (has_broken_symbols over input/sr): all 5 SR
     papers flagged. Ang 2010 lost signs (OCR fill + vote handles this);
     CBT-prefrontal lost degree/(R)/(C); s10608 p4 lost ligatures ti/tt/ft;
     CBT-women (S1877886015) and zsy234 are gibberish in fitz, pdfplumber
     and pypdf alike (font encoding, not a library bug; not a clean shift).
     SR text paths read this silently: relevance_screener.py 127,
     rob2_tool.py 142, extraction/pdf_parser.extract_text, extractor text
     fallback. Fix: has_broken_symbols()/gibberish check -> page image path
     or WARNING. Until then, text-based screening and RoB2 for CBT-women
     and zsy234 are UNVERIFIED. Extraction uses images (likely fine).
  3. Local LLM for SR (as in OCR): SR is cloud-only today. Blocks:
     scripts/launcher.py BLOCKED_FOR_SR = {ollama, deepseek} (198, checked
     487 and 532); data_extractor.py vision_providers = qwen/openai/
     anthropic/groq (219-228); providers.py PROVIDER_CAPABILITIES ollama
     vision=False (77); main.py sr_provider_warning in run_cli. Plan: allow
     ollama when the picked model has 'vision' (ollama_models.
     model_capabilities, as OCR does); vision per model, not per provider;
     data_extractor reaches Ollama via _openai_compat_creds -> OLLAMA_URL/v1
     (check image_url parts work there, or use call_ollama_provider
     images=); check OLLAMA_CONTEXT fits 5 page images per call; no local
     vision model -> offer cloud after typed y (same as OCR); deepseek
     stays blocked (no vision). Test: gemma4:e4b on Ang, N=3 agreement,
     compare field by field with qwen3-vl-plus and the PDF.
- TODO OCR banner: in cloud mode the summary/synopsis is also written by the
  cloud model, so text (.txt, .docx, PDF text layers) leaves the machine too,
  not only page images. Fix the "For OCR this means page images..." line.
- DONE Writing .doc check: Writing never reads .doc. writing._load_input_files
  (all Writing roles) and the --report path in main.py filter by extension,
  and .doc is not listed, so it was skipped silently. _load_input_files now
  prints "[SKIP] <name>: old Word .doc files cannot be read - open it in Word
  and save it as .docx". tests/test_writing_doc_skip.py: 3 tests (2 failed
  first). Suite: 934 -> 937.
  DocumentReader's .doc -> textract -> Latin-1 binary fallback is unreachable:
  no pipeline under SOURCE_CODE calls DocumentReader.extract_text or
  batch_extract (grep 2026-11-07; scripts/ and tests/ not checked).
- TODO Writing: --report path (main.py ~985-998) still skips .doc silently;
  the Writing menu's list_input_names leaves .doc out with no message.
- TODO Writing: _load_input_files reads .docx paragraphs only, so tables
  (e.g. lab values) never reach the AI. On a read error it sends
  "[Could not read <name>]" to the AI as if it were the document text
  (main._read_docx does the same). The OCR reader already handles tables.
- DONE OCR banner TODO: [CLOUD] banner (main.py) and the no-local-model
  cloud offer (cli.py) now say page images AND the text of your documents
  leave the machine (the cloud AI also writes the summary).
  tests/test_ocr_cli.py: one assert added (failed first). Suite still 924.
- OCR step 5b: launcher menu 8 runs --mode ocr (7 Data Analysis still a
  placeholder). pick_provider for OCR: ollama/qwen/openai "+ vision";
  groq/deepseek/anthropic "x no vision" and refused (OCR_PROVIDERS,
  BLOCKED_FOR_OCR). Ollama skips the launcher's model list, because cli.py
  lists only vision models (plus the cloud offer when there are none).
  Model-list note no longer says "OCR mode is planned". Applied with a
  one-off patch script, not committed. test_launcher_menu.py: menu 8 now
  expects "--mode ocr", 8 removed from the placeholder test.
  test_launcher_model_picker.py: TestPickProviderOcr (7; 5 failed first).
  Suite: 924 -> 930. Not yet: real run from menu 8.
- OCR Word-writer fix: output._clean strips characters XML/Word cannot hold
  (control chars, NULL, lone surrogates; tab/newline/CR kept) from page text,
  summary and SUMMARY/SYNOPSIS before writing .docx/.md. Cause: Ang 2010 PDF
  text layer ("All strings must be XML compatible" from lxml). Menu 8 re-run
  on Ang PDF with gemma4:e4b: record + SUMMARY written, text reads normally.
  tests/test_ocr_output.py: 1 test added (failed first). Suite: 930 -> 931.
- DONE OCR context: SUMMARY/SYNOPSIS no longer risk silent truncation.
  call_ollama_provider already sends num_ctx = OLLAMA_CONTEXT (default 32768;
  not Ollama's small default). engine._summarise: text budget =
  (OLLAMA_CONTEXT - 8192 answer - 1000 prompt) x 3 chars/token (~70,000 chars
  at 32k). Fits -> one call, prompt unchanged. Too long -> split at paragraph
  breaks, notes per part (PART_PROMPT keeps numbers/units exactly), then
  combined (COMBINE_PROMPT); log "long text: summarised in N parts". Max 3
  rounds, then the file fails with a clear error. SYNOPSIS uses the same guard
  (built from per-file summaries, so only very large sets split). Cloud uses
  the same cautious budget. tests/test_ocr_engine.py: 3 tests added (failed
  first). Suite: 931 -> 934. OLLAMA_CONTEXT default left at 32768 (shared by
  all pipelines; bigger window = more GPU memory).
- DONE OCR parts test (2026-11-08, OLLAMA_CONTEXT=12000, Ang 2010): record
  written; parts summary dropped NFR pain and FIQ results that the one-call
  summary kept. Summary failure now keeps the record (commit 4acdb91).
- INTERIM OCR broken symbols: Ang 2010 text layer gives "\x02" for ± and
  "\x01" for = (font-specific, cannot be mapped). reader.has_broken_symbols()
  now sends such PDF pages to the vision model. Signs are back, but
  gemma4:e4b added silent errors elsewhere: FIQ PI ">= 2" lost the 2,
  "-65 to -5 msec" became "<= 65 to <= 5", "week 6" became "week 0",
  Table 1 anticonvulsants UC 33 became 40, last sentence words dropped,
  reference names misspelled.
- DONE OCR hybrid safety (2026-11-08): broken PDF pages keep the text layer
  with [?] per lost symbol; the model may only fill [?]; fill_symbols()
  refuses any other change. Ang 2010 run (hybrid_test): all 5 pages refused
  (139 [?] left) - but no wrong letters or digits (33, week 6, ">= 2" kept).
- DONE OCR per-line fill (Ang, gemma4:e4b, second_test_2026-11-08): 64 of
  139 [?] filled, 75 left (p1 21/23, p2 2/6, p3 11/30, p4 41/77, p5 0/3).
  No letter or digit changed. BUT wrong symbols pass the check: ± filled as
  "=" (p1 "mean = SD"; p4 Table 2 "mean = SD mA", "32.5 = 15", "37.6 = 10",
  "56.3 = 30.5"; "0.0 = 4.1"); "ES <= 0.6" likely "=". ASCII "+/-", ">=",
  "<=" accepted as fills.
- FOUND in FILL_DEBUG: most refusals are answers on the wrong line number
  (drift up to 10 lines on p4 with 15 lines per call; some lines missing).
  Model drops minus signs ("[?]65 to [?]5" -> "65 to 5") and reads
  "mean ± SD" as "mean = SD" - refusing those was correct.
- DONE OCR (A) content matching + LINES_PER_CALL 5 (match_test_2026-11-08):
  84 of 139 [?] filled, 55 left (p1 18/23, p2 3/6, p3 6/30, p4 28/77,
  p5 0/3). Table 2 header and baselines "+/-" now right. Still wrong: p1
  "(mean =" for ±; NEW sign error p1 "±10.8" (minus filled as ±); p3
  footnote "P < 0.01" vs p4 body "P = 0.01" - check PDF. Record mixes
  "+/-", "+-", "±" and hyphen for minus.
- TODO OCR next (do first): (B) reader keeps (font, code) of each [?];
  per-line rule: same code -> same fill, different codes of the same font
  -> different fills (refuses "±10.8 ± 24.1", "mean = SD 4.4 ± 13.7");
  then per-code vote over the document (>=2 votes, >=80%); normalise
  +/- +- >= <= and hyphen-minus first; conflict keeps [?] + WARNING;
  never guess minus. Font codes in Ang: 8 (font, code) pairs, 139 total.
- DONE OCR per-code check B1 (codes_test_2026-11-08): reader keeps font:code
  per [?]; on one line same code = same symbol, different codes from one
  font = different symbols; +/-, +-, >=, <=, hyphen normalised to ± ≥ ≤ −.
  56 of 139 [?] left (p1 18, p2 2, p3 8, p4 28, p5 0). Fixed: "versus
  ±10.8" -> "−10.8"; Table 2 all ± and −. Still wrong: p1 "(mean =" (one
  [?] on the line, should be ±). Check vs PDF: p3 "¶ P < 0.01", p4
  "adjusted P > 0.8", "P < 0.3". B2 (document-wide vote) is next.
- DONE OCR document vote B2 (vote_test_2026-11-09): fills compared per
  font:code over the whole document (>=2 votes, >=80% agree): majority sign
  fills every [?] of that code and corrects others; no majority -> back to
  [?]; two codes of one font with one sign trusted by neither. 19 of 139
  [?] left (p1 17, p2 0, p3 0, p4 2, p5 0; was 56). Fixed: p3 "P = 0.01",
  p4 "adjusted P = 0.8", "P = 0.3" (were < > <); p1 "(mean =" back to [?].
  Checked vs PDF page images: all of these, p3 Table 1 "Education >12"
  (earlier runs had ≥12, wrong) and p5 "FIQ pain = 0.2, FIQ PI = 0.5,
  FIQ total = 0.6" (3 vote corrections) are correct.
- TODO OCR: single-vote codes are kept unchecked (Education >12 was right
  by luck); p1 abstract font still 17 [?] (model answers wrong lines);
  summary still LaTeX ($\pm$) and says "Week 6 to Week 12" for the
  week-12 change from baseline. Copying text from such PDFs loses the
  sign too - check signs on the page image.
- TODO OCR option: broken-font pages to a stronger vision model
  (qwen3-vl-plus, cloud, with confidentiality prompt) if many [?] remain.
- TODO OCR summary: strip LaTeX in code after the model; prompt must copy
  [?] exactly (summary dropped [?] before numbers: -0.3 shown as 0.3);
  week-12 change still labelled "Week 6 to Week 12".
- TODO OCR output: lines starting "- " or "* " (Table 2 minus, footnote
  marks) become Word bullets.
- TODO next chat: Writing .docx tables (reuse OCR reader); --report path
  .doc skip message; SR re-check on qwen3-vl-plus against the PDFs.


## Session 36 - 2026-11-09 - branch v2.6-ocr-editor

- Session-opening checklist, all four items run: 1 test count 988 = README
  line 7. 2 56 RESOLVED_ISSUES rows (pattern `^\|\s*(\d+)\s*\|`), no `(#N)`
  in README.md; `#(\d+)` had found only 5, so checklist item 2 now names
  the row pattern. 3 Open Issues = README Known Issues (#2 Medium, #3 Low).
  4 LaTeX claim confirmed: only the prompts asked for plain symbols, there
  was no cleanup in code (SYNOPSIS_PROMPT did not ask at all).
- CI on draft PR #4: both jobs 988 passed (44 / 57 warnings).
- 911cb5e: HANDOFF tidy: Current State to Session 36 with an OCR row,
  new "Next work" list, checklist item 2 pattern.
- Next work item 1 DONE: `strip_latex()` in `pipelines/ocr/output.py`.
  Known commands become Unicode (\pm ±, \geq ≥, \rightarrow →, ^\circ °,
  \% %, Greek letters ...). A command is matched as a whole name, so \le
  never matches inside \leq. `$...$` is removed only when everything
  inside converts. Money ("$5"), [?] and unknown commands are not changed.
  Used on the AI summary in `write_summary` and `write_record`; OCR page
  text is not touched (it is the checked copy of the source).
  Tests: 17 in tests/test_ocr_output.py, failed before the fix
  (AttributeError; `$` still in the SUMMARY .md). Suite: 988 -> 1005
  passed, 10 deselected.
- Not yet checked: a real menu-8 run on Ang to look at the SUMMARY.
- Lesson: the first tidy paste overwrote the Session 35 "TODO SR" block,
  and the second paste duplicated Next work. Both were caught before
  commit by the diff stat (+67/-34 against about +50/-15 expected) and by
  counting the anchors. Check both after any large paste.
- Next work item 2 DONE in code: `KEEP_RULES` in engine.py (copy every
  [?] exactly; keep each change value with the reference point the text
  gives; never make up a time span), added to SUMMARY_PROMPT,
  SYNOPSIS_PROMPT and PART_PROMPT. SYNOPSIS_PROMPT now has PLAIN_SYMBOLS
  too. Evidence (vote_test_2026-11-09, run before the fix): the SUMMARY put
  7.3 ± 9.2 vs −5.4 ± 13.5 under "Week 6 to Week 12". The record's Table 2
  row is "Week 12 change‡" with footnote "‡ Change in reference to
  baseline measurement", so it is baseline to week 12. That SUMMARY kept
  every sign, because the body text repeats the numbers with signs filled.
  The abstract's [?] (e.g. `versus [?]10.2`) has no such backup, so the
  rule stays. Tests: tests/test_ocr_prompts.py (7; all failed before the
  fix with AssertionError; they check keywords, not exact wording).
  Suite: 1005 -> 1012 passed, 10 deselected.
- Seen in the same SUMMARY, not fixed: `strip_latex` leaves `$P = 0.8$`
  and `$P = 0.005$` as written (no backslash inside, so it is treated
  like money); "decrease of −10.2" is a double negative.
- `$P = 0.8$` FIXED: `strip_latex` now removes the dollar signs when the
  text between them is one letter, then = < > ≤ or ≥, then a number
  (`$P = 0.8$` becomes `P = 0.8`, `$n = 15$` becomes `n = 15`). Money is
  unchanged (`$5 and $10`, `from $5 < $10`, `$5 = $5`): the text after the
  first $ starts with a digit, so it can't match. Tests: 8 in
  tests/test_ocr_output.py (the 5 statistic cases failed before the fix
  with AssertionError; the 3 money cases passed before and after). Suite:
  1012 -> 1020 passed, 10 deselected. CI on 2f4cbd3: both jobs 1012 passed.
  Still open from that SUMMARY: "decrease of −10.2" (double negative).
- Real run `s36_check` (menu 8, ollama gemma4:e4b, Ang 2010) confirmed
  all three Session 36 fixes: SUMMARY has `±` and `(P = 0.8)`, no `$`;
  `[?]20.2`, `[?]14.9` and `[?]8.9` copied exactly; heading is "Baseline
  to Week 12". Every summary number checked against page 4 / Table 2.
  19 [?] left (page 1: 17), same as Session 35.
- Page 1 looked one line shifted in FILL_DEBUG, but that is not a bug:
  `refused` stores the answer given under each line's number, while
  `fill_lines` matches answers by content (engine.py docstring, lines
  306-311). Lines are refused because the model drops signs (`5.4` for
  `[?]5.4`); `+/-`, `>=` etc. are already normalised (`_SAME_SIGN`).
  A wrong sign (`>` for `=`) on a one-[?] line passes `_accept`; only
  the document vote catches it.
- Why the vote left page 1's [?] is not identified: FILL_DEBUG (68
  lines) holds only refused answers, and the run window was closed.
  Possible causes: under VOTE_MIN votes, under VOTE_SHARE agreement, or
  two codes of one font with the same sign. TODO: write the vote log
  lines to FILL_DEBUG too.
- TODO: the warning in `_vote_pages` says "AI changed other text on
  those lines", but a [?] can also be left by a dropped sign or a vote
  send-back. Reword to "could not be confirmed - check against the PDF".
- Next work item 3 confirmed in this run: footnotes `* Values are...`
  (Table 1) and `* NFR = ...` (Table 2) become list items in the record
  .docx. New, cosmetic: the SUMMARY .docx shows nested bullets as
  `- *   CBT: ...`.
- Next work item 3 re-checked on `s36_check`: the record .docx page text
  was already right. All `* ` / `- ` lines, including the footnotes
  `* Values are...` and `* NFR = ...`, are `Normal` paragraphs, word for
  word. They only look like bullets in the record .md viewer, and that
  file's text is also correct.
- The real problem was the AI summary: `write_summary` and the Summary
  section of `write_record` wrote its Markdown as literal text
  (`*   **Title:** ...`). FIXED: `_add_markdown()` in output.py turns
  # headings, * / - / + bullets (2 levels: `List Bullet`,
  `List Bullet 2`) and **bold** into Word formatting. Record summary
  headings start at level 4, below "Summary" (2) and the page headings
  (3). Page text never goes through it. The .md files are unchanged.
  Tests: 2 new in tests/test_ocr_output.py; suite 1020 -> 1022 passed,
  10 deselected.
- Open choice (not done): wrap each page's text in the record .md in a
  code fence so Markdown viewers show it word for word.
- `[?]`-left warning reworded (engine.py `_vote_pages`): "(AI changed
  other text on those lines)" -> "(could not be confirmed) - check
  against the PDF". A [?] can also be left by a dropped sign or a vote
  send-back, so the old text blamed the wrong cause. Test:
  tests/test_ocr_warnings.py (new); suite 1022 -> 1023 passed, 10
  deselected. CI green on 4039254 (1022 both jobs).
- FILL_DEBUG now also saves the document-vote and [?]-left lines
  (engine.py `_process_file`): `_vote_pages` gets a wrapper that still
  logs to screen and keeps a copy; the file ends with a
  "--- Document vote and warnings ---" section. The file is written when
  there are refused lines or vote lines (before: refused lines only).
  Next real run shows why each [?] was left without rerunning.
  Cosmetic, not changed: the screen line "AI answers for refused lines:
  <file>" also prints when the file holds only vote lines.
  Test: tests/test_ocr_warnings.py (+1); suite 1023 -> 1024 passed,
  10 deselected. CI green on aa668ae (1023 both jobs).
- Real run `s36_vote` (menu 8, ollama gemma4:e4b, Ang 2010), first run
  with vote lines in FILL_DEBUG: 7 [?] left (s36_check: 19; same PDF and
  model, so the count varies run to run with the model's answers).
  Per page: p1 23 [?], vote filled 14, 5 left (abstract minus signs
  before 10.2, 5.4, 20.2, 14.9, 8.9); p2 6, 2 filled, 1 sent back, 1
  left (`FIQ pain score [?]3`); p3 30, 1 filled + 1 corrected, 1 sent
  back, 1 left (`Education [?]12 years`); p4 77, 32 filled, 0 left;
  p5 3, 0 left. Vote fills checked against Table 2 / page 4 were right.
- Page 1 cause identified (too few votes): in the abstract only `−10.8`
  passed `_accept`, so its font code had 1 vote (< VOTE_MIN 2). It is
  kept unchecked, not copied. A live example of Next work item 4.
- FIXED: `strip_latex` left `($\text{mean} ± \text{SD } -0.3 ± 2.2$ ...)`
  in the summary. `_LATEX_TEXT` now unwraps \text, \textrm, \textit,
  \textbf, \mathrm, \mathit, \mathbf, \operatorname inside $...$ and
  squeezes double spaces; a span with an unknown command still stays.
  Test: tests/test_ocr_output.py (+1); suite 1024 -> 1025 passed,
  10 deselected. CI green on 0e09d81 (1024 both jobs).
- Not fixable in code: the "Week 6 to Week 12" heading came back despite
  KEEP_RULES (the prompt lowers the risk, the small model does not always
  follow it). User caveat: check summary time spans against the tables.
- Idea, not done: fill answers also contain LaTeX (`$\pm$` despite
  LINES_PROMPT), and `_FILL` refuses `$` and `\`. Converting LaTeX in the
  answers before `_accept` would be safe (`codes_agree` still applies).
- Next work item 4 DONE in code (option 3, chosen by the user): a fill
  whose font code has a single vote (in `keep`, not in `agreed`) stays,
  but `_vote_pages` logs "page N: K fill(s) confirmed only once (−10.8)
  - check against the PDF". Each fill is shown with up to 8 characters
  of the text after it, so the user can find it in the PDF. The line goes
  to screen and FILL_DEBUG (via the vote wrapper). Not yet in the record
  .docx/.md: decide separately. Options 1 (keep silently) and 2 (send
  back to [?]) were rejected: 1 hides the risk, 2 loses correct fills
  such as `−10.8` in s36_vote.
  Tests: tests/test_ocr_warnings.py (+2); suite 1025 -> 1027 passed,
  10 deselected. CI green on d224006 (1025 both jobs).
- Tesseract test (post-merge experiment, nothing in code yet).
  Tesseract 5.5.0 is installed at C:\Program Files\Tesseract-OCR but not
  on PATH (pytesseract raised TesseractNotFoundError until tesseract_cmd
  was set). Mac: `brew install tesseract` -> /opt/homebrew/bin (Apple
  Silicon) or /usr/local/bin (Intel). Lookup order to build:
  TESSERACT_CMD in .env -> PATH -> usual install folders -> clear
  message, skip, keep [?].
  Ang pages at 300 dpi, the 7 [?] left in s36_vote: abstract minus signs
  before 10.2, 5.4, 20.2, 14.9, 8.9 read as `—` (all right); `pain score
  [?]3` and `Education [?]12` read as `>` (right: the user checked the
  PDF at 400%; the AI's fill was wrong and safely refused). But `±` was
  read as `+` everywhere, and real `≥` (p2 "score ≥2", p3 "score ≥10",
  p4 "score ≥10") as `=`.
  Design: trust a Tesseract fill alone only for minus (`—`/`–`/`-` ->
  `−`; add `—` to `_SAME_SIGN`). `=`, `>`, `<`, `+` count only when the
  AI fill or the document vote agrees. Fill per [?], not per line, so a
  `+` in a `±` spot never comes in. Expected on s36_vote: 7 left -> 2.
- Check (SR TODO): `relevance_screener.py` imports pytesseract, but
  tesseract.exe is not on PATH on the dev machine. Find out whether that
  path fails or is silently skipped.
- Version set to 2.6.0 for the PR #4 merge (user's choice): README.md
  line 6, main.py VERSION (line 146), pipelines/__init__.py __version__
  (was stale at 2.3.0), CLI .bat lines 4/160, Mac .sh lines 4/19. No
  test checks the version; suite still 1027 passed, 10 deselected.
  Mac launcher exists (scripts/macos/Mac_kcMedicalResearch_CLI.sh), so
  Mac is supported. Post-merge items collected as Next work item 9.
  After merge: update the branch row (main = new merge commit).
- PR #4 merged 2026-11-09 as merge commit bcd42d9 (user chose "Create a
  merge commit" so the branch commit IDs cited in this log stay valid).
  Local main fast-forwarded fa4edb9..bcd42d9 (63 commits, Sessions 33-36).
  Suite on main: 1027 passed, 10 deselected. CI on main green, both jobs:
  test 1027 passed (44 warnings), test-local-pins 1027 passed (57 warnings).
  Current State rows Tests / Branch / CI updated to bcd42d9; OCR mode row
  no longer says "branch only". v2.6-ocr-editor (106c9ef) is fully merged
  and kept for now.
- Branches deleted 2026-11-09 (user's choice), after `git branch -a --merged
  main` listed both and `git log main..v2.6-ocr-editor` was empty:
  v2.6-ocr-editor (106c9ef) and the older v2.5-major-updates (1de797a),
  local (`git branch -d`) and GitHub (`git push origin --delete`), then
  `git fetch --prune`. Only main is left. All commits stay in main's
  history, so the commit IDs in this log are still valid. Branch row updated.

## Session 37 - 2026-11-09 - branch v2.7-sr-fixes

- Docs: Next work rebuilt (Session 36 items closed); OCR row [?] count
  marked run-dependent; corrections added to the 2026-09-02 and Session 28
  notes; Durable Lessons footer fixed.
- Decided: one-file OCR run writes no SUMMARY; output is the filled text
  reproduction only (Next work item 1). Single-vote fills: option A (stay
  [?]) or B (fill + yellow) still to choose. Agreed: Tesseract as second
  reader (item 2), SR reads through the OCR reader after the
  QWEN_VISION_MODEL baseline (items 4-6), Writing reads through the OCR
  reader (item 8).
- Order changed at session open: SR first. Next work item 4
  (QWEN_VISION_MODEL in place of hard-coded qwen-vl-plus) and the baseline
  SR run on this branch; then Writing reader swap -> one-file TEXT output ->
  Tesseract -> SR reader swap (items 5-6).
- main = 82eba10 at session open (two docs-only commits after the bcd42d9
  merge). v2.7-ocr-text was planned last chat but never created.
- SR model rule (Next work item 4): providers.sr_default_model is now the
  only SR model table. Found while checking: a normal launcher SR run was
  never affected (main.py always passes --model), but a direct run of
  `python -m SOURCE_CODE.pipelines.sr.main --provider qwen` without --model
  used get_default_model -> QWEN_MODEL (text) and sent page images to it;
  two tests in test_sr_cli_model_resolution.py pinned that. The probe's
  --model defaulted to qwen-vl-plus (404 on the current key). Local .env
  has no QWEN_VISION_MODEL line, so runs use the code default qwen3-vl-plus.
  Tests: test_qwen_vision_model.py (9), test_sr_cli_model_resolution.py
  rewritten (+2), test_sr_default_model.py (+1). Suite 1027 -> 1039.
- SR baseline on qwen3-vl-plus (run 20261110_120707, override OFF, then restored).
  Papers: Ang 2010, Jensen 2012 (CBT-prefrontal), Karlsson 2015 (CBT-women),
  Lami 2018 (s10608-017-9875-4), McCrae 2019 (zsy234). All 5 screened INCLUDE 0.95.
  Values hand-checked against the PDF text layer (pymupdf):
  - Jensen: pooled 45.6/20.1 vs 57.8/21.9, N 19/15. 45.6 = mean AGE (p2); 57.8,
    20.1, 21.9 not in the PDF. True: Table 3 p7, Posttreat weekly pain VAS
    49 +/- 19 (CBT) vs 59 +/- 26 (controls), means and SDs per footnote.
    N randomised 25/18 (p1, Fig 1 p3); 40 in fMRI analysis (p5); per-arm N behind
    Table 3 not in text layer - provisional. Comparator = waiting list; PICO says
    placebo or active - screener included anyway (outcome False). Question for user.
  - Lami: pooled 4.8/2.1 vs 6.2/2.3, N 38/41; runs gave 4.8 / 3.2 / 4.2. 6.2 not in
    the PDF; quote does not match the PDF. True (Table 4 p12, = override): CBT-P vs
    UMC 7.35 (2.08) vs 7.40 (1.29), N 28/36. Pooled g = -0.63 was the only
    significant study; true values give an effect near zero.
  - Ang: means/SDs match Table 2; N 17/15 extracted, week-6 row says 15/13.
  - Karlsson: values plausible (post-treatment column); year/DOI/source blank.
  - McCrae: correctly excluded (within-subject means with SE).
  Old vs new (20260901_164801_without override vs 20261110_120707): old model got
  Ang N 15/13, Jensen 49.0(19.0) vs 59.0(26.0) N 25/18, Lami 7.35(2.08) vs
  7.4(1.29) right (Lami old flag single_run, N blank); qwen3-vl-plus got all wrong.
  Old model not recorded (likely qwen-vl-max via launcher); it now returns 404 on
  our key (Session 35), so no rollback. Cause = model regression; pipeline gaps
  pre-existed and were masked.
  New run: every wrong pooled value carried a mandatory flag (Jensen: no_majority
  x4 + table_shift; Lami: no_majority on both means); unflagged Ang/Karlsson means
  were right. Stage 4 only LOGS [MANDATORY] (_log_stage4_summary); the pooling
  decision is the try block in the effect-size loop (sr/main.py ~634-726), which
  never reads nondet_flag.
  Findings (no code yet):
  F1 source-quote warning does not stop pooling (Jensen).
  F2 quote check tests numbers against the model's own quote, never the PDF (Lami).
  F3 N can come from another row/timepoint than the means, unflagged (Ang).
  F4 mandatory nondet flag (no_majority/table_shift) still pools (Lami, Jensen).
     DONE on v2.8-sr-review-gate (decided Session 37: BOTH estimates).
     audit_logger.review_skip_reason(cell, override_fields): None = pool;
     str = "needs review: runs disagree (<flags>)". Passes only if every flagged
     field was overridden in study_overrides.yaml (apply() records
     override_fields; table_shift needs all four means/SDs). sr/main.py: gate
     before try; gated studies still get an effect size (included_in_meta False,
     skip_reason set) and go to review_rows; _log_review_sensitivity pools
     rows + review_rows as [SENSITIVITY] "for comparison only", right after
     _log_stage4_summary (before the < 2 studies abort). Primary estimate
     excludes them. Gated + missing N is reported as needs review, not missing N.
     Tests: tests/test_sr_review_gate.py (16). Not yet: sensitivity estimate in
     the Word/HTML report and forest plot; group-label no_majority cannot be
     cleared by an override (not overridable) - stays gated.
  F5 metadata fields blank (Karlsson).
  F6 each extracted number must appear in the PDF text; catches unflagged wrong N
     (Ang) and single_run rows. Needs the OCR reader (item 5): [?] -> "unverifiable".
  F7 regression fixture from hand-checked values (Lami, Jensen, Ang N).
  Order after PR #5: F4 gate DONE (v2.8-sr-review-gate, both estimates); next F7
     (regression fixture), then F6, then [SENSITIVITY] in the report, then local-first SR.
- F4 gate real run 20261110_174457 (qwen3-vl-plus, override ON): Lami runs
  disagreed (no_majority x2 + table_shift) but all six fields overridden ->
  pooled with reviewer values, g -0.03 (gate override path confirmed). Jensen:
  all 3 runs empty -> skipped "insufficient mean/SD/N"; flag reads "unanimous"
  (agreement on nothing - misleading); quotes are Table 1 baseline. Ang N 17/15
  again, own quote says 15/13 (F3). McCrae now INCLUDED g +0.01 but control quote
  is the CBT-P row while control_group = WLC: CBT-I vs CBT-P, wrong comparison;
  only majority flags, gate does not apply. [SENSITIVITY]: nothing to compare.
  F8 (new): quote-vs-field checks, no PDF needed - control/intervention quote arm
  label must match the group label; Ns in the quote must match extracted N.
  Question for user: waiting-list comparator (Jensen, Karlsson, McCrae) vs PICO
  "placebo or active".
- Decided Session 37 (user): waiting-list comparator INCLUDED, reported as a
  subgroup: waiting list (Jensen, Karlsson, McCrae) vs active/placebo (Ang, Lami).
  Needs: PICO comparator wording in prisma_criteria.yaml, comparator type per
  study (screener rationale or study_overrides field), subgroup estimate in
  Stage 4 and the report; warn when a subgroup has < 3 studies.
- OCR tools vs SR accuracy (Session 37 analysis): OCR reader fixes screening/RoB2
  on broken-font papers (Karlsson, McCrae - currently UNVERIFIED) and gives F6 a
  trustworthy text layer ([?] -> "unverifiable"). It does NOT fix the baseline
  extraction errors (Jensen wrong table, Lami invented, Ang N wrong row, McCrae
  wrong arm): those text layers held the right numbers; the model chose wrongly.
  Order: F7 fixture -> OCR reader in SR (item 5, with manual [?] rerun) -> F6 + F8
  -> waiting-list subgroup -> local-first SR.
- F7 DONE on v2.9-sr-fixture: tests/fixtures/sr_truth.yaml (hand-checked Ang,
  Jensen, Lami; Karlsson, McCrae checked: false) + scripts/sr_score_run.py
  <run id or folder> (scores meta_analysis_results.csv = pooled values after
  overrides; tolerance 0.1; exit 1 if a checked study is POOLED wrong/missing;
  notes manual overrides). Tests: tests/test_sr_score_run.py (9). Suite 1064.
  First scores: 1 Sep old model 2/3 fully correct, 0 pooled wrong (exit 0);
  baseline 20261110_120707 0/3, 3 pooled wrong (exit 1); gated run
  20261110_174457 1/3 (Lami via override), Ang N 17/15 pooled wrong (exit 1).
  Old model's Jensen N 25/18 supports the truth N. 1 Sep run POOLED McCrae with
  SDs 2.36/2.27 on a 0-100 scale (likely SE) - unscored; hand-check McCrae next.
- Comparator wording (decided Session 37, user): placebo, active comparator, or
  waiting list; waiting-list trials INCLUDED and reported as a subgroup.
  Updated on v2.10-sr-screening: SOURCE_CODE/pipelines/sr/config/prisma_criteria.yaml
  (comparator, nested under a section) and input/sr/pico_sample.json (comparator +
  formulator_output, 3 places). The old "Placebo or active comparator" could make
  the screener exclude Jensen, Karlsson, McCrae. Guarded by
  tests/test_sr_comparator_criteria.py (3 tests). New reviews: comparator is what
  the doctor types (main.py ~line 1600); a waiting-list hint there is still TODO.
- Screening/RoB2 plan (Session 37, agreed): screening reads OCR text with [?]
  filled -> rule checks first (RCT, comparator type: placebo/active/waiting list)
  -> 3-run AI vote, Ollama first, cloud only behind the warning gate -> split vote
  or low confidence = NEEDS REVIEW, never exclude -> exclusion reason quote checked
  against the OCR text -> reviewer-confirmed decisions saved in
  input/sr/screening_decisions.yaml; reruns reuse them and show what changed.
  RoB2: same pattern per domain (signalling answers with quotes, 3-run vote,
  rob2_decisions.yaml; tool proposes, doctor confirms). Then extraction on OCR
  text with number-in-text and arm-label checks (F6 + F8). NOTE: .gitignore
  ignores input/sr/* - decision files need a !-exception if they are to be tracked.
- Shared paper text (Session 37, v2.10-sr-screening): new
  SOURCE_CODE/pipelines/sr/src/utils/paper_text.py, get_paper_text(pdf, cache_dir)
  built on pipelines/ocr/reader.py. Text-layer page -> text; few lost symbols ->
  [?] kept and counted; broken-font page (ratio >= 0.05 AND >= 20 [?]) ->
  Tesseract; scanned page -> Tesseract; Tesseract missing -> warning, marks kept.
  Saved as <cache_dir>/<stem>.txt, no BOM; reruns reuse it (manual [?] fixes
  respected). tests/test_sr_paper_text.py (12 tests). NOT yet wired into
  screening/RoB2/extraction; no AI fill or Tesseract counter-check of [?] yet.
  Real-paper trial (no AI, PDF_RENDER_DPI 200): Ang 139 [?], Jensen 46 (mostly
  copyright signs), Lami 21 (lost "ti" ligature); Karlsson 8670 -> 0 (11 pages
  Tesseract, 25 s), McCrae 10378 -> 0 (15 pages, 30 s). Broken ratio per page:
  Ang/Jensen/Lami <= 0.013, Karlsson/McCrae 0.101-0.138 on every page.
  Finding: the old screener's _try_cmap_offset_decode (#18) "succeeds" on these
  two (offset +1) but leaves spaces lost and digits WRONG ("Submitted: 15 March,
  2018" -> "904M]rch+1/07"; Karlsson shift not uniform). Old screener therefore
  fed wrong numbers to the AI for Karlsson/McCrae; RoB2 had no decode at all.
  Tesseract got "Submitted: 15. March, 2018" right. Caution for F6/F8: Tesseract
  adds stray dots ("15. March", "approximately. 4 million") - check before
  extraction trusts numbers next to dots.
  Also: screening and RoB2 prompts take only the first 6000 chars
  (MAX_SCREEN_CHARS, MAX_ROB2_CHARS) - RoB2 likely never sees most of Methods;
  later step: send Methods/Results sections from the saved text.
- McCrae 2019 hand-checked (Session 37, user decided option C): multi-arm trial
  (CBT-I, CBT-P, WLC). CBT-I + CBT-P combined vs WLC (Cochrane Handbook 23.3.4):
  46.86 (24.06) n 57 vs 52.38 (24.04) n 28; morning pain VAS 0-100,
  post-treatment, Table 3 p9; N = completed post-treatment (Figure 1); evening
  pain not used; g about -0.23 (calculated). Both earlier runs were wrong (1 Sep:
  whole-sample SEs 47.14/52.67; 20261110_174457: CBT-I vs CBT-P, allocated N
  39/37). Entry in input/sr/study_overrides.yaml; sr_truth.yaml McCrae
  checked: true (scorer now 4 checked). Commit 58c02d9.
- Reviewer-entered data in the report (Session 37, user: "mentioned in the
  report"): report_generator.py (Word, under Methods) and html_report.py (under
  Data Extraction) list every study with override_fields / override_note, note
  in full (McCrae arms combined; Lami). Before this it was only in the log and
  extracted_data.csv. tests/test_sr_report_overrides.py (5 tests).
- Shared text in screening + RoB2 (Session 37, commit b3d804c): Stage 2 of
  sr/main.py calls get_paper_text once per PDF, saves input/sr/paper_text/
  <stem>.txt (git-ignored, hand corrections kept), screener and RoB2 get
  paper_text= and no longer reopen the PDF. First run 20261110_234448:
  Karlsson 24 s, McCrae 32 s (Tesseract, all pages broken font). Rerun
  20261111_001942: all 5 "reused saved text", [?] 139/46/0/21/0, files
  untouched, 5 INCLUDE. Scorer identical in both runs (no drift on scored
  fields).
- Launcher criteria write (commit afd90a3): SOURCE_CODE/main.py Step 3 now
  calls pipelines/sr/src/utils/criteria_file.write_criteria_if_changed -
  writes prisma_criteria.yaml only if the parsed content differs, no line
  wrapping (old yaml.dump wrapped the comparator at 80 chars and left the
  tree modified after every run). Verified: launcher printed "unchanged
  (same PICO)", file time and git status unchanged. tests/
  test_sr_criteria_write.py (7). OPEN: launcher still hard-codes
  inclusion_criteria [RCT, Adult participants] and exclusion_criteria
  [Non-RCT, Animal studies]; hand edits to those in the yaml would be
  overwritten on the next run.
- RoB2 overall rule (Session 37): rob2_tool.apply_rob2_overall on both
  paths - any High domain -> High; all 5 Low -> Low; all 5 assessed
  otherwise -> Some concerns; domains missing and none High -> Not
  assessed. Model answer kept in new column overall_model. Failed
  assessment is "Not assessed" (was "High"); html_report shows it in grey,
  not as a red High badge. Found because Ang had Missing data = High but
  overall "Some concerns" in runs 20261110_234448 and 20261111_001942.
  tests/test_sr_rob2_overall.py (9).
- Findings from runs 20261110_234448 / 20261111_001942 (still open):
  Ang N 17/15 (truth 15/13) in BOTH runs - consistent extraction error, not
  drift; quote in the same row says 15 and 13 -> F8. Jensen quotes Table 1
  baseline (60.5 +/- 4.0), means empty, skipped; flag says unanimous.
  Lami quote looks invented; McCrae control labelled WLC but quote is the
  CBT-P row (F8). RoB2 still sees only the first 6000 chars (MAX_ROB2_CHARS):
  justifications say "in the abstract/excerpt"; McCrae missing data "not
  reported" though Figure 1 has 27/30/28; McCrae randomisation Low on weak
  grounds (near-equal groups, registered).
- Running: desktop start.bat -> launcher -> SR runs
  "python -m SOURCE_CODE.pipelines.sr.main --pdf-dir input\sr --provider
  qwen --model qwen3-vl-plus --effect-measure SMD". Plain
  "python SOURCE_CODE\main.py" starts the CODING pipeline (--mode default).
  Console capture: Ctrl+A, Enter in the window, paste to
  reports\sr_run_console.txt (no log file is written to the run folder).
- NEXT (in order): (1) RoB2 gets Methods/Results sections of the shared
  text instead of the first 6000 chars (test first); (2) F8 quote-vs-field
  checks (arm label vs group label, Ns in quote vs extracted N); (3) F6;
  (4) [SENSITIVITY] and waiting-list subgroup in the report; (5) local-first
  SR.

## Session 38 - 2026-11-11 - branch v2.10-sr-screening (PR #8)

- RoB2 reads Methods + Results of the shared paper text instead of the first
  6000 chars (Session 37 NEXT item 1). New stdlib-only
  pipelines/sr/src/utils/paper_sections.py: rob2_text(text, limit,
  fallback_chars) -> (text, note). Sends the start of the paper (title +
  abstract, up to 1500 chars) + Methods + Results, within
  MAX_ROB2_SECTION_CHARS = 20000. Each section gets half; space one section
  does not need goes to the other. A heading is a line on its own (METHODS,
  2. Methods, Methods., Materials/Patients and methods); a structured-abstract
  label "Methods: ..." is not. Methods found more than once -> longest span
  wins. No Methods heading -> first MAX_ROB2_CHARS (6000) as before, never a
  failure. rob2_tool.py logs "[ROB2 TEXT] <file>: <note>" per paper.
- MAX_ROB2_CHARS = 6000 kept as the page-reading budget (lines 192/251,
  test_rob2_ocr_stops_when_budget_met). Prompt unchanged: it never said
  "excerpt" or "abstract"; those words in Session 37 justifications came from
  the cut text. Screener cut (relevance_screener.py, MAX_SCREEN_CHARS) unchanged.
- Tests: tests/test_sr_paper_sections.py (23; 21 errored on the missing module
  and 2 failed on the 6000 cut before the code). Suite: 1106 -> 1129 passed.
- Committed as 908f889; CI green on PR #8 (1129, both jobs).
- Real saved texts (input/sr/paper_text/, all 5 papers) checked with a
  read-only script. Jensen (fMRI) heading "2. Methods and material" was not
  recognised (fell back to 6000); METHODS_RE now also accepts
  "Methods and material(s)/patients/subjects/participants". At 20000 the half
  split dropped every 'drop' mention (McCrae 8/8) and the intention-to-treat
  text (Karlsson, Lami, McCrae): MAX_ROB2_SECTION_CHARS and the rob2_text
  default raised to 50000. All 5 papers now send whole Methods + Results
  (Ang 15236, Jensen 30545, Karlsson 27753, Lami 28670, McCrae 48005 chars;
  McCrae ~12k tokens). Words still not sent are outside Methods/Results and
  not RoB2 facts (withdrawal reflex, cited titles, pain behaviour), except
  Lami line 1897 (Discussion, intention-to-treat): no Limitations section
  added; checked by hand at the rerun (Next work 7a).
- Tests: +4 (3 reversed heading variants, default limit >= 48000; 4 failed
  before the code). Suite: 1129 -> 1133 passed.
- Not yet verified: RoB2 rerun on the real papers (Next work 7a).
- 306d838 pushed: "Methods and material(s)" headings, limit 50000; PR #8 CI
  green, 1133 passed, both jobs.
- Rerun 20261111_081840 (console.txt in the run folder): [ROB2 TEXT] counts
  match the read-only check (Ang 15236, Jensen 30545, Karlsson 27753,
  Lami 28670, McCrae 48005). All overall stay Some concerns. Methods-based
  answers improved (Karlsson randomisation Low: ranuni + sealed opaque
  envelopes; Jensen outcome Low: blinded assessor). Weak spots in 7a/7c.
- Registration IDs did not reach RoB2: Ang NCT00965601 (abstract, past the
  1500-char start), Karlsson NCTO1004458 (letter O) + end matter. rob2_text now
  adds lines matching NCT/ISRCTN/clinicaltrials.gov if not already sent
  (max 500 chars). A bare "registered" does not match. Added: Ang 1,
  Karlsson 3, McCrae 1; Jensen and Lami have none. +4 tests, 1137 passed.
- de15a59 pushed: registration lines sent to RoB2. PR #8 CI green, 1137
  passed, both jobs.
- Scorer saves its report: scripts/sr_score_run.py also writes
  <run folder>/score.txt (same text as the screen, UTF-8 no BOM, LF; replaced
  on rerun; nothing written when the folder is not a run). The screen ends
  with "[SCORE] saved <path>" (not in the file). +3 tests in
  tests/test_sr_score_run.py. 20261111_081840 scored: Ang n 17/15 vs truth
  15/13 (WRONG, POOLED), Jensen not pooled (mean/SD missing), Lami and McCrae
  ALL MATCH via study_overrides, Karlsson not hand-checked.
- assets/ is back on purpose: desktop shortcut icons (icon_AI_kcMedicalResearch,
  icon_input, icon_output, icon_reports; .ico for Windows, .png for Mac).
  tests/test_no_streamlit.py no longer lists icon_AI_kcMedicalResearch.ico
  as deleted; logo_AI_kcMedicalResearch.png stays on the list. 1140 passed.
  Icons committed in 222e779: ico rebuilt from the png (16-256 px), ~0.9 MB
  instead of 15 MB.
- c6b188f (score.txt) and 222e779 (icons) pushed; PR #8 CI green at 222e779,
  1140 passed, both jobs.
- Rerun 20261111_114651 (console.txt and score.txt in the run folder):
  [ROB2 TEXT] Ang 15297 (+1 registration line), Jensen 30545, Karlsson 27919
  (+3), Lami 28670, McCrae 48125 (+1). All 25 domain labels and 5 overall
  the same as 20261111_081840 (all Some concerns). Score unchanged. The model
  ignores sent registration and ITT lines -> 7c (prompt).
- 75915e0 pushed (HANDOFF rerun findings).
- Correction: RoB2 never saw more than 6000 chars. _call_with_text cut every
  text with [6000, 3000] (only the empty-answer retry needs a shorter text).
  The [ROB2 TEXT] "sent N" counts were what rob2_text built, not what the
  model got; the wiring tests captured text before the cut, so they passed.
  Runs 20261111_081840 and 20261111_114651 therefore saw abstract + about the
  first 4500 chars of Methods only. Fixed: first try sends the whole text,
  the retry after an empty answer is cut to MAX_ROB2_CHARS; new log line
  [ROB2 SEND] attempt n: X of Y chars. tests/test_sr_rob2_send.py (4) checks
  the text at client.chat.completions.create. Comment at rob2_tool.py top
  updated. 1144 passed.
- 5907fae pushed; PR #8 CI green, 1144 passed, both jobs. Rerun
  30545 / 27919 / 28670 / 48125 chars, no retry. 7 domain labels changed vs
  20261111_114651: Ang and Jensen deviations + reported_result -> Low;
  Karlsson missing_data + outcome_measurement -> Low; Lami missing_data ->
  High (Methods line 501: per-protocol analysis; completed 34/38/41 of 42),
  so Lami overall High by the domain rule (model said Some concerns).
  Registration IDs cited, McCrae ITT seen, label now "Ang 2010". Score:
  Ang n WRONG as before; Jensen n WRONG 19/15 vs 25/18; Karlsson not pooled
  (table_shift), so 3 studies pooled instead of 4 -> 7e.
  superseded: Methods line 501 says per-protocol.
- Overrides vs validity: the review result stays valid (reviewer-checked, values
  traced in override_note); the AI accuracy check was circular for Lami/McCrae
  -> 7f. test_extraction_regression_fixtures.py comment "Lami means stable,
  only Ns drift" is outdated (121950: means no_majority 3.8/none/3.2).
- 7k: Ang excluded by the reviewer (exclude_from_meta), reason shown in the
  report; run 20261111_190839 pools 3. CI green at e4e97b8 (1157). 1164 passed.
- 7n(e) + 7m: report Reason cell reworded (plain_skip_reason, statistical
  reasons verbatim); score report prints "POOLED: n of N studies". CI green
  at a56dc55 (1164). 1177 passed.
- 7h: fibromyalgia set moved to reference/sr_cbt_fibromyalgia/; sample config
  with <...> placeholders stops a direct run; empty overrides template. 1193 passed.
- 7f done: sr_score_run.py scores the AI's own values for overridden studies
  (_ai_overrides reads override_fields). Run 20261111_121950: AI alone 4
  checked, 0 fully correct. Lami AI N 38/41 vs 28/36, means 3.8/5.2 vs
  7.35/7.4 (sd_intervention 2.1 within tolerance of 2.08); McCrae AI N 37/37
  vs 57/28, means 47.14/52.67 vs 46.86/52.38, both SDs missing. Pooled
  SUMMARY and exit code unchanged. +5 tests, 1149 passed.
- b0b4ab9 pushed; PR #8 CI green, 1149 passed, both jobs. 7e: Ang (Ns only)
  and Karlsson overrides added; Karlsson hand-checked in the PDF (crude mean
  (SD), adjusted means have no SD; tertiary outcome) and set checked: true in
  sr_truth.yaml. Two tests relied on Karlsson unchecked:
  test_unchecked_and_unknown_studies_are_not_scored now marks a copy
  unchecked; baseline test now 5 checked, 1 fully correct. Count test renamed
  to five. Run 20261111_161320: 4 pooled; SUMMARY 5 checked, 4 fully correct,
  0 wrong AND POOLED; AI alone 5 checked, 1 fully correct (Karlsson). Lami AI
  means 4.2/5.8 this run (3.8/5.2 in 121950), truth 7.35/7.4.
- 7c prompt fix: Domain 4 rule + PICO outcome to RoB2; 7 tests, 1156 passed.
  Run 20261111_171313: outcome_measurement off Low for all five, Jensen
  overall High by the domain rule (model said Some concerns). Lami AI means
  3.2/4.1 (3.8/5.2 in 121950, 4.2/5.8 in 161320; truth 7.35/7.4).
- 46fbd9b pushed; PR #8 CI green, 1156 passed, both jobs. 7j High outright:
  1 test, 1157 passed. Run 20261111_175754: Domain 4 and overall High for
  all five, no other domain changed vs 171313; Ang not pooled -> 7m.
- PR #8 CI green at b32f4c4: 1193 passed, both jobs.
- Docs (Session 38 close): Readme/readme_sr_pipeline.txt added (user guide:
  how the SR pipeline works and how to use it). docs/sr/REVIEWER_GUIDE.md
  rewritten for reviewers (kept, not deleted: cited by 2 tests, 5 console
  messages, 6 README lines and flashcard-help.html). Section numbers 2.2,
  3.1, 3.5, 5, 6 kept; 2.2 still numbers 5 branches (doc-sync test passes).
  Updated: McCrae pooled from reviewer values (Table 3 p9, arms combined),
  Tesseract instead of the offset decoder, qwen3-vl-plus, review gate,
  exclude_from_meta, RoB2 checks (new 3.6), change vs final values, new
  2.3 (errors seen in the worked example).
- Checked against code at close: screening cuts at MAX_SCREEN_CHARS = 6000
  (relevance_screener.py 222); RoB2 sends Methods + Results up to 50,000
  chars (MAX_ROB2_SECTION_CHARS), first 6000 if no Methods heading, retry
  cut to 6000 - readme section 5 corrected to say so; sr_score_run.py
  writes score.txt itself (line 242-243, UTF-8 no BOM) -> old 7b done.
- 7g superseded by 7k (Ang excluded, so change-vs-final mixing does not
  arise). Next work renumbered 1-19 in plan order.
- Suite unchanged: 1193 passed, 10 deselected (docs only).

## Session 39 - 2026-11-12 - branch v2.10-sr-screening
- Jensen N in the truth fixture: sr_truth.yaml had 25/18 (randomised,
  n_status: provisional) while the reference override had 19/15
  (completed treatment, Fig 1 p3 = the N behind posttreatment Table 3),
  so sr_score_run.py marked a correct override WRONG. Truth now 19/15,
  n_status: inferred (Table 3 N is not stated in the text). Rule in the
  yaml header: N = N analysed at the reported timepoint, not randomised N.
  New tests/test_sr_truth_override_sync.py: for every checked study in
  both files, truth N must equal override N; prints the denominator
  (8 N fields, 4 studies; Ang unchecked). Failed before the fix on Jensen
  only. test_empty_cell_is_missing now expects MATCH for Jensen N (WRONG
  path still covered by the Ang 17/15 test). Regression fixture comments
  no longer call 25/18 "reviewer-verified". The scorer never reads
  n_status (it compares FIELDS only). Suite: 1215 -> 1217 passed.
- Item 4 (b)(c)(e): override_fields entries have three shapes
  (study_overrides.py): field(old->v) / field(absent->v) = changed,
  field(confirmed v) = reviewer agreed with the AI, bare names
  (first_author, year, exclude_from_meta) = no value. Only a changed
  value now counts as reviewer-entered data.
  Scorer (sr_score_run.py): parse_override_fields(); exclude-only (Ang)
  no longer prints "values from study_overrides.yaml"; confirmed fields
  are the AI's own values, so a confirm-only study gets "AI alone" lines
  and "reviewer confirmed the AI's values". Real run 20261112_222233:
  only Ang's line changed.
  Reports: new pipelines/sr/src/reporting/override_summary.py used by
  html_report.py and report_generator.py (same rule, counts cannot
  differ). Run 20261112_222233 would have said 5 of 5; now 4 of 5.
  Confirm-only studies named separately. Tests +8 (test_sr_score_run.py
  4, test_sr_report_overrides.py 4); Word tests confirmed failing on the
  old report_generator.py (git stash). Suite 1217 -> 1225. Commit 434e771.
- CI on 13a3a86: green, 1217 passed, both jobs; 57 warnings (44 before;
  unpinned versions, not investigated).
- Item 4 (d): not a bug. "[SENSITIVITY] no needs-review studies" was
  correct: Jensen passes the F4 gate because its override covers every
  flagged field ([AGREEMENT]), so it is pooled, not held back. Now
  [SENSITIVITY] names such studies: "Runs disagreed on Jensen (2012), but
  a reviewer overrode every flagged field, so it is not held back".
  main.py: resolved_by_override list, resolved= parameter. Tests +3
  (tests/test_sr_review_gate.py). Suite 1225 -> 1228.
- CI on 083539e: green, 1225 passed, both jobs, 57 warnings.
- Item 4 (a): Word report (report_generator.py) now has "Studies included
  in the review but not in the meta-analysis" after the Meta-Analysis
  paragraph: "N of M studies pooled", one bullet per left-out study with
  the plain reason (plain_skip_reason from html_report.py) and
  [Reviewer]/[Automatic]. main.py passes meta_audit to ReportGenerator.
  Tests +3 (tests/test_sr_report_overrides.py). Suite 1228 -> 1231.
  Item 4 is complete.
- CI on 8d5a44f: <paste result>.
- Item 5 (SR LaTeX check): DONE, no code change. Run 20261112_222233:
  no stray $...$ in pipeline outputs (5 CSV, 1 HTML, 2 TXT, 1 JSON,
  docx paragraphs + tables); pattern \$[^$\s][^$]{0,80}\$ confirmed on
  a positive example. The only hits were in uploads/zsy234.pdf (McCrae
  source paper): its text layer is a broken font, every character
  shifted down by one ("o]hmqdctbshnmr" = "painreductions", "$" = "%").
  Not LaTeX, but any text-layer read of McCrae gets garbage.
  Not checked: console (no log saved). Open question: no pipeline-made
  PDF report in the run folder although main.py calls
  PDFReportGenerator().generate( - where does it write, or did it fail?
- CI on ccc6e86: green, 1231 passed, 10 deselected, both jobs, 57 warnings.
- PDF report (open question from item 5): run 20261112_222233 had no PDF
  because WeasyPrint is not installed in .venv (ModuleNotFoundError),
  although pipelines/sr/requirements.txt lists weasyprint>=62.0.
  PDFReportGenerator fell back to HTML-only mode; the run summary printed
  only "PDF -> None" and the warning was lost (no log saved). Fix:
  result["pdf_error"] for both failure paths, pdf_summary_line() in
  pdf_report.py; main.py summary now warns "PDF -> NOT WRITTEN (<reason>)".
  Reviewer decision: no real PDF needed (HTML + DOCX), WeasyPrint stays
  uninstalled. tests/test_sr_pdf_report_status.py (4). Suite 1231->1235.
- CI on 858273e: green, 1235 passed, 10 deselected, both jobs, 57 warnings.
- Item 6a (stale RoB2 log text): DONE. rob2_tool.py OCR log no longer says
  "(prompt uses first 6000)" - stale since Session 38 (prompt = Methods +
  Results via rob2_text, up to 50000; [ROB2 TEXT] logs what is sent).
  tests/test_sr_rob2_log_text.py (2). Suite 1235->1237.
- CI on 9cd6dfc: green, 1237 passed, 10 deselected, both jobs, 57 warnings.
- Item 6 b/c/d (RoB2 run-to-run): DONE, no code change. 4 runs
  (20261111_175754, 20261111_190839, 20261112_161648, 20261112_222233),
  5 studies x 6 cells: 1 of 30 differed (Lami missing_data Some concerns in
  161648, High in the others); overall High for all 5 in every run
  (outcome_measurement High everywhere). The 11 Nov runs predate the
  Session 38 RoB2 text change. Decision: no N-run vote (N x RoB2 cost for
  one cell, overall unchanged).
  6b: the flow-diagram lines ARE in the text sent to RoB2 (checked with
  rob2_text on input/sr/paper_text). McCrae: sent "Completed post-treatment
  (n=27/30/28)", but the model quoted "Did not receive intervention
  (n=9/7/0)" and gave WLC 5. Lami: 5 and 11 put in the wrong arms
  (analysed 28/27/36 imply 6/11/5). Flattened flow-diagram columns lose
  the arm order; this is a model reading error, not a text-selection bug.
  A reviewer must check dropout numbers in RoB2 justifications.
  6d (Jensen 45.6 no_majority, Lami mean drift): extraction; already kept
  out by the F4 gate and fixed by overrides; no further action.
- CI on d39817e: green, 1237 passed, 10 deselected, both jobs, 57 warnings.
- Item 7 (screening reads first 6000 chars): DONE, no code change.
  Screening uses the shared paper_text (relevance_screener.py 122-123),
  then cuts to MAX_SCREEN_CHARS = 6000 (221-222). In the 5 paper_text
  files "random" is inside the cut for all 5; first "method" is after it
  for Jensen (7172) and Lami (8887). 4 runs: 20 of 20 INCLUDE.
  pico_outcome False for Jensen in all 4 runs (pain results in Table 3
  p7, beyond the cut) - only the flag, not the decision (prompt leans to
  INCLUDE). Decision: keep 6000 (screening runs on every uploaded paper;
  Methods + Results up to 50000 = ~8x tokens per paper). Revisit if a
  relevant paper is ever excluded on outcome. Minor: prompt label at
  line 225 says "first 8 pages" although shared text is cut by characters.
- CI on 263fc4c: green, 1237 passed, 10 deselected, both jobs, 57 warnings.
- Screening note: run 20261112_222233 left Ang pico_outcome empty (not
  True/False; rationale says no standard pain measure). Decision INCLUDE
  unchanged; Ang is excluded from pooling by reviewer anyway. No action.
- Item 8 (F8 N check): DONE. Branch 2 (number_not_in_quote) of
  _flag_suspect_source_quotes now also checks each arm's N: if the quote has
  candidate Ns (whole numbers 2-1500; not decimals, %, mean (SD) cells,
  m +/- sd, ranges, SF-36-style, numbers after Week/Month), the extracted N
  must be one of them. Ang 17/15 vs quote 15/13 now warns (it had no
  warning). Branch count stays 5; REVIEWER_GUIDE 2.2 branch 2 extended.
  source_quote_warning only logs, does not gate pooling.
  Not done: arm-label check (McCrae control quote = CBT-P row) - needs the
  paper's full arm list (only 2 labels known); revisit with item 10.
  tests/test_sr_quote_n_check.py (6). Suite 1237->1243.
- CI on 13af67d: green, 1243 passed, 10 deselected, both jobs, 57 warnings.
- Item 9 (F6, number must appear in paper text): NOT BUILT, by measurement.
  Offline trial on run 20261112_222233: AI values (old side of override
  field(old->new)) checked with _number_in_text against input/sr/paper_text.
  22 wrong AI values, 1 caught (Lami mean_control 5.1); the rest exist
  elsewhere in the paper (Jensen 45.6 = mean age; Lami 38/41 = baseline Ns;
  Karlsson other row/column; McCrae pooled time effect). 2 false alarms:
  Ang -20.2 / -14.9 are correct (Table 2) but not found in paper_text
  (cause not checked; minus-sign rendering suspected). Whole-paper presence
  is too weak; binding a number to its own quote (branch 2, F8) is what
  catches errors. Moved to item 10: with paper_text wired into extraction,
  branch 5 (verbatim_mismatch) can check quotes against the paper (today
  source_text=None, data_extractor.py ~2137).
- Item 10 (paper_text into the quote check, option A): extract_batch passes
  r["paper_text"] to extract_by_pdf_path and _extract_anthropic; branch 5
  (verbatim_mismatch) now runs on image runs with source_text = paper_text
  (was None, so never checked). New _quote_in_source(): tolerant token match
  (ignores case, punctuation, whitespace, [?], stray dots), plus numseq for
  table rows only (>= 4 numbers and numbers >= words; numbers in order within
  40 tokens, for tables stored out of order, e.g. Ang Table 2). Sentences
  never use numseq: a paraphrase that keeps the numbers still warns.
  Run 20261112_222233: warns Lami x2 (made-up "mean = 4.2 (SD = 2.1)"
  quotes) and Jensen control (override covers it); no false alarms (exact
  matching had flagged Ang x2, McCrae x2). Branch count stays 5. Extraction
  input (images vs text) not changed; options B/C need paid live runs.
  tests/test_sr_quote_vs_paper.py (5 tests). Suite 1248.
- CI on 3355f73: green, 1243 passed, 10 deselected, both jobs, 57 warnings.
- Item 11 (control-type subgroups, option C): new src/analysis/subgroups.py.
  Control type = reviewer's comparator_type in study_overrides.yaml
  (waiting_list / usual_care / attention_placebo; now in ALLOWED_FIELDS,
  bare name in override_fields so it is not counted as reviewer-entered
  data), else the extracted control_group label (WL/WLC/wait-list ->
  waiting list; UC/UMC/usual/TAU -> usual care; attention/placebo/sham).
  Unknown label or unrecognised reviewer value -> unclassified: listed by
  name, never pooled. Pooled rows only (Ang is excluded by the reviewer, so
  it is not in any subgroup). k = 1 -> "1 study - not pooled"; k = 2 ->
  pooled with "< 3" caution; pooling errors are reported, not raised.
  Plus an estimate excluding waiting-list trials. main.py logs [SUBGROUP]
  lines (not [SENSITIVITY]); Word and HTML reports get "Subgroups by
  control type" from the shared subgroup_report_lines(). Expected on run
  20261112_222233 data: waiting list k=3 (Jensen, Karlsson, McCrae)
  pooled; usual care k=1 (Lami) and excluding-WL k=1 not pooled; all
  classified from label. NOT yet seen in a real run (needs a paid run).
  Tests: test_sr_subgroup_comparator.py (8), test_sr_subgroup_wiring.py
  (4), test_sr_subgroup_reports.py (5). Suite 1265.
- CI on f9551e7: green, 1248 passed, 10 deselected, both jobs, 57 warnings.
- Item 11d: docs/sr/REVIEWER_GUIDE.md new section 5.2 (comparator_type:
  allowed values, unclassified, bare name, exploratory, not [SENSITIVITY]).
  Docs only; suite unchanged at 1265.
- CI on 776b3d9: green, 1265 passed, 10 deselected, both jobs, 57 warnings.
- Item 11c: second figure forest_plot_subgroups.png
  (ForestPlotGenerator.generate_subgroups in forest_plot.py); the main
  forest_plot.png is unchanged. Studies grouped by control type (matched
  by name to subgroup_summary), orange diamond per pooled subgroup, note
  text when not pooled, red overall diamond. Drawn in main.py Stage 5
  inside try/except (a drawing error warns, the run continues). Shown in
  the "Subgroups by control type" section of the Word and HTML reports
  (HTML embeds it as base64, "Figure 2"). No subgroups -> no figure.
  tests/test_sr_subgroup_forest.py (6), including the first real drawing
  test of the main forest plot. Suite 1271.
  Caught during the work: an edit dropped also_save_html=True from
  PDFReportGenerator.generate; main.py passes it, so the next run would
  have crashed at Stage 6. Only test_sr_pdf_report_status.py caught it.
  The Stage 6 calls in main.py are checked by text-matching tests only,
  not by a real call (possible later test: call the three generate()
  methods with main.py's exact keyword set).
- CI on 2c76ba5: green, 1265 passed, 10 deselected, both jobs, 57 warnings.
- Stage 6 call test (follow-up to 11c): tests/test_sr_stage6_calls.py (5)
  reads the keyword names of ReportGenerator().generate( and
  PDFReportGenerator().generate( from main.py (ast), binds them to the
  real signatures and calls both with fake data (WeasyPrint off, HTML-only).
  A keyword dropped from a signature, or a new main.py keyword without a
  fake value, now fails directly. Suite 1276.
- CI on dde4cd8: green, 1271 passed, 10 deselected, both jobs, 57 warnings.
- Readme/readme_sr_pipeline.txt rewritten: now explains the pipeline logic
  and the reasons behind each method (protocol, shared text, screening,
  repeated extraction, code checks, overrides, pooling gate, statistics,
  subgroups, RoB 2, audit), the accuracy evidence (truth file + scorer) and
  a comparison with a general cloud chat. User how-to belongs in
  Readme/flashcard-help.html, not in this file.
- CI on 05e55b7: green, 1276 passed, 10 deselected, both jobs, 57 warnings.

## Next session - start here (end of Session 39)
Branch v2.10-sr-screening, PR #8, suite 1276 passed, 10 deselected.
Session 39 closed items 4-11 (11e open). Job list, in order:
1. PR #8: decide whether to merge v2.10-sr-screening into main (main is
   ef66b9f, 1064 tests). Check CI on the PR head first.
2. Help page: move user how-to (starting a run, PICO prompts, overrides
   file location, reading the output folder) into
   Readme/flashcard-help.html; its footer is stale (v2.4.6, 401 tests,
   "DeepSeek default") - fix in its own commit.
   Old user-guide text to move: git show 05e55b7:Readme/readme_sr_pipeline.txt
   (section 1 = launcher PICO, comparator, Exclude_WaitList, criteria,
   rerunning the worked example; sections 2-6 how-to details).
3. 11e (needs a paid run): check [SUBGROUP] lines, the report section and
   forest_plot_subgroups.png. Expected on 20261112_222233 data: waiting
   list k=3 pooled; usual care k=1 and excluding-WL k=1 not pooled; Ang in
   no subgroup. Also confirm the item 10 quote check warns Lami x2 and
   Jensen control only, then rescore with scripts/sr_score_run.py.
4. Item 12: Ollama vision for SR (scripts/launcher.py BLOCKED_FOR_SR line
   198, checked at 487 and 532; allow only when
   ollama_models.model_capabilities lists "vision"). Start read-only.
5. Item 13: rerun the nondet probe before REVIEWER_GUIDE section 6 claims
   anything about run-to-run agreement.
6. Small: relevance_screener.py line 225 prompt label says "first 8 pages"
   but the cut is 6000 characters; launcher still hard-codes inclusion
   [RCT, Adult participants] / exclusion [Non-RCT, Animal studies].
- SR doc references fixed after the readme rewrite: REVIEWER_GUIDE cited old
  readme sections 1, 2, 5, 7, 8. Now Appendix A (worked example, rewritten
  as results), 3.2, 3.10, 4. Old section 7 (study_overrides.yaml when/how,
  field list) moved into REVIEWER_GUIDE section 5, with comparator_type
  added. The "AI alone 1 of 4" line now names the run (0 of 4 in
  20261112_222233).

## Session 40 - 2026-11-14 - branch v2.10-sr-screening

- Figure 2 (forest_plot_subgroups.png) redesigned at the user's request.
  Before: one block per control type, then the overall diamond; the
  "Excluding waiting-list trials" entry was never drawn. Now two panels:
  top = all pooled studies + overall estimate; bottom = the same studies in
  the same order with waiting-list trials taken off. A study whose only
  control is a waiting list has no comparator left: grey row, "wait-list
  control only - not in this estimate", no effect. Unclassified studies are
  greyed the same way ("control type unknown"). The bottom estimate is the
  existing subgroup_summary sensitivity entry (k=1 -> "1 study - not
  pooled").
- Decided (user, option A): a missing wait-list arm is NEVER filled in as 0.
  Setting the control mean to 0 turns the SMD into CBT score / SD (Jensen
  would go from g=-0.437 to about +2.2, calculated from Table 3). A wait-list
  arm is a measured arm (natural course), not zero.
- Code: forest_plot.py - new module-level build_panels(ma_result,
  subgroups) (what each panel shows, draws nothing); generate_subgroups
  rewritten to draw it. subgroups.py unchanged. html_report.py Figure 2
  alt text + caption: "Forest plot: all pooled studies and excluding
  waiting-list trials (sensitivity analysis)". The section heading and table
  "Subgroups by control type" are unchanged (they still group by control
  type). pipelines/sr/main.py: comment and [SUBGROUP] warning text.
- Tests: tests/test_sr_subgroup_forest.py +6 (two panels, order, wait-list
  rows have no effect, k=1 not pooled, k=2 pooled, unknown control marked);
  the caption test updated (failed first on the old caption).
  Suite 1276 -> 1282 passed, 10 deselected. Figure checked by eye from the
  test data (user: "looks good").
- Docs: REVIEWER_GUIDE 5.2 new paragraph (how to read Figure 2; check that
  each waiting-list trial's timepoint is the end of the waiting period);
  Readme_sr_pipeline.txt 3.9 and output list; README line 7.
- Changes to "Next session - start here":
  - Job 1 (PR #8 merge): held until this commit's CI is green. CI on
    a225885 (two docs commits after 05e55b7) was never confirmed.
  - Job 3 (11e): the expected figure is now two panels. On 20261112_222233
    data: top k=4 (Jensen, Karlsson, Lami, McCrae) with an overall diamond;
    bottom k=1 (Lami only), "1 study - not pooled", the other three grey.
    Also check that the Karlsson and McCrae timepoints are posttreatment
    (end of waiting period), as Jensen's is.
- New item (not built): trials with several control arms (e.g. CBT vs
  wait-list vs usual care) should keep CBT vs the non-wait-list arm in the
  bottom panel. Needs per-arm extraction (one control arm is stored per
  study today); goes with item 8's arm-list check.
- Working preference (user): open files with `code -g <full path>:<line>`
  and say "select lines N-M"; no keystroke recipes.

## Session 40 (continued) - 2026-11-14 - PR #8 merged; branch v2.11-sr-local

- Job 1 DONE: PR #8 merged into main as 8a8a42e (CI green on aa929ec:
  1282 passed, 10 deselected, both jobs). The PR was still a draft, so
  `gh pr ready 8` was needed first. Branch v2.10-sr-screening kept for now.
- assets/ is back on main (8 icons: icon_AI_kcMedicalResearch, icon_input,
  icon_output, icon_reports, each .ico + .png), merged with PR #8. Session 33
  had removed assets/ with the Streamlit UI. Decided (user): KEEP them, for
  desktop shortcuts only. No code uses them; do not delete them again.
- Filename case: git tracks Readme/readme_sr_pipeline.txt (lower-case r).
  Windows ignores case, git does not: `git add Readme/Readme_sr_pipeline.txt`
  staged nothing, with no error (hence aa929ec). Copy names from `git status`.
  The Session 40 block above writes it with a capital R.
- New branch v2.11-sr-local from 8a8a42e: item 12, SR local-first like OCR.
  Commit 1 (this one), the provider rule:
  - main.py: SR_PROVIDERS = OCR_PROVIDERS (ollama, qwen, openai);
    new sr_provider_error(mode, provider), called in run_cli (exit 1) and
    in the SR route (it replaces the DeepSeek "Continue anyway? [y/N]" block,
    which listed anthropic). sr_provider_warning (the Anthropic two-checks
    warning) removed: Anthropic is now refused for SR, so the warning could
    never be shown. No provider given -> no error; the SR route still
    defaults to qwen (_provider = provider or "qwen") until commit 2.
  - launcher.py: VISION_PROVIDERS removed; SR_PROVIDERS / BLOCKED_FOR_SR
    point at the OCR sets; SR help text and refusal message match OCR's;
    Ollama for SR skips the launcher model list (`not (is_ocr or is_sr)`),
    because the SR run must list only vision models itself, as ocr/cli.py does.
  - Tests: new tests/test_sr_provider_rule.py (9); test_launcher_model_picker.py
    SR tests (Ollama allowed, qwen/openai allowed, groq/deepseek/anthropic
    refused, sets equal to OCR's); test_sr_anthropic_warning.py now checks
    refusal and that the warning is gone (#61 guard kept). Suite 1282 -> 1295.
  - Docs: README line 7 and the Anthropic provider row; REVIEWER_GUIDE lines
    129, 243, 476, 480 (Anthropic limitations apply only to runs before
    Session 40).
- DO NOT MERGE v2.11-sr-local yet. Ollama now passes the provider check, but
  data_extractor.py line 224 still refuses it (vision_providers = qwen,
  openai, anthropic, groq), and screening / RoB2 are not wired to Ollama.
  Next commits (item 12):
  2. Extraction: Ollama images via providers.call_ollama_provider(images=...)
     (the OCR engine.py pattern); drop anthropic/groq from vision_providers;
     the SR run lists only models whose /api/show has "vision"; no local
     vision model -> offer pull or cloud (qwen default, openai) behind the
     [CLOUD] banner + typed "y". Check OLLAMA_CONTEXT 32768 fits 5 page images.
     SR default provider qwen -> ollama.
  3. Screening and RoB2 through the same call; rob2_tool.py OLLAMA_URL ->
     OLLAMA_HOST (one name).
  4. providers.py line 77: Ollama vision per model, not per provider.
  5. Docs that change once extraction works locally: README 128 ("Not for SR
     yet") and 363 ("An Ollama SR run ... fails at extraction"),
     readme_sr_pipeline.txt 386 ("A cloud vision model is needed for SR today").
  6. Item 12g, before calling local SR usable: gemma4:e4b on the reference set,
     N=3, field by field vs qwen3-vl-plus and the PDFs (sr_score_run.py).
- Not changed: flashcard-help.html footer (v2.4.6, 401 tests) is still job 2,
  in its own commit.

- Fix (CI red on PR #9, 6d61ed2): test_main_coverage
  test_sr_mode_never_reaches_choose_role failed on CI only. CI sets
  DEFAULT_PROVIDER=deepseek; parse_args filled --provider from it, so the new
  sr_provider_error refused an SR run where no provider was typed (dev .env
  says ollama, so it passed locally). Real bug: a user with that .env could
  not start SR. Now: parse_args sets ns.provider_explicit (--provider default
  None, then filled from DEFAULT_PROVIDER); run_cli refuses a TYPED provider
  that SR cannot use (exit 1), but replaces a .env default that SR cannot use
  with SR_DEFAULT_PROVIDER (qwen; commit 2 -> ollama), with one [i] line,
  before the cloud gate and the SR route. Other modes unchanged. Tests: 4 new
  in test_sr_provider_rule.py (they set DEFAULT_PROVIDER themselves). Suite
  1295 -> 1299. Lesson repeated from Session 29: a test that passes because
  of the dev .env proves nothing; set the value inside the test.

- Commit 2 (item 12): SR extraction on local Ollama.
  - data_extractor.py: provider list = ollama, qwen, openai (anthropic/groq
    refused); for ollama self.client = None and the vision, text and chat
    calls go to providers.call_ollama_provider (sets num_ctx from
    OLLAMA_CONTEXT; vision call decodes base64 to PNG bytes, max 5 pages).
  - main.py: SR_DEFAULT_PROVIDER = "ollama"; run_sr_launcher uses it and calls
    new sr_ollama_vision_error(model) before any AI call (no 'vision' in
    /api/show, or not pulled -> stop, tell the user to pull gemma4:e4b or use
    --provider qwen/openai).
  - pipelines/sr/main.py (direct run): --provider default ollama, choices
    ollama/qwen/openai.
  - Tests: tests/test_sr_ollama_extraction.py (16, call_ollama_provider and
    resolve_model faked). Suite 1299 -> 1315.
  - Docs: README Ollama row (128) and the "Noted, not fixed" Ollama item
    (FIXED); readme_sr_pipeline.txt 386.
- Known gaps after commit 2 (do NOT merge yet; for commit 3):
  - Screening and RoB2 on Ollama still go through the OpenAI-style /v1 URL
    (_openai_compat_creds, rob2_tool.py line 74, OLLAMA_URL). /v1 does not
    set num_ctx, so a long RoB2 prompt (up to 50,000 chars) can be cut
    silently. Route them through call_ollama_provider; settle on OLLAMA_HOST.
  - No cloud offer yet when no local vision model is pulled (OCR has one:
    ocr/cli.py _offer_cloud); SR just stops with the message.
  - A direct run of pipelines/sr/main.py --provider ollama skips the vision
    check (it lives in main.run_sr_launcher).
  - Ollama uses OLLAMA_TEMPERATURE (default 0.3), not the extractor's
    temperature: the N=3 vote may vary more than on qwen.
  - Dead code now: data_extractor._extract_anthropic (~line 2188) and the
    Stage 1 anthropic upload in pipelines/sr/main.py (~line 512). Remove in
    a later cleanup commit.
  - Item 12g still required before local SR is called usable: gemma4:e4b on
    the reference set, N=3, field by field vs qwen3-vl-plus and the PDFs.

- Commit 3a (item 12): SR screening and RoB2 on local Ollama.
  - relevance_screener.py: for ollama, screen_by_pdf_path calls
    providers.call_ollama_provider (max_tokens 1024, num_ctx from
    OLLAMA_CONTEXT) inside the existing 3-try loop; a RuntimeError from
    Ollama (empty answer or not reachable) counts as a failed try.
    Cloud providers unchanged.
  - rob2_tool.py: for ollama self.client = None; _call_with_text calls
    call_ollama_provider (max_tokens 2048). An "empty response" error is
    treated as an empty answer, so the retry cut to MAX_ROB2_CHARS (6000)
    still runs; other errors go up unchanged. _call_with_images refuses
    ollama (it is never called). _openai_compat_creds reads OLLAMA_HOST;
    OLLAMA_URL is no longer read anywhere - set OLLAMA_HOST instead.
  - Tests: tests/test_sr_ollama_text_stages.py (9; call_ollama_provider
    faked, urlopen and openai.OpenAI blocked, no network). Suite 1315 -> 1324.
  - Closes the commit 2 gap "Screening and RoB2 on Ollama still go through
    the OpenAI-style /v1 URL".
  - Difference to know: on Ollama, screening retries "not reachable" 3 times
    (waits 2 s + 4 s) before the paper becomes UNCERTAIN; RoB2 does not
    retry it and the error goes up at once.
  - Still open (commit 3b): cloud offer (qwen/openai, [CLOUD] + consent)
    when no local vision model is pulled; vision check in a direct run of
    pipelines/sr/main.py --provider ollama.
  - Cleanup commit (with _extract_anthropic and the Stage 1 anthropic
    upload): RelevanceScreener.__init__ still defaults to
    provider="anthropic", model="claude-opus-4-7" and always builds an
    Anthropic client.
  - DO NOT MERGE v2.11-sr-local yet; item 12g still required.

- Commit 3b (item 12): cloud offer and vision check on the direct run.
  - ollama_models.py: new sr_vision_error (moved from main.py, message
    unchanged); main.sr_ollama_vision_error is now a one-line wrapper.
  - main.py: run_sr_launcher(provider, model, confirm=None); run_cli passes
    confirm=lambda p: confirm_data_destinations("sr", p, ...) like OCR.
    When SR picked the Ollama model itself and it has no 'vision',
    sr_offer_cloud lists qwen/openai that have an API key (SR_CLOUD_KEYS =
    OCR CLOUD_KEYS; a test keeps them equal): number, then [CLOUD] + y.
    SR then uses _sr_default_model (qwen -> QWEN_VISION_MODEL). Enter, a
    wrong number, no y, no key or a typed --model -> message, SR not run.
  - pipelines/sr/main.py (direct run): --provider ollama runs
    sr_vision_error after resolve_model and stops (SystemExit) before any
    AI call; no cloud offer (retype with --provider qwen).
  - Tests: tests/test_sr_cloud_offer.py (12); test_main_coverage
    test_sr_mode_routes_to_launcher now also checks the confirm hook asks
    for mode "sr". Suite 1324 -> 1336.
  - Lesson: VS Code pastes replaced selected lines three times in this
    commit (ollama_models.describe deleted twice, the provider/model
    logger.info line in pipelines/sr/main.py once). The suite caught
    describe but not the log line. Edits now by PowerShell exact-text
    inserts; read git diff for unexpected '-' lines before committing.
  - Cleanup commit, add: the DeepSeek "Continue anyway?" block in
    run_sr_launcher (main.py ~1514-1538) is dead (run_cli refuses or
    replaces deepseek) and still lists anthropic.
  - DO NOT MERGE v2.11-sr-local yet; item 12g still required.

- Item 12g result (Session 40, 2026-11-14): local SR run 20261114_133303.
  - Setup: gemma4:e4b, N=3, OLLAMA_TEMPERATURE 0.3, OLLAMA_CONTEXT 64000;
    same 5 PDFs and PICO (pico_20261112_210735.json) as the qwen baseline
    20261112_210735 (qwen3-vl-plus); study_overrides.yaml = empty template.
    13:33-13:48 (15 min), nothing sent to the cloud, no out-of-memory.
  - Verdict: the local pipeline works end to end, but gemma4:e4b is NOT
    accurate enough for SR data. AI alone, hand-checked trials fully
    correct: gemma 0 of 4, qwen 1 of 4 (Karlsson). PR #9 stays a draft.
  - Per trial (gemma / qwen, AI alone): Jensen screened out / 6 of 6 wrong;
    Karlsson screened out / ALL MATCH; Lami 6 of 6 wrong (checked by hand,
    scorer saw "Kim") / 5 of 6 wrong; McCrae 6 of 6 wrong, not pooled /
    6 of 6 wrong. Ang: change scores -5.4 / -8.9 (reviewer excludes these).
  - Screening: gemma EXCLUDED Jensen and Karlsson (confidence 1.0) because
    CBT had no effect on pain. A null result still reports the outcome;
    in a real review this biases the pooled estimate. qwen: all 5 INCLUDE.
  - Lami: all 3 runs agreed (unanimous) and were wrong (baseline Ns 34/41,
    another scale 13.68 / 13.79), so the N=3 vote does not catch a wrong
    outcome choice. McCrae: n 37/37, SDs about 5 (truth 57/28, SDs ~24).
  - Every pooled row had a source_quote_warning (tripwire worked).
  - Bugs found (not fixed):
    a) The pooled row's author is the model's study_metadata.first_author
       ("Kim", 2011, likely from the reference list) although the pdf_auto
       lookup found Lami, 2017, DOI 10.1007/s10608-017-9875-4. A DOI
       lookup should win. Read data_extractor.py ~2156 and
       study_overrides.py ~204 first.
    b) sr_score_run.py matches the exact name: "Dennis C. Ang" is not
       "Ang", so Ang was not scored. Match on surname.
    c) The [SAMPLING] log line says temperature=0.0; Ollama really uses
       OLLAMA_TEMPERATURE (0.3). Known gap from commit 2.
    d) No code under SOURCE_CODE writes console.txt; the run folder has
       no log. The baseline's console.txt was not written by the pipeline.
  - Decide next session (pick before any code change):
    1) Screening and RoB2 local, extraction on qwen behind the cloud gate.
    2) Try a larger local vision model on the same reference set.
    3) Screening prompt rule: a null result still reports the outcome.
    4) Bug fixes a) to d).
  - DO NOT MERGE v2.11-sr-local yet (supersedes the 12g line above).

- Session 41 (2026-11-14, v2.11-sr-local): bug fixes 4a and 4b (12g note).
  - 4a: first_author / year precedence is now reviewer
    (study_overrides.yaml) > PDF lookup > model. data_extractor.py:
    study_overrides.apply runs before the PDF lookup (it fills metadata
    only when missing, so a reviewer's year used to lose to the lookup);
    _mirror_study_metadata lets the resolved top-level value replace a
    different model value in study_metadata (what the pooled row reads),
    logged as "[METADATA] ... from the model replaced by ...". New
    _same_meta_value: 2017 = "2017" = 2017.0, names case-insensitive.
    Trade-off: a wrong pdf_auto author guess now beats the model; the
    [METADATA] line and metadata_source "pdf_auto (verify)" flag it.
  - 4b: sr_score_run._find_truth: exact name first, then a whole word
    equal to one truth surname ("Dennis C. Ang" -> Ang); two matching
    surnames -> no guess. Re-score of 20261114_133303: Ang found (not
    hand-checked); "Kim" still unmatched (that CSV predates 4a).
  - Tests: tests/test_sr_metadata_precedence.py (new, 7) and
    tests/test_sr_score_run.py (+11). Suite 1336 -> 1354.
  - Still open: 4c (temperature log line), 4d (no run log), option 3
    (null-result screening rule), option 1 (extraction on qwen behind
    the cloud gate). PR #9 stays a draft.

- Session 41 (continued): option 3, null-result screening rule.
  - relevance_screener.py PROMPT: 5-line OUTCOME RULE above "The attached
    PDF is a candidate RCT": the outcome criterion means the trial MEASURED
    and reported the outcome; no effect / null / non-significant still
    meets it; never EXCLUDE on a null or unfavourable result. Both routes
    (screen_by_file_id, screen_by_pdf_path) use _prompt(), so one place.
  - Tests: tests/test_sr_screen_null_result.py (new, 3). Suite 1354 -> 1357.
  - This proves the rule is SENT, not that gemma4:e4b obeys it. Check:
    repeat the reference run; Jensen and Karlsson must be INCLUDE.
  - Still open: 4c, 4d, option 1. PR #9 stays a draft.

- Session 41 reference rerun (2026-11-14): local SR run 20261114_184026.
  - Setup: gemma4:e4b, N=3, OLLAMA_TEMPERATURE 0.3, OLLAMA_CONTEXT 64000;
    same 5 PDFs and pico_20261112_210735.json as 20261114_133303 and the
    qwen baseline 20261112_210735; study_overrides.yaml empty; 18:40-19:03,
    local, no cloud, no OOM. Code at e75b497 (CI green).
  - Option 3 passed live: screening 5 INCLUDE / 0 EXCLUDE (Jensen and
    Karlsson back in; Session 40 excluded them at confidence 1.0). One run
    at temperature 0.3: the rule can work, not proven that it always does.
  - Fix 4a passed live: [METADATA] replaced 'Kim' by 'Lami', 2011 by 2017,
    'Karin B. Jensen' by 'Jensen'. Fix 4b passed live: the scorer now finds
    Jensen, Karlsson, Lami and McCrae (4 checked).
  - Extraction: AI alone 0 of 4 fully correct; POOLED 0 of 5 (table_shift
    and no_majority flags kept every bad set out). Stage 4 stopped with
    < 2 usable studies; no new report (output/sr files are old copies).
    Correct: Karlsson n 24/24, Lami n_control 36. Every mean and SD wrong.
  - New bug (vote mixing): each field is voted on separately, so the chosen
    set can combine values no single run read. Karlsson: mean_control 48.8
    (run 1, other scale) with the rest ~3.6 from runs 2-3 -> g = -50.2.
    With no_majority the vote appears to take run 1's value (Jensen: all 3
    no_majority fields; confirm in code). Fix idea: vote on whole runs
    (one consistent set). Failing test first.
  - Jensen check: McCrae's truth values (46.86 / 52.38 / 24.06) appear
    nowhere in SOURCE_CODE, so no leak from code or prompts. Jensen runs
    read means [46.9, 52.4, 46.9] / [52.0, 65.0, 58.3], SDs 1.1 to 28.0;
    the quotes ('46.9 +/- 1.1') were not found verbatim. Treated as misread
    or invented; not yet checked against the PDF (pages 3 / 7).
  - RoB2: overall High for all 5 in both runs (domain 4: self-reported
    pain, participants knew their arm; expected). But gemma4:e4b domain
    labels contradict their justifications: randomisation High for all 5
    while the text describes adequate methods ('sealed envelopes, which
    meets criteria for high risk'); reported_result High for Ang and the
    Jensen PDF because results were 'clearly reported'; Jensen domain 4
    text argues High, label says Some concerns. Domain-level RoB2 from
    gemma4:e4b is not trustworthy. Fix idea: a prompt line defining High as
    high risk of bias (bad) plus a test, or RoB2 on qwen behind the cloud
    gate.
  - 4d: the Start-Transcript file reports/sr/rerun_gemma_console.txt was
    never created, so no transcript workaround. Fix in code: the pipeline
    writes its own log into the run folder.
  - Next code job (pick one, failing test first): vote mixing, RoB2 label
    definition, 4c (temperature log line), 4d (run log). Option 1 open.
  - DO NOT MERGE v2.11-sr-local yet. PR #9 stays a draft.

- Session 41 fix: vote mixing (mixed_runs).
  - data_extractor._vote_runs: each field is still voted on its own; if no
    single run holds every chosen numeric value, the vote adds the flag
    mixed_runs (NONDET_FLAG_MIXED_RUNS). Gap closed: majorities from
    different pairs of runs (e.g. 1+2, 1+3, 2+3) gave only ':majority'
    flags, no table_shift, and the F4 gate pooled a set no run read.
  - audit_logger: mixed_runs is a mandatory marker; review_skip_reason
    treats it like table_shift (pooled only when a reviewer overrides all
    four means/SDs).
  - html_report: own sentence ('the chosen numbers came from different
    repeated readings; no single reading had them all'); main.py Stage 4
    [AGREEMENT] header names mixed_runs.
  - Unchanged: no_majority keeps run 1's value (pinned by
    test_agreement_no_majority_flags_and_keeps_first); ':majority' alone
    is still pooled.
  - Tests: tests/test_sr_vote_mixed_runs.py (14); suite 1357 -> 1371.
    Its main_mod fixture drops the rob2_tool stub so the file passes alone.
  - Trade-off: a run that left a voted field empty cannot be the single
    run, so a few extra mixed_runs flags are possible (never a wrong pool).
  - Still open: RoB2 label definition, 4c, 4d, option 1.
  - DO NOT MERGE v2.11-sr-local yet. PR #9 stays a draft.

- Session 41 fix: RoB2 label definition (prompt only).
  - rob2_tool._ROB2_RULES: new first rule - labels mean RISK OF BIAS, not
    study quality ("Low" = low risk, "High" = high risk); concealed random
    allocation with no worrying baseline imbalance -> Domain 1 "Low";
    result reported as pre-specified -> Domain 5 "Low"; "clearly reported"
    is never a reason for "High"; the label must match its justification.
  - Why: rerun 20261114_184026 - gemma4:e4b rated randomisation High for
    all 5 while describing adequate methods, and reported_result High
    because results were "clearly reported".
  - Tests: +3 in tests/test_sr_rob2_prompt.py; suite 1371 -> 1374. They
    prove the rule is SENT, not that gemma4:e4b obeys it. Verify with a
    reference rerun: randomisation Low for adequately randomised trials.
  - Unchanged: Domain 4 self-report rule and apply_rob2_overall (any High
    -> High), so overall stays High for these self-reported pain trials.
  - Still open: 4c, 4d, option 1.
  - DO NOT MERGE v2.11-sr-local yet. PR #9 stays a draft.

- Session 41 fix: 4c and 4d (logging).
  - 4d: pipelines/sr/main.py attach_run_log(layout.project) right after
    SRProjectLayout writes every log line to reports/sr/<run_id>/run.log
    (same format as the console); detach_run_log after the last
    'Results ->' line. A second attach removes an older run-log handler,
    so the early returns (main.py ~622 and ~899) never make a later run
    write into an old folder.
  - Limit: lines logged before the run folder exists (provider check,
    vision check, config errors) are not in run.log; main logs the run
    log path and provider/model again right after attach.
  - 4c: providers.ollama_temperature() (OLLAMA_TEMPERATURE, default 0.3)
    is used by call_ollama_provider and by the [SAMPLING] line on Ollama
    (qwen/openai still show SR_EXTRACT_TEMPERATURE).
  - Found, not fixed: [SAMPLING] logs seed=42 but call_ollama_provider
    sends no seed, so Ollama runs are not seeded.
  - Tests: tests/test_sr_run_log.py (6); suite 1374 -> 1380. Tests that
    call the real main() stop before the run folder; no run.log was
    written under reports/sr.
  - Still open: option 1; reference rerun to check RoB2 labels, mixed_runs
    and run.log.
  - DO NOT MERGE v2.11-sr-local yet. PR #9 stays a draft.

- Session 41 tidy (2026-11-14): empty SOURCE_CODE/docs; two old Readme files.
  - Cause: utils/path_utils.py put doc_dir (SOURCE_CODE/docs) in the
    _ensure_directories list; PATH_MANAGER = PathManager() runs on every
    import, so the empty folder came back after aa0f210 removed it.
  - Fix: doc_dir taken out of the mkdir list (line 56). The attribute and
    get_mode_reference_path stay; they only build a path. Folder deleted once.
  - Found, not fixed: pipelines/writing/writing.py line 88 reads
    SOURCE_CODE/docs/modes/writing.md/<track>, which never exists (dead read).
  - Removed from repo: Readme/RESOLVED_ISSUES.md, Readme/HANDOFF_archive_pre_S19.md.
    Local copy: D:\AI_kcMedicalResearch_backups\2026-11-14\Readme\ (SHA256 checked).
    Read from git: git show 2923cc3:Readme/<name>. HANDOFF lines 4-5,
    checklist item 2 and README Known Issues now point there.
  - Issues closed from Session 41 on are recorded in session notes like this one.
  - Tests: +2 in tests/test_path_utils_dirs.py; suite 1380 -> 1382, 10 deselected.
  - DO NOT MERGE v2.11-sr-local yet. PR #9 stays a draft.

- Session 41 reference rerun 2 (2026-11-14): local SR run 20261114_202253.
  - Setup: gemma4:e4b, N=3, OLLAMA_TEMPERATURE 0.3, same 5 PDFs, pico_20261112_210735.json,
    0 overrides, code 2923cc3. 24 min (20:22-20:46), no cloud, no OOM.
  - Live pass: 4d run.log written (180 lines, Stages 1-4); 4c [SAMPLING] temperature=0.3;
    option 3 screening 5 INCLUDE / 0 EXCLUDE (second run in a row); 4a Kim->Lami,
    2011->2017, Karin B.->Jensen; mixed_runs flagged Jensen and McCrae, both not pooled.
  - Scorer: 4 checked, 0 fully correct. POOLED 1 of 5 (Karlsson). Stage 4 aborted
    (< 2 usable studies), so no pooled estimate or report was produced.
  - HOLE (most important): Karlsson pooled with wrong values: mean_int 3.61 (truth 3.88),
    sd_int 0.85 (1.05), sd_ctrl 0.92 (0.75). Runs were unanimous on those three; only flag
    mean_control:majority, so the gate let it in. Same as S40 Lami: N=3 agreement cannot
    catch a consistent misread. Only the reviewer (study_overrides.yaml) or a check
    against the source text can.
  - RoB2 label rule (080982f): reported_result now Low for all 5 (fixed). Randomisation
    still High in 4 of 5; Karlsson, Lami and McCrae justifications describe adequate
    methods (two say "low risk of bias"). Only Jensen Low. Overall High for all 5 via
    Domain 4, so overall unchanged here. gemma4:e4b ignores the rule for Domain 1.
  - New small bugs (not fixed): a) usable_runs counts runs with no numbers (Lami runs 2
    and 3 all None, log said 3/3 usable); b) [OUTCOME/TIMEPOINT] block printed twice in
    Stage 4; c) "Skip study:" lines do not name the study.
  - Extraction remains the blocker. Next options: 1) extraction on qwen behind cloud gate;
    2) larger local vision model; 3) reviewer entries in study_overrides.yaml;
    4) RoB2 label/justification consistency check, or RoB2 on qwen; 5) small bugs a-c.
  - DO NOT MERGE v2.11-sr-local yet. PR #9 stays a draft.

- Session 41 option B quote gate (2026-11-14):
  - Rule: numbers read from page images (extraction_method not starting with "text", or missing) whose source_quote_warning contains "was not found verbatim" need review; skip token quote_not_found; not in the primary pool.
  - Cleared only when a reviewer overrides all four means/SDs in input/sr/study_overrides.yaml (same rule as table_shift / mixed_runs).
  - Code: audit_logger.review_skip_reason(cell, override_fields, quote_warning=, extraction_method=); runs-disagree and quote reasons joined with "; also: "; main.py passes source_quote_warning and r["extraction_method"]; html_report._plain_one has plain wording.
  - Closes the Karlsson hole (run 20261114_202253, unanimous misread pooled) and the S40 Lami case (run 20261114_133303, unanimous, pooled).
  - Trade-off: with gemma4:e4b every study in both reference runs carries the warning, so nothing pools until a reviewer checks it.
  - Unchanged: text_fallback studies; other quote warnings (number not in quote, timepoints, SE label) do not trip the gate.
  - Still open: if text_payload and paper_text are both empty, data_extractor.py _flag_suspect_source_quotes (~line 1334) skips the verbatim check, writes no warning, and the gate passes the study; fix needs a new SOURCE_QUOTE_WARNING_BRANCHES entry plus REVIEWER_GUIDE.md (test_source_quote_doc_sync.py).
  - Not yet run live: the next reference run should show 0 pooled and quote_not_found in skip_reason.
  - New tests/test_sr_quote_gate.py (15); suite 1382 -> 1397, 10 deselected.
  - DO NOT MERGE v2.11-sr-local yet. PR #9 stays a draft.

- Session 41 quote gate live check (2026-11-14):
  - Run 20261114_224231: gemma4:e4b, N=3, OLLAMA_TEMPERATURE 0.3 (logged), same 5 PDFs, pico_20261112_210735.json, 0 overrides, code a1f0f12, ~24 min, no cloud/OOM.
  - Gate passes live: POOLED 0 of 5; scorer 4 checked, 0 fully correct, 0 wrong AND pooled; Stage 4 aborted (< 2 usable studies).
  - McCrae proves the gate: only flag sd_control:majority (not mandatory), all 6 values wrong; skipped only by quote_not_found - without the gate it would have been pooled.
  - Jensen, Karlsson, Lami: runs-disagree reason plus quote_not_found, joined with "; also:".
  - Karlsson this run: mean_control 48.8 again (truth 3.67), table_shift + mixed_runs; Ns 24/24 correct.
  - Ang: quotes found verbatim (no quote_not_found) but control mean -8.9 / SD 25.3 not in their own quote; kept out only by table_shift. Gap: "does not appear in its own source quote" does not trip the gate.
  - Screening 5 INCLUDE / 0 EXCLUDE (third run in a row).
  - Bug c seen again: "Skip study:" log lines do not name the study.
  - Next (pick one, test first): reviewer-override proof (Karlsson 3.88/1.05/3.67/0.75 in study_overrides.yaml); gate on number-not-in-quote; empty-text gap; bugs a-c.
  - DO NOT MERGE v2.11-sr-local yet. PR #9 stays a draft.

- Session 41 small bugs a-c (2026-11-14):
  - a) The vision vote counted runs with no mean/SD (only outcome_match/Ns) as usable, and their Nones broke the vote (Lami, run 20261114_202253: [13.68, None, None] -> no_majority + table_shift, nondet_usable_runs 3). Now only runs with at least one mean/SD are voted and counted (data_extractor._extract_vision_with_agreement); if no run has numbers, behaviour is unchanged.
  - a) New flag too_few_runs (NONDET_FLAG_TOO_FEW_RUNS) when n_agreement >= 2 and only 1 run has numbers (vision path only); mandatory in audit_logger.NONDET_MANDATORY_MARKERS, cleared like table_shift (all four means/SDs overridden); html_report plain wording "only one of the repeated readings returned numbers".
  - b) [OUTCOME/TIMEPOINT] was printed twice: the inline copy in main() (old lines 888-928) is deleted; the _log_stage4_summary copy stays (it drops fully-empty rows, #66). tests/test_outcome_timepoint_surfacing.py now drives _log_stage4_summary instead of exec-ing the inline block.
  - c) "Skip study:" warnings now name the study: "Skip study: <first_author> (<year>): <reason>".
  - Wording left open: skip_reason for too_few_runs says "runs disagree (too_few_runs)" and the [AGREEMENT] header says "= the runs read different table cells" - both slightly off for too_few_runs.
  - Not yet run live: the next reference run should show each fix in run.log.
  - New tests/test_sr_small_bugs_ac.py (11); suite 1397 -> 1408, 10 deselected.
  - DO NOT MERGE v2.11-sr-local yet. PR #9 stays a draft.

- Session 41 empty-text gap + missing-quote hole (2026-11-14):
  - Empty-text gap: _flag_suspect_source_quotes ran the verbatim check only if source_text was non-empty, so a page-image study with no paper text got no warning and passed the quote gate. New keyword require_source_text (default False); both production calls (vision path, anthropic_file path) pass True. A quote with no or whitespace-only paper text now warns "<arm> source quote could not be checked against the paper text - no paper text was available". Calls without the keyword (old unit tests) are unchanged.
  - Missing-quote hole: a page-image study with no quote ("no source quote provided") was pooled, because the gate only looked for "was not found verbatim".
  - Gate: audit_logger.QUOTE_GATE_MARKERS = not found verbatim / no source quote provided / could not be checked against the paper text; page-image studies only; cleared by all four means/SDs; text_fallback unchanged. Token stays quote_not_found; html_report plain wording now says "missing, could not be checked, or was not found in the paper's text".
  - Branch count stays 5 (new outcome is part of branch 5, verbatim_mismatch); docs/sr/REVIEWER_GUIDE.md section 2.2 item 5 got one line; HANDOFF "actually fires on five" still true.
  - Left open: the machine skip_reason still says "source quote not found" for missing/unchecked quotes; how often paper_text is empty depends on get_paper_text (main.py ~576-592), not yet read.
  - Not yet run live. New tests/test_sr_quote_unchecked.py (13); suite 1408 -> 1421, 10 deselected.
  - DO NOT MERGE v2.11-sr-local yet. PR #9 stays a draft.

## Session 42 - 2026-11-15 - branch v2.11-sr-local

- d9e8d1e (docs): HANDOFF Current State and Next work refreshed for
  Session 42. Line numbers re-grepped at 422dc65; item 9f done
  ('qwen-vl-plus' only in comments). CI on d9e8d1e not confirmed
  ("no checks reported" right after the push).
- Decided (user): accuracy route = item 1b, a larger local vision model.
  The app must not be limited to the dev machine: colleagues pick their
  own model. Dev machine: Intel UHD Graphics 770 (no separate GPU),
  63.7 GB RAM, Ollama 0.40.16, so models run on the CPU; the item 1b
  reference run is planned on a desktop with more VRAM.
- Decided (user): A = one shared vision picker for SR and OCR, inside the
  app (the launcher skips its model list for SR/OCR, launcher.py line
  559). Parked, no code: B OLLAMA_VISION_MODEL (vision-only default),
  C size/RAM warning, D larger-model suggestions in README/help,
  E Ollama vision per model (= item 9c).
- Setup -> 2 Local AI (scripts/launcher.py): status shows
  "Vision models (SR/OCR): <names>" or "none - use 2 to pull one"; the
  pull prompt adds https://ollama.com/search?c=vision; after a pull it
  says whether the model can read images (SR and OCR will / will not
  list it); "Make default" now says "for all modes (incl. Writing)".
  Still no model names in code. tests/test_launcher_local_ai.py +7
  (_run takes models= / caps=). Suite 1421 -> 1428, 10 deselected.
- Next: A. Move vision_models and the default rule from
  pipelines/ocr/cli.py (lines 31-43; menu 157-171) to ollama_models.py
  and show describe() lines; use it in run_sr_launcher (main.py ~1541)
  when no --model is typed; no vision model -> point to "launcher 10
  Setup -> 2 Local AI", then the existing cloud offer. OCR's own
  DEFAULT_VISION_MODEL (cli.py line 27) -> OLLAMA_DEFAULT_MODEL. Keep
  cli.vision_models / _default_model working (tests/test_ocr_cli.py
  lines 72, 101).
- 545af00 (Setup -> Local AI vision lines, above): CI green (2 of 2).
- Shared vision picker (decision A). ollama_models.py: NO_VISION_HINT,
  vision_models, default_vision_model (OLLAMA_MODEL with or without
  ':latest', else OLLAMA_DEFAULT_MODEL, else the first),
  pick_vision_model (describe() lines; Enter or no keyboard = default;
  bad answer or Ctrl+C = job not run). OCR (pipelines/ocr/cli.py) uses
  it; cli.vision_models / _default_model are thin wrappers; the
  no-vision message keeps "ollama pull gemma4:e4b" (tests) and adds the
  Setup hint. SR: new main.sr_choose_ollama_model, called in
  run_sr_launcher before the vision check on Ollama; a typed --model is
  kept; none pulled or Ollama down -> "" and the old route (default
  model, vision check, cloud offer after "y"). New
  tests/test_ollama_vision_picker.py (23); test_ocr_cli.py +2.
  Suite 1428 -> 1453, 10 deselected.
- Edit slips caught by the tests before commit: the OCR picker block
  was pasted twice (StopIteration); the SR helper paste replaced
  sr_provider_error (9 failures), restored verbatim. Lesson: insert a
  block at a cursor, never over a selection; use a guarded script for
  multi-part doc edits.
- Not yet run live: the SR and OCR model question in a real launcher
  run (check the describe() lines and that Enter picks the default).
- Later cleanup: OCR DEFAULT_VISION_MODEL (cli.py line 27) and the
  'gemma4:e4b' typed into ollama_models.sr_vision_error's message ->
  OLLAMA_DEFAULT_MODEL.
- Item 3, number gate (Ang 2010, run 20261114_224231: control mean -8.9 and
  SD 25.3 not in their own quote; only table_shift held it back).
  audit_logger.py: NUMBER_NOT_IN_QUOTE_MARKER / NUMBER_GATE_TOKEN
  (number_not_in_quote) / NUMBER_GATE_REASON. review_skip_reason holds back
  page-image studies (extraction_method not starting with 'text') whose
  mean/SD warning matches the marker; only all four means/SDs overridden
  clear it. F8 (N not in quote) and SE warnings do NOT trip it. Reported
  together with quote_not_found when both apply. html_report.py: own plain
  wording (it previously fell into 'runs disagree'). main.py unchanged.
  tests/test_sr_quote_gate.py +7 (OTHER_ONLY now F8 + SE); suite 1453 -> 1460.
  Not yet run live: the next live run should show Ang held back as
  number_not_in_quote.
- Live run 20261115_213016 (gemma4:e4b, N=3, temp 0.3, CPU, ~23 min): new SR
  picker shown (1 vision model, Enter = default). Screening 5 INCLUDE.
  Karlsson: MANUAL OVERRIDE (all four means/SDs) -> pooled; item 2 proved.
  Ang: no source-quote warning this run, held back by no_majority/table_shift;
  number gate (item 3) not exercised live yet. Jensen, McCrae: runs disagree +
  quote_not_found. Lami: too_few_runs (1/3 usable) + quote_not_found - first
  live too_few_runs. Only 1 study pooled -> '< 2 studies', no report (expected
  with gemma4:e4b; item 1b). The override was entered locally only and removed
  again with git restore (template test).
- Small follow-ups seen in this run: [SOURCE QUOTE CHECK] summary still asks
  to verify Karlsson although the reviewer override cleared it; Lami's reason
  says 'runs disagree (too_few_runs)' though only 1 run was usable.
- Small fixes from live run 20261115_213016 (tests first):
  1) [SOURCE QUOTE CHECK] summary: audit_logger.split_quote_flagged /
  means_sds_overridden. A study whose four means/SDs a reviewer overrode
  gets one 'cleared by reviewer override' info line instead of 'verify
  each'; if every flagged study is cleared the summary says '0 still
  flagged', not 'every value was bound to a verbatim quote'.
  2) too_few_runs has its own reason (audit_logger.TOO_FEW_RUNS_REASON,
  'too few usable runs'), still cleared by all four means/SDs; own plain
  wording in html_report. table_shift / mixed_runs / no_majority keep
  'runs disagree'. New tests/test_sr_s42_small_fixes.py (10); TOO_FEW_REASON
  in test_sr_small_bugs_ac.py updated; suite 1460 -> 1470. Not yet run live.
- Item 1b live run 20261115_230933 (qwen3-vl:30b, CPU, time limit 4):
  broken by setup, not a model score. Screening 5 INCLUDE, RoB2 4 of 5,
  no OOM; extraction 0 of 4 (every call timed out at 15 min 3 s or was
  unusable, 21 of 21 runs). Not scored.
  - Cause 1: the launcher's time limit never reached the SR subprocess
    (_build_sr_cmd passed no --time-limit; time_limits is module-level).
    Fixed: time_limits.key_for; _build_sr_cmd always passes --time-limit;
    pipelines/sr/main.py accepts it and calls set_limit.
  - Cause 2: qwen3-vl:30b is the Thinking build; it ignores think=false on
    /api/chat and /api/generate (probe: done_reason=length, ~1200 chars of
    thinking, empty answer). Fixed: call_ollama_provider names the model and
    says to pick an -instruct vision model when the answer is empty after
    thinking, or was cut off by thinking (done_reason=length).
  - Also: the [AGREEMENT] unusable line logs the answer length and first 200
    characters (answer_snippet); Skip study lines use skip_label (author and
    year, else file name; was None (None)). Session 41 bug-c test updated.
  - qwen3-vl:30b removed; qwen3-vl:30b-a3b-instruct pulled, passes the
    think=false probe (done_reason=stop, 0 thinking, clean JSON). .env
    default stays gemma4:e4b. New tests/test_sr_s42_live_fixes.py (22);
    suite 1470 -> 1492, 10 deselected. Not yet run live.
  - Next: Karlsson-only check on the -instruct model, then the 5-PDF
    reference run scored with sr_score_run.py (pass mark to agree first).
- Session 42 (cont., 2026-11-16): item 1b model check + small jobs.
  F12 Karlsson-only live check, run k20261116_070736, model
  qwen3-vl:30b-a3b-instruct (CPU, --time-limit none): screened INCLUDE;
  3/3 usable runs, unanimous; N 24/24, means/SDs 3.88/1.05 vs 3.67/0.75 =
  all six values match the truth (first local model to read Karlsson right,
  AI alone; gemma4:e4b got 3 of 4 means/SDs wrong). Held back only by
  quote_not_found (broken PDF font; the AI quotes themselves were right).
  Every call finished < 15 min, so --time-limit none and the unusable-line
  answer snippet are still not exercised live.
  Vision model rule: use an -instruct tag. qwen3-vl:30b (thinking) ignores
  think=false (probe: done_reason=length, empty answer) -> 21 of 21 runs
  unusable in 20261115_230933. The capability list cannot tell the two
  apart (gemma4:e4b also reports thinking but obeys think=false), so no
  picker warning; the runtime error from 569fbb8 names the cause.
  Stage-4 summary wording: says this pooled estimate only when 2+ studies
  were pooled (_trust_target), else these values (no pooled estimate in
  this run); 5 sites. Tests 1507.
  Next: F13 full 5-PDF reference run on qwen3-vl:30b-a3b-instruct, scored
  with scripts/sr_score_run.py; pass mark to be agreed first.
- Session 42 (cont., 2026-11-16): SR default vision model.
  SR pipeline only: ollama_models.SR_VISION_MODEL = qwen3-vl:30b-a3b-instruct
  is the SR picker default when pulled, even over OLLAMA_MODEL in .env
  (gemma4:e4b is too small for SR: Karlsson 3 of 4 means/SDs wrong; the
  instruct model 6 of 6, run k20261116_070736). Not pulled -> old rule
  (OLLAMA_MODEL, else gemma4:e4b) plus a too-small warning with the pull
  command. SR vision hint now names the SR model. OCR, text modes, .env and
  the launcher Setup default unchanged (gemma4:e4b). Tests 1519.
  F13 pass mark (agreed 2026-11-16): any wrong study pooled or OOM -> fail,
  revert the SR default; 0 of 4 fully correct -> fail, revert; 1 of 4 ->
  pass, keep, matches cloud (qwen3-vl-plus 1 of 4); 2+ of 4 -> pass, better
  than cloud. Fully correct = all six values within 0.1 of sr_truth.yaml
  (held-back studies count); screening 5 INCLUDE; Ang not scored; ending
  with < 2 studies / no report is not a failure.
- Session 42 F13: full 5-PDF live run 20261116_080329 on qwen3-vl:30b-a3b-instruct
  (SR default), CPU, N=3, --time-limit none, empty override template, about
  76 min. 5 INCLUDE; no timeout, no unusable run, no OOM.
  Score (scripts/sr_score_run.py, tolerance 0.1): 4 checked, 1 fully correct
  (Karlsson, all six values), 0 wrong AND pooled. Pooled 0 of 5 (all held
  back), so no report (< 2 studies). Expected.
  Jensen: unanimous 3 of 3 but all six WRONG (run 25/18, 60.5 (4) vs 65 (2.7);
  truth 19/15, 49 (19) vs 59 (26)). The vote cannot catch this; quote_not_found
  kept it out of the pool.
  Lami: no_majority + table_shift + quote_not_found + number_not_in_quote;
  5 of 6 wrong (mean_control 7.31 within 0.1 of 7.4).
  McCrae: no_majority + table_shift + quote_not_found; all six wrong.
  Ang: table_shift; not scored.
  [SENSITIVITY] (all five pooled): SMD -2.026, I2 96.9% - driven by wrong
  numbers; the primary estimate correctly refused them.
  Verdict (agreed tier): 1 of 4 -> keep the SR default; matches cloud
  (qwen3-vl-plus 1 of 4). Every wrong set was held back, incl. a unanimous one.
  First live proof: SR picker default (no too-small warning); --time-limit
  reaches SR; number gate (number_not_in_quote) - fired on Lami, not Ang;
  "these values (no pooled estimate in this run)" wording; Skip study lines
  name the study.
- F13 follow-ups (logged, not fixed): (a) [SENSITIVITY] text says runs
  disagreed also for studies held only by the quote gate (Jensen, Karlsson);
  (b) [PLAUSIBILITY] prints |SMD|=-8.575 (sign inside the bars); (c) author
  labels mixed (Dennis C. Ang, B. Karlsson, Jensen); (d) RoB2 overall High for
  all 5 via the domain rule, incl. two the model rated Low - check; (e) AI
  alone still 1 of 4: reviewer overrides stay required before pooling.
## Session 43 - 2026-11-16 - branch v2.11-sr-local

F13 follow-ups (a)-(d) done; all unit-tested only, none seen in a live run yet.
- 9b5bc25 docs: HANDOFF for Session 43 (F13 into items 1, 5, 6, 8; items 21, 22).
- e6eb7f6 item 21 (F13 b): [PLAUSIBILITY] prints abs(est). The check already
  used abs(est); only the text was wrong (console, Stage-4, plausibility_flag).
- 359d307 F13 a: [SENSITIVITY] names each needs-review study with its own
  reason in brackets (main._review_labels); review rows carry review_reason,
  dropped before pooling.
- 111178c item 6 closed: missing / unchecked quotes get their own reason
  (QUOTE_MISSING_REASON, QUOTE_UNCHECKED_REASON); token stays quote_not_found,
  cleared the same way. [AGREEMENT] header point was already stale.
- cc09801 final newline in 20 tracked files; tests/test_final_newline.py
  (Readme/evidence/ excluded). Cause: PowerShell here-strings drop the last
  newline. Rule: write files with WriteAllText(path, $t + "`n", ...).
- 1f871ab item 22 (decision 22a, surname only): _mirror_study_metadata
  shortens first_author via _first_author_from_string; full name in
  study_metadata first_author_full; [AUTHOR] log line. Helper keeps particles
  in given-first names (Anna van der Berg -> van der Berg). Known edge:
  "Mei Le Wang" -> "Le Wang" (accepted).
- d318293 item 8 (decision 8c): Domain 4 label and overall rule unchanged;
  HTML report marks each judged D4 cell 'reviewer to confirm' with a note
  under the RoB table; REVIEWER_GUIDE 3.6 (Confirm Domain 4) and 7 (reviewer
  fills in the D4 judgement). Still open in item 8: D1 labels vs
  justifications on gemma.
- Tests 1519 -> 1554 passed, 10 deselected. CI green at every commit.

Check on the next live SR run (run.log and report): [SENSITIVITY] reasons in
brackets (e.g. Jensen [quote not found]); [AUTHOR] lines and surname labels in
pooled rows, forest plot and report; D4 'reviewer to confirm' in the RoB table;
|SMD| positive in [PLAUSIBILITY]; items 5 a/b and the unchecked-quote branch.

- Session 43 (cont.): 77c0a4f SR prints a wait line before the vision
  model list; pick_vision_model drops keys typed during the wait (1560).
  62f3fc5 launcher INPUT FOLDER CHECK: Enter keeps, only a typed N moves,
  study_overrides.yaml / prisma_criteria.yaml never move (1566). 6f10383
  pico_*.json never moves; [AGREEMENT] header: too_few_runs = too few runs
  gave usable numbers (1570). Tests: 1570 passed, 10 deselected.
- Cause of the empty input/sr/: launcher check_input_folder. A plain Enter
  returned '' (safe_input uses its default only on Ctrl+C/EOF), so every
  file moved to C:/temp/AI_kcMedicalResearch_input_sr. Checked: the moved
  overrides file = empty template, pico identical; nothing lost.
- Live run 20261116_181723 (ollama, qwen3-vl:30b-a3b-instruct, N=3, no time
  limit, empty overrides; started before 77c0a4f): 5 INCLUDE, 3/3 usable
  runs each, 79 min, no crash. Score: 4 checked, 1 fully correct (Karlsson),
  0 wrong AND POOLED; pooled 0 of 5 (all held back with a reason).
  Confirmed live: item 22 surnames ([AUTHOR] Dennis C. Ang -> Ang), item 21
  ([PLAUSIBILITY] |SMD|=8.575 McCrae), item 6 ([SENSITIVITY] names each
  study with its reason). Not seen live: missing/unchecked quote wording
  (all cases were 'not found'); item 8c D4 badge (no HTML when < 2 pooled).
  McCrae SDs 3.17/2.83 vs truth about 24: SEs read as SDs (Known Issue #9),
  flagged by [SOURCE QUOTE CHECK]. RoB2 rule: all 5 High (McCrae model: Low).
- CORRECTION: an earlier Session 43 note said 'read different table cells'
  was no longer printed. Wrong: the Stage-4 [AGREEMENT] header in
  pipelines/sr/main.py printed it, also for too_few_runs. Fixed in 6f10383.
- Live-run steps: copy the PDFs from reference/sr_cbt_fibromyalgia/input/
  into input/sr/; check that input/sr/study_overrides.yaml exists; press
  Enter at 'Keep them?'; change nothing in input/sr/ while the run is going.
- Open: (a) decision - write an HTML report (RoB table, 'no pooled
  estimate') when < 2 studies pool, so the D4 'reviewer to confirm' flag is
  visible before review; (b) next launcher run should show the wait line,
  the 'Enter/Y = keep' prompt and the new [AGREEMENT] header.
- Session 44: SR writes the HTML report when < 2 studies pool (decision:
  agreed): banner 'No pooled estimate in this run', pooled fields n/a (never
  0.000), no heterogeneity cards, no forest plot; RoB 2 table + D4 note and
  the not-pooled list kept. DOCX/PDF/plot still not generated in that case.
  sr/main.py _write_no_pool_html (errors warn, run continues);
  html_report.generate(no_pool=True). tests/test_sr_no_pool_report.py (6).
- Session 43 (cont. 2): a573c99 SR writes the HTML report when < 2 studies
  pool: red banner, pooled fields n/a (never 0.000), no forest plot; the
  extraction table, the not-pooled list with reasons and the RoB 2 table (D4
  "reviewer to confirm") stay. DOCX/PDF unchanged, so the launcher still calls
  them stale copies in that case. tests/test_sr_no_pool_report.py (6). CI
  43876877504 green.
- 4487f13 moved prompts/ out of the repo - wrong. SOURCE_CODE/main.py loads
  prompts/*-prompt.md for the writing report (line 984), RCT search
  (Formulator / Searcher / Validator; skipped silently when missing) and code
  revision (line 1154). 5 tests in tests/test_e2e.py failed locally and in CI
  43883625550; the commit block did not check pytest's exit code. Reverted by
  3055352 (CI 43884157112 green, 1576 passed). prompts/ stays in the repo.
- Lessons: Select-String fed by git ls-files output searches the file NAMES,
  not their contents - use Select-String -Path (git ls-files ...). Commit
  blocks check $LASTEXITCODE from pytest as well as git status. PowerShell 5.1
  breaks double quotes inside gh --jq; use (... | ConvertFrom-Json) instead.
- Tests: 1576 passed, 10 deselected.
- Session 43 (cont. 3): 84e8a6b the no-pool path logs that DOCX and PDF are
  not written on purpose (tests/test_sr_no_pool_skip_note.py, 2). Tests: 1578
  passed, 10 deselected.
- Live run 20261116_214126 (gemma4:e4b, picked by hand; ~25 min): 0 of 4
  correct, 0 of 5 pooled. Karlsson: the same three misreads as Session 42
  (3.61/0.85/0.92 vs 3.88/1.05/0.75), agreed by all 3 runs and flagged only as
  [check] on mean_control; the quote gate alone held it back - voting cannot
  catch a misread the model repeats. McCrae on another scale (MPQ, 10.6/5.3 vs
  46.86/24.06), Lami read PCS (catastrophizing), Jensen close but wrong.
  qwen3-vl stays the SR default (20261116_181723: 1 of 4).
- Checked live in 214126: Enter/Y keep prompt (only the PDFs listed), wait line
  before the model list, surname labels, [AGREEMENT] too_few_runs wording,
  [SENSITIVITY] per-study reasons, no-pool HTML report (banner, n/a, no forest
  plot, not-pooled list, RoB 2 with D4 "reviewer to confirm").
- Both live runs loaded 0 overrides (input/sr/study_overrides.yaml is the empty
  template), so Ang was held only by the gates; sr_score_run.py still prints
  "Excluded by the reviewer" from sr_truth.yaml - wording to fix.
- Open (next session): no gate checks the extracted outcome against the PICO
  outcome. 214126 picked NFR (Ang), PCS (Lami), probably MPQ (McCrae); they were
  held back only for other reasons. First a read-only look at
  outcome_selected, then decide an outcome_mismatch gate (a word match is not
  enough: "Pain catastrophizing" contains "pain").
- Session 43 (cont. 4): live run 20261116_230750 (qwen3-vl:30b-a3b-instruct,
  ~76 min, 0 overrides loaded): 1 of 4 correct (Karlsson), 0 of 5 pooled, 0
  wrong values pooled - same score as 20261116_181723. Jensen and McCrae repeat
  181723's wrong values exactly (Jensen 25/18, 60.5/4, 65/2.7; McCrae 39/37,
  29.23/3.17, 55.3/2.83); Lami changed (4.95/2.37, 6.81/2.02) at the same seed
  42 / temperature 0.3. Repeat agreement is not evidence; the quote gate alone
  held these back. Jensen SDs 4/2.7 and McCrae SDs 3.17/2.83 look like SEs
  (|SMD|=8.575 for McCrae). Lami: model gave author Burckhardt 1991 (a cited
  paper); PDF lookup fixed the label, the numbers may come from the same place.
  All Session 43 fixes seen live again. Minor: launcher lists stale DOCX /
  forest plot under output/sr/ after a no-pool run; "Provider ... / model ..."
  logged twice at start.
- Next: one run on the reviewer path (verified values in
  input/sr/study_overrides.yaml, Ang exclude_from_meta) to test pooling, forest
  plot, DOCX and PDF end to end; outcome_mismatch gate (read-only look first);
  sr_score_run.py "Excluded by the reviewer" comes from sr_truth.yaml, not the
  run - fix the wording.
## Session 44 - 2026-11-17 - branch v2.11-sr-local
- Reviewer-path run 20261117_155621 (qwen3-vl:30b-a3b-instruct). Overrides via SR_STUDY_OVERRIDES = D:\AI_kcMedicalResearch_overrides\study_overrides.yaml (outside the repo; input/sr/study_overrides.yaml stays the empty template). Log: Loaded 5 study override(s). Ang [EXCLUDED] (FIQ pain only as Week 6 change scores; Table 2 = NFR pain rating).
- k=4 pooled, Hedges g: Jensen -0.437 [-1.106, 0.232]; Karlsson 0.226 [-0.332, 0.785]; Lami -0.029 [-0.517, 0.459]; McCrae -0.227 [-0.677, 0.222]. Pooled SMD -0.103 [-0.365, 0.159], I2 = 0%. DOCX, HTML, forest plot written; PDF not (WeasyPrint missing).
- Score (sr_score_run.py): 4 of 4 fully correct, 0 wrong pooled, 4 of 5 pooled. AI alone 1 of 4 (Karlsson; Jensen, Lami, McCrae all six values wrong, same misreads as earlier runs). Overrides were checked from the PDFs, not copied from sr_truth.yaml, so the match is two independent checks agreeing. McCrae intervention = CBT-I + CBT-P combined (calculated, Cochrane Handbook 23.3.4); Karlsson crude means (adjusted means have no SD).
- Overrides file copied by hand to reports/sr/20261117_155621/ (the pipeline does not keep it - open item c).
- Run 20261117_143208: started in a window without SR_STUDY_OVERRIDES ($env: variables are per window), loaded 0 overrides, stopped during RoB 2 (McCrae) after ~67 min; not scored.
- No cloud run needed to close SR: every pooled value is reviewer-entered, so the estimate does not depend on the model. A cloud AI-alone test is optional and separate.
- Open: (a) comparator_type for Jensen and Lami (both Unclassified; excluding-waiting-list figure empty); (b) [SOURCE QUOTE CHECK] / [AGREEMENT] trust lists still name the excluded study (Ang); (c) run folder should keep a copy of the overrides file used; (d) "Provider ... / model ..." logged twice; (e) stale DOCX / forest plot under output/sr/ after a no-pool run; (f) outcome_mismatch gate (Session 43).
- Session 45: open items (a)-(d) from Session 44 DONE, checked in live run 20261117_201642.
  (a) comparator_type entered from the papers: Jensen, Karlsson, McCrae = waiting_list, Lami = usual_care (external overrides file). Lami was Unclassified because the model wrote 'UCM', not 'UMC'. Worked example reference/sr_cbt_fibromyalgia/study_overrides.yaml updated to match, header restored (c76dc0e; tested in b9b7204's CI run).
  (b) 6d8fd1b Stage-4 checks leave out reviewer-excluded studies; one '[EXCLUDED] <study>: left out of the checks below' line instead (tests/test_sr_s45_excluded_checks.py, 5 tests).
  (c) 4e6ec48 run folder keeps data/extracted/study_overrides_used.yaml when overrides load; none loaded -> nothing written, log says so; copy failure only warns (tests/test_sr_s45_overrides_copy.py, 5 tests).
  (d) b9b7204 Provider/model line printed once (console, before early exits); run.log gets 'Settings: provider ... (also shown above)' (tests/test_sr_s45_provider_line.py, 3 tests).
  Overrides file moved: SR_STUDY_OVERRIDES = D:\AI_kcMedicalResearch_local-reference\AI_kcMedicalResearch_overrides\study_overrides.yaml (outside the repo; backup .bak_s45 beside it). The older D:\AI_kcMedicalResearch_overrides folder named earlier in this log is gone. $env: is per window: set it before every SR run.
  Live run 20261117_201642 (qwen3-vl:30b-a3b-instruct, reviewer path, ~83 min): 'Loaded 5 study override(s)'; study_overrides_used.yaml identical to the source file (git diff --no-index exit 0). Score: 4 of 4 correct, 0 wrong values pooled, 4 of 5 pooled (Ang excluded). AI alone 1 of 4 (Karlsson); Jensen, Lami, McCrae all six values wrong, same misreads as earlier runs.
  Pooled SMD -0.103 [-0.365, 0.159], I2 0% - unchanged from 20261117_155621. Waiting-list subgroup k=3 (Jensen, Karlsson, McCrae): SMD -0.132 [-0.488, 0.224], I2 21.7%. Usual care (Lami) and excluding-waiting-list have k=1, not pooled (data, not labels). Outputs: forest_plot.png, forest_plot_subgroups.png, DOCX, HTML; no PDF (WeasyPrint not installed).
  Still open: (e) stale DOCX / forest plot under output/sr/ after a no-pool run; (f) outcome_mismatch gate (Session 43).
  New open: (g) [OUTCOME/TIMEPOINT] lines show the AI's reading (e.g. Jensen timepoint=baseline) even when the reviewer replaced all four means/SDs - should say so; (h) [AGREEMENT] still lists Lami as [MANDATORY] 'before trusting this pooled estimate' although every flagged field was overridden - should clear like [SOURCE QUOTE CHECK] does; (i) a reviewer-excluded study (Ang) still goes through ~10 min of AI extraction.
  Reviewer note: RoB 2 overall = High for all 5 studies by the domain rule (model said 'Some concerns') - check the RoB 2 table before reporting. sr_score_run.py still prints 'Excluded by the reviewer' text from sr_truth.yaml (wording fix, Session 43).
- Session 46: open items (g) and (h) from Session 45 DONE (log wording only; values and pooled result unchanged).
  (h) da71fd5 Stage-4 [AGREEMENT] summary clears a study whose flagged fields were all overridden - same rule as the pooling gate (review_skip_reason with flag + override_fields; new helper split_agreement_cleared in audit_logger.py). Such a study gets one '[AGREEMENT] <study>: runs disagreed; cleared by reviewer override' line; the header counts only studies still flagged; majority-only [check] rows are never cleared; the per-study gate line now prints 'Author (year)' (tests/test_sr_s46_agreement_cleared.py, 7 tests).
  (g) 932b2f1 [OUTCOME/TIMEPOINT] lines end with '(AI reading; means/SDs entered by reviewer - see override note)' when all four means/SDs were overridden (means_sds_overridden, same rule as [SOURCE QUOTE CHECK]); other lines unchanged (tests/test_sr_s46_outcome_reviewer_note.py, 4 tests).
  Not yet seen in a live run. Next SR run (reviewer path) should show: Lami on one 'cleared by reviewer override' line and no [MANDATORY] list; the reviewer note on the OUTCOME/TIMEPOINT lines of the four pooled studies.
  Still open: (e) stale DOCX / forest plot under output/sr/ after a no-pool run; (f) outcome_mismatch gate; (i) reviewer-excluded study (Ang) still goes through ~10 min of AI extraction.
- Session 47: (i) 40e0fce reviewer-excluded study skips AI extraction (extraction_method skipped_reviewer_exclusion; row keeps reviewer_exclusion; RoB 2 still runs). CI green at 8ed5b11 (44110901711) and 40e0fce (44114101860).
  Live run 20261117_232734 (qwen3-vl:30b-a3b-instruct, 5 overrides from the local-reference file, ~68 min vs ~83 in 20261117_201642): (i) one [EXCLUDED] Ang skip line, 0 VISION lines for Ang, CSV row skipped_reviewer_exclusion; (h) Lami cleared, '0 still flagged of 4 voted'; (g) all four [OUTCOME/TIMEPOINT] lines carry the AI-reading note; study_overrides_used.yaml identical to the file used.
  Score: 4 of 4 correct, 0 wrong pooled, 4 of 5 pooled (Ang excluded); AI alone 1 of 4 (Karlsson); Jensen and McCrae AI values identical to the 3 earlier qwen runs. Pooled SMD -0.103 [-0.365, 0.159] I2 0%; waiting-list k=3 SMD -0.132 [-0.488, 0.224] I2 21.7% (unchanged).
  Findings: Lami outcome_selected read as FIQ this run (was Pain intensity) - pooled numbers are the reviewer's pain values, result unaffected; supports (f). New (j): RoB 2 overall raised by the domain rule from Some concerns to High for all 5 studies - check one study's domains by hand.
  Open: (e) stale DOCX/forest plot under output/sr/ after a no-pool run, (f) outcome_mismatch gate, (j) RoB 2 overall rule.
- Session 47 (cont.): (j) closed - rule correct, no code change. Run 20261117_232734 rob2_assessment.csv: all 5 studies D4 High (self-reported pain, participants aware of CBT vs waiting list/usual care); D1, D2, D5 Low; D3 Some concerns for Lami and McCrae. apply_rob2_overall (rob2_tool.py line 103, any High -> High) is right; the model's own overall 'Some concerns' contradicted its domains and is kept in overall_model. Reviewer to confirm D4 (High vs Some concerns) - one decision covers all 5; changes no pooled number. CI green at 769c51b (44138820806).
  Open: (e) stale DOCX/forest plot under output/sr/ after a no-pool run, (f) outcome_mismatch gate.
- Session 47 (cont. 2): (f) done - 8dc7213 code-side outcome check. The model's outcome_match was True for all 14 AI extractions in runs 20261116_214126, 20261116_230750, 20261117_232734 (incl. PCS, FIQ, NFR, MPQ; match_rationale always empty), so the 'outcome_match is False' gate never fired.
  audit_logger.outcome_check(outcome_selected, PICO outcome) -> match (pain + intensity/severity/VAS/NRS/score/0-100) / mismatch (other-measure words checked first: catastrophizing, PCS, NFR, threshold, interference, ...; whole FIQ without 'pain') / unclear (bare 'Pain', MPQ, not recorded) / not_checked (PICO not pain intensity). outcome_mismatch_reason -> 'needs review ... (outcome_mismatch)': out of the primary pool, in [SENSITIVITY] ('outcome mismatch' label); cleared when all four means/SDs were overridden. Unclear = [OUTCOME CHECK] [check] line only. Old outcome_match False check kept. Extraction prompt unchanged.
  Replay on saved CSVs (all as expected): 214126 would hold back Ang (NFR threshold) and Lami (PCS), McCrae MPQ unclear; 230750 Ang (NFR pain rating) held back, Lami 'Pain' unclear; 232734 Lami FIQ mismatch cleared by override (main result unchanged, SMD -0.103, k=4). Tests 1628 passed, 10 deselected. CI green at 2868e90 and 8dc7213 (44142362462).
  Open: (e) stale DOCX/forest plot under output/sr/ after a no-pool run; reviewer D4 decision (RoB 2, all 5); optional live run to see the [OUTCOME CHECK] line.
- Session 47 (cont. 3): (e) done - 3c8c4fb SRProjectLayout.mirror_all removes a mirror file (output/sr/figures/forest_plot.png, reports/systematic_review.docx/.html/.pdf) that this run did not produce, one '[MIRROR] removed stale ...' line each; a failed delete only warns. Cause: mirror() skipped missing files and nothing was ever deleted, so a no-pool run (20261116_214126) left an old DOCX/plot next to the new HTML; same for an old PDF when WeasyPrint is missing. Only those four names are touched (.gitkeep, other files and reports/sr/<run> untouched); main.py unchanged. forest_plot_subgroups.png was not mirrored at this point (mirrored since PR #12, f0d2137).
  tests/test_sr_s47_mirror_stale.py (6 tests, temp mirror folder). Tests 1634 passed, 10 deselected; real output/sr intact after the suite. CI green at fdc59f7 and 3c8c4fb.
  All code items (a)-(j) done. Left for the reviewer: RoB 2 D4 decision (all 5 D4 High); optional live run to see [OUTCOME CHECK] and [MIRROR] lines. Merge decision for PR #9 still open (AI alone 1 of 4; result relies on reviewer overrides).
- Session 47 (cont. 4): merge decision (user): PR #9 is merged as a REVIEWER-ASSISTED SR pipeline. Basis: code items (a)-(j) done; reviewer-path runs 20261117_155621, 20261117_201642, 20261117_232734 scored 4 of 4, 0 wrong pooled, SMD -0.103 [-0.365, 0.159], k=4. AI alone 1 of 4 (F13 pass mark not met by the model alone): pooled numbers must come from study_overrides.yaml checked against the PDFs; this merge is not a claim that AI extraction is reliable. Pre-merge check: main still 8a8a42e (0 behind), 63 commits ahead, merge-tree clean, PR MERGEABLE/CLEAN, 1634 passed. Version stays 2.6.0. CI green at ad97ab8 (44145333966). Merge method: merge commit, as PRs #5-#8.
- MERGED (Session 47): PR #9 merged into main as d5cdb05 (2026-11-18), merge commit as #5-#8; 1634 passed on main; CI green on main (merge d5cdb05: 44147187803; docs 109d971: 44147671111). Branches v2.11-sr-local (c6ee899) and v2.10-sr-screening (aa929ec) deleted on GitHub and locally. Reviewer-assisted SR pipeline: AI alone 1 of 4, pooled numbers must come from study_overrides.yaml checked against the PDFs. Next: optional version bump past 2.6.0.
- Session 47 (cont. 5): PR #10 (4a260de, merge 34f710f; CI 44200691154): HANDOFF close-out - CI on 109d971 recorded, SR branches deleted, item 20 Done. PR #11 (bcc4ba9, merge 8ecbdda; CI 44207187118): readme_sr_pipeline.txt updated at overview level (agreement not proof, outcome check, pooling gate reasons, SR vision model default qwen3-vl:30b-a3b-instruct, reviewer corrections saved per run, reference results, subgroups, RoB 2 D4). PR #12 (f0d2137, merge b0061b8; CI 44217821419): SRProjectLayout.forest_subgroups_png added; mirror_all() copies forest_plot_subgroups.png to output/sr/figures and removes a stale copy ('[MIRROR] removed stale ...'); sr/main.py uses the layout path; README.md and flashcard-help.html updated; +4 tests (tests/test_sr_mirror_subgroups.py), 1638 passed, 10 deselected. Only branch: main. Next: optional version bump past 2.6.0; RoB 2 D4 decision; optional live run; WeasyPrint stays not installed (reviewer decision).
- Session 48: PR #13 (6d6a602, merge 0dd1e1a; CI 44219495444): HANDOFF records PRs #10-#12. RoB 2 D4 decision (reviewer, option A): D4 stays High for all 5 trials (self-reported pain, participants aware of CBT vs waiting list/usual care; signalling question 4.5 Probably yes). Basis: conservative reading for unblinded, self-rated subjective pain; matches the 7c prompt rule (rob2_tool.py lines 42-48) that the model now follows; RoB feeds no pooled number, subgroup or sensitivity result; with D4 Some concerns all 5 would be overall Some concerns (Lami, McCrae D3 Some concerns), so a low-risk-only analysis has k = 0 either way. Option B (prompt change + live re-check) and option C (per-study RoB overrides, new code) not taken. Kept: apply_rob2_overall (any High -> High), HTML 'reviewer to confirm' D4 badge, REVIEWER_GUIDE 3.6 - for future reviews whose outcomes may not be self-reported. Reviewer note: Karlsson D5 justification in 20261117_232734 says 'no significant difference (p=0.02)' - self-contradictory text, label Low unaffected; read justifications, not only labels. Next: optional version bump past 2.6.0; optional live run.
- Session 48 (cont.): PR #14 (7e4ec9a, merge dd5dddc; CI 44222970209): RoB 2 D4 decision recorded. OCR vision default (branch ocr-qwen-vision): test in input/ocr (Ang PDF + IMG_1150, IMG_1461, Chinese model-comparison table). gemma4:e4b left most [?] on Ang unfilled (the fills it made were right), lost table headers and columns, misread IMG_1461 #8/#9 as 58.2/58 (true 58.6/58.4). qwen3-vl:30b-a3b-instruct filled every [?] on Ang correctly (plus-minus, minus signs, Table 2 header) and read every checked value right. qwen faults: guessed a label partly covered by a hand (IMG_1150 '...rint-Bench 2' read 'Print-Bench 2' on p1, 'SWE-Int-Bench 2' on p2 - same run disagreed); dropped small-print 'xhigh' once (p2); its summary put IMG_1150 columns under the wrong models (trust the full text, not the summary). Change: ollama_models.VISION_MODEL (SR_VISION_MODEL = VISION_MODEL); OCR cli.py DEFAULT_VISION_MODEL = qwen3-vl:30b-a3b-instruct; _default_model and new _pick_local_model pass preferred; not pulled -> WARNING, then the old rule (OLLAMA_MODEL, gemma4:e4b, first). Text modes and .env keep gemma4:e4b. Tests: +8 tests/test_ocr_s48_vision_default.py; test_ocr_cli.py pull hint now qwen3-vl (2 asserts); test_sr_s42_sr_default.py OCR test renamed; 1646 passed, 10 deselected. README: Option A step 6 (qwen3-vl, about 20 GB, CPU-only, may guess covered text), provider row corrected. Run times not measured. Next: optional version bump past 2.6.0; optional live run.
- Session 48 (cont. 2): PR #15 (bc86a88, merge 11b3963; CI 44241987706): OCR prefers qwen3-vl:30b-a3b-instruct (not pulled -> warning, gemma4:e4b). New Readme/readme_ocr_pipeline.txt: overview of how the OCR pipeline keeps readings valid (routes A clean text / B broken font [?] fill / C image only; Route B checks and their limit - agreement is not proof; Route C habits - may guess covered text, drops small print, summary may mislabel columns; model choice from the Session 48 test; reading the output). Usage stays in flashcard-help.html. Next: optional version bump past 2.6.0; optional live run; optional timing of a qwen OCR run.
- Session 48 (cont. 3): PR #16 (03e1ac6, merge f254ca5; CI 44244713004): readme_ocr_pipeline.txt added. OCR submenu (branch ocr-submenu): with several files in input/ocr, menu 8 asks 1 Papers (each file its own paper: run_single per file, header = file name, own record + SUMMARY, no scan title, no SYNOPSIS) or 2 Synopsis (one record each + one SYNOPSIS summarising all papers; Enter / no keyboard). Bad answer or Ctrl+C = job not run; one file = no question. cli.run(kind='synopsis') default keeps old callers/tests; main.py passes kind='ask'. +11 tests/test_ocr_s48_submenu.py; 1657 passed, 10 deselected. readme_ocr_pipeline.txt section 1 updated. Open: flashcard-help.html has no OCR section (usage card for menu 8 still to write). Next: optional version bump past 2.6.0; optional live run; optional timing of a qwen OCR run.
- Session 48 (cont. 4): PR #17 (ab9c2c7, merge 4513086; CI 44260724673): OCR submenu merged. Live check of menu 8 (3 files): header still said '-> one record each + SYNOPSIS' before the question. Wording fixed (branch ocr-submenu-text): when menu 8 asks, header is '<n> files in <input/ocr>', then the file names, 'Write them as', '1. Papers ...', '2. Synopsis ...'; kind='synopsis' (no question) keeps the old header. +4 tests/test_ocr_s48_submenu_text.py; 1661 passed, 10 deselected. Open: flashcard-help.html OCR card; version bump past 2.6.0; optional live SR run; optional timing of a qwen OCR run.
- Session 48 (cont. 5): PR #18 (c096dc7, merge c7ecac6; CI 44263947604): OCR submenu wording. Table reading for writing / appraisal input (branch docx-tables): all three .docx readers (main._read_docx, writing and appraisal _load_input_files) used doc.paragraphs only - Word tables were never read. New pipelines/shared/doc_reader.read_docx: paragraphs + tables in document order (row = 'cell | cell | cell', merged cells once). main._read_pdf_pymupdf cut at 30,000 chars silently; now prints a WARNING and ends with '[Text cut at N characters: M more not read]'. +9 tests/test_shared_doc_reader_s48.py; 1670 passed, 10 deselected. Open: (1) appraisal drops every article over ARTICLE_SIZE_LIMIT = 8000 chars (main.py 1194, 'passed to RAG') - check RAG really indexes input/appraisal; (2) PDF tables are flattened (PyMuPDF 1.28 find_tables available) - PR B; (3) utils.document_reader.DocumentReader (imported by writing.py and appraisal.py) not checked; (4) scans/images: run OCR menu 8 first, use the record; flashcard-help.html OCR card; version bump past 2.6.0.
- Session 48 (cont. 6): PR #19 (e6092ab, merge d83f9ae; CI 44268823411): Word tables read in writing / appraisal input. Appraisal check (branch appraisal-local-limit): menu 3 -> run_cli -> handle_appraisal_mode -> run_appraisal sends each WHOLE article in the prompt; no 8,000-char limit and no RAG on this path. Open item (1) of cont. 5 closed: ARTICLE_SIZE_LIMIT = 8000 and 'passed to RAG' live only in the generic main() session (main.py 2198), which menu 3 / --mode appraisal never reaches (run_cli dispatches appraisal, unknown modes raise) - left in place, not deleted. Real risk found: Ollama num_ctx (OLLAMA_CONTEXT, default 32768 tokens) holds prompt + answer (max_tokens 8192); a longer prompt silently loses its START, i.e. the appraisal guidelines. Fix: APPRAISAL_LOCAL_MAX_CHARS = 80_000 (same budget as writing.SYNOPSIS_LOCAL_MAX_CHARS); run_appraisal(local=False) default keeps old callers; main.py passes local=(provider == 'ollama'); a local run skips only the too-large article with a message, appraises the rest, and the Done line counts skipped ones. Cloud runs unchanged. Prompt word limit restored: '<= 200 words' was lost to encoding (d351986 -> b82f4d2 '??200' -> 9aef3e6 ' - 200', so no limit was given); now 'at most 200 words' (ASCII). +8 tests/test_appraisal_s48_local_limit.py; 1678 passed, 10 deselected. Open: PDF tables flattened (PyMuPDF find_tables) - PR B; utils.document_reader.DocumentReader imported by writing.py / appraisal.py, use not checked; optional README sentence on the local appraisal limit; flashcard-help.html OCR card; version bump past 2.6.0.
- Session 48 (cont. 7): PR #20 (fe2b0e9, merge bc53065; CI 44273658148): appraisal local limit + 'at most 200 words'. Live menu 8 run (3 files, 1 Papers, qwen3-vl): IMG_1150 and IMG_1461 fine; Ang PDF filled all 139 [?] and summarised, then FAILED [Errno 22] at the last write - all AI work lost. Cause: Papers mode uses the file's full stem as header (cli._run_papers, f.stem) and output._record_stem repeats the source stem: header(121) + date + stem(121) + '_pdf.md' ~ 260 chars in ONE name; NTFS refuses any single name over 255 even with LongPathsEnabled = 1 (checked). Single file and Synopsis use the short scan title, so only Papers with a long file name hit it. Fix (branch ocr-papers-names): output.NAME_MAX = 40, _shorten() cuts at an '_'; make_header caps the name part (Ang -> 'Arthritis_Care_Research_-_2010_-_Ang_2026-11-18'); _record_stem caps the source part and adds a 6-char sha1 of the full file name when cut, so two long names that start alike cannot overwrite each other; short names unchanged. cli._report: a failed file is 'Not written: <name>: <error>' (was 'Could not read', wrong when only the save failed). +6 tests/test_ocr_s48_long_names.py; 1684 passed, 10 deselected. The pasted run showed pre-PR #18 wording ('Several files: write them as', '1  Papers'); current cli.py prints 'Write them as' / '1. Papers' - recheck in the next live run. Open: live menu 8 Papers run with the full Ang name; write the record before summarising (late failure would still lose fills) - not done; PDF tables (find_tables) - PR B; DocumentReader use not checked; flashcard-help.html OCR card; version bump past 2.6.0.
- Session 48 (cont. 8): PR #21 (cd235da, merge 213cd9b; CI 44279876257): OCR short record names (NAME_MAX = 40). Keep the work on a late failure (branch ocr-keep-fills): _process_file wrote the record only after the summary and caught only TooLongError there, so an Ollama timeout or lost connection at the summary step, or a failed save, lost every page read and [?] filled; a synopsis timeout escaped run_set. engine.py now: any summary error -> WARNING + placeholder '[Summary not written: <error>. The full text below is complete.]', record still written (TooLongError keeps its OLLAMA_CONTEXT advice; Ctrl+C still stops); write_record fails -> new _keep_full_text() writes out_dir/<header>_FULLTEXT.txt (_2, _3 when Synopsis files share a header), logs the path, then re-raises so the file is still 'Not written'; any synopsis error -> synopsis file holds the per-file summaries; 'Not included (could not be read)' -> 'Not included (failed)'. Read errors (reader.read_input) still fail the file, as before (test_ocr_engine b_broken.png unchanged). +4 tests/test_ocr_s48_keep_fills.py; 1688 passed, 10 deselected. Open: live menu 8 Papers run with the full Ang name (record saves, wording 'Write them as' / '1. Papers', per-page qwen time); PDF tables (find_tables) - PR B; DocumentReader use not checked; flashcard-help.html OCR card; version bump past 2.6.0.
- Session 48 (cont. 9): PR #22 (cd1ae24, merge 6efa684; CI 44283321688): OCR keeps its work on a late failure. PDF tables (PR B) probed and dropped: read-only probe of PyMuPDF 1.28 page.find_tables() on the 5 PDFs in input/sr - 0 tables in 4 (Ang, prefrontal-cortex paper, s10608-017-9875-4, zsy234), 1 garbage 'table' in 1-s2.0-S1877886015000567 p3 (font-shifted figure text, e.g. 'Fpnto-m813 B=Ph'). Journal tables without ruling lines are not detected, so a shared read_pdf would change almost nothing. Correction: 'run OCR first' does not help a normal PDF (Route A uses the same flattened text layer; Route B only fills [?]); only Route C (page image) reads table layout. Docs only (branch docs-pdf-tables): README note after the Modes table (.docx tables read since PR #19, .doc must be saved as .docx, PDF tables are plain text, screenshot + menu 8 for a table that matters); readme_ocr_pipeline.txt section 4 paragraph (Route C is the only route that reads a table's layout). No code or test change; 1688 passed, 10 deselected. Open: option B - writing/appraisal send PDF page images to the vision model (slow on CPU, affects the appraisal local limit) - not started; pymupdf_layout not tried; DocumentReader use not checked; flashcard-help.html OCR card; live menu 8 Papers run (full Ang name); version bump past 2.6.0.
- Session 48 (cont. 10): PR #23 (a311d0b, merge d519bf3; CI 44293033536): PDF tables docs. Live menu 8 run (3 files, 1 Papers, qwen3-vl, full Ang name): Ang record saved under the short header 'Arthritis_Care_Research_-_2010_-_Ang_2026-11-18' (record name ends in a hash) - PR #21 confirmed; 0 [?] left in the Ang record; 1 line refused (model wrote the ligature and en dash as plain 'fl' / '-'), rescued by the document vote (3 [?] filled) - no code change; images got '_2' headers (earlier run that day). qwen3-vl on CPU: about 3-4 min per image page incl. summary (IMG_1150 2 pages 8.5 min, IMG_1461 1 page ~3 min). Screen wording ('Write them as' / '1. Papers') not captured. New Readme/readme_appraisal_pipeline.txt (branch docs-appraisal-readme): overview of menu 3 - whole article per AI call, no RAG; what the AI receives per file type (docx tables, PDF tables flattened, broken fonts, scans -> OCR first); 80,000-char local limit and why; what is not checked (no quote/number check, one run, judgements, no registry lookup, leading instructions); how to keep it valid; output; responsibility. No code or test change; 1688 passed, 10 deselected. Open: flashcard-help.html OCR card; DocumentReader use not checked; option B (PDF page images to the vision model); version bump past 2.6.0.
- Session 48 (cont. 11): PR #24 (e4cff30, merge 368895d; CI 44296001957): new Readme/readme_appraisal_pipeline.txt. New Readme/readme_writing_pipeline.txt (docs only). Found: one-pass writing tracks (topic/article/report) have no local size check - only synopsis has SYNOPSIS_LOCAL_MAX_CHARS = 80_000; main.py run_one_pass call passes no local flag - so a long input on Ollama can overflow OLLAMA_CONTEXT 32768 silently (guidelines dropped first). Fix in a separate PR, test first, like PR #20. Tests unchanged: 1688 passed, 10 deselected.
- Session 48 (cont. 12): PR #25 (4aa8a5f, merge e9cfeec; CI 44300056860): new Readme/readme_writing_pipeline.txt. Fixed the gap from cont. 11: run_one_pass gets local: bool = False; a local run skips an input file over SYNOPSIS_LOCAL_MAX_CHARS = 80_000 with a message (other files still written; writing from instructions alone unaffected); menu 2 passes local=(provider == "ollama"). readme_writing_pipeline.txt section 5 and rule 5 updated. +8 tests/test_writing_s48_one_pass_local_limit.py; 1696 passed, 10 deselected.
- Session 48 (cont. 13): PR #26 (fb44258, merge 77c748c; CI 44302991793): one-pass writing local 80,000 limit. Live check on Ollama with a large file in input/writing: run stopped, no WRITING_* file written. Found a test leak: tests/test_e2e.py writing --report tests patched only call_ai, so generate_writing_report read the real input/writing (or docs/writing) and saved writing_report_* into the real output/writing on every suite run ([MOCK] content). Fixed: tests use input_dir in tmp_path and patch OUTPUT_WRITING; +1 guard test. Open: generate_writing_report ignores its reports_dir argument; menu 2 prints 'Done. Check output/writing/' even when every file was skipped. 1697 passed, 10 deselected.
- Session 48 (cont. 14): PR #27 (8636d93, merge de2fcc1; CI 44306444125): test_e2e writing --report tests no longer read input/writing or write output/writing. Menu 2 end line fixed (open item from cont. 13): run_one_pass returns (written, skipped); new writing.one_pass_done_line prints 'Done: N written, M skipped' or 'Nothing written: M file(s) skipped' when every file was too large for local AI; a non-tuple result (test mock) gives the old plain Done line. test_writing_s48_one_pass_local_limit.py menu check now finds 'result = run_one_pass('. Still open: generate_writing_report ignores reports_dir. +7 tests/test_writing_s48_done_message.py; 1704 passed, 10 deselected.
- Session 48 (cont. 15): PR #28 (dd02679, merge 0e4dfb1; CI 44308820215): menu 2 end line reports written/skipped counts. Closed the open item from cont. 13/14: generate_writing_report no longer has the unused reports_dir argument; it always saves to OUTPUT_WRITING (output/writing/), as README and its docstring say. Only caller passing it was tests/test_e2e.py _run (removed there); main.py --report call unchanged. Other functions' reports_dir arguments (code revision, rct_search, sessions) are used and stay. +2 tests/test_writing_s48_report_no_reports_dir.py; 1706 passed, 10 deselected.
- Session 48 (cont. 16): PR #29 (28bfe2d, merge 2e7306f; CI 44310933122): generate_writing_report reports_dir removed. Removed unused imports of DocumentReader and RAGUtils from the five pipelines (appraisal, coding, rct_search, search, writing); neither class is instantiated or referenced anywhere in SOURCE_CODE, tests or scripts (only their definitions and the utils/__init__ lazy map). Reading in writing/appraisal is only the pipeline loaders plus shared doc_reader (no hidden second reader). Open: main.py line 80 also imports DocumentReader unused - its comment says it pulls pytesseract -> pandas (~7s cold start); remove in a separate PR with a startup timing check; then decide whether to delete the two classes. +5 tests/test_s48_no_unused_reader_imports.py; 1711 passed, 10 deselected.
- Session 48 (cont. 17): PR #30 (a2263a2, merge 45b7821; CI 44313421023): unused DocumentReader/RAGUtils imports removed from the five pipelines. main.py also imported DocumentReader unused (line 80); removed, and the heavy-imports comment no longer names document_reader or claims ~7s cold. Measured on the dev PC: import main no longer loads pandas or pytesseract (True True -> False False); python SOURCE_CODE/main.py --help 1.65-1.71s -> 0.45-0.55s (3 warm runs each). Open: utils/document_reader.DocumentReader and utils/rag.RAGUtils are now referenced nowhere except the utils/__init__ lazy map - decide whether to delete them. +2 tests/test_s48_main_no_reader_import.py; 1713 passed, 10 deselected.
- Session 48 (cont. 18): PR #31 (5610bdd, merge 5041022; CI 44400565038): main.py unused DocumentReader import removed (startup ~1.7s -> ~0.5s). Smoke tests after merge: menu 2 on Ollama with zsy234.pdf (81,443 chars) skipped it and ended 'Nothing written: 1 file(s) skipped (too large for local AI)'; menu 8 reached the Papers selection with no import errors. Removed the unused classes: utils/document_reader.py deleted (DocumentReader); RAGUtils class cut from utils/rag.py (the rag functions stay - main.py uses them); DocumentReader dropped from utils/__init__ _LAZY and __all__; stale main.py comment and requirements comments fixed. Open: easyocr and opencv-python in requirements-ocr.txt are imported by no code now (document_reader.py was their only user) - candidates to drop (easyocr pulls ~2 GB PyTorch). +6 tests/test_s48_remove_reader_classes.py; 1719 passed, 10 deselected.
- Session 48 (cont. 19): PR #32 (6864d29, merge 45b60bd; CI 44407346617): utils/document_reader.py and the RAGUtils class removed; rag functions still load from utils (checked after merge). Then easyocr and opencv-python dropped from requirements-ocr.txt: no code imports them, easyocr pulled PyTorch (~2 GB), CI never installs requirements-ocr.txt, neither was installed in the local .venv. requirements.txt OCR comment reworded. +3 tests/test_s48_no_easyocr_opencv.py, 1722 passed, 10 deselected.
- Session 48 (cont. 20): PR #33 (53e52f8, merge ed3d544; CI 44412278321): easyocr/opencv dropped from requirements-ocr.txt. New Readme/readme_coding_pipeline.txt (menu 1 Builder/Reviewer/Tester): code is never run; PASS = AI answer starts with REVIEW_PASS/TEST_PASS; _MAXITER_WARNING output did not pass. Open: coding mode has no local size check (no 80,000-char skip as in PR #20/#26) - own PR, test first. Docs only, 1722 passed, 10 deselected.
- Session 48 (cont. 21): PR #34 (458e8e0, merge f1cdf46; CI 44416921653): new Readme/readme_coding_pipeline.txt. Then coding mode local size check: CODING_LOCAL_MAX_CHARS = 40_000 in coding.py (32,768-token window - 8,192 answer reserve - ~2,500 guidelines/fixed text - up to 8,192 feedback = ~13,900 tokens for code, ~3 chars/token). run_builder/run_reviewer/run_tester get local: bool = False; on local runs an input file over the limit is skipped with a message, others still run; Builder from scratch unchecked. Menu 1 passes local=(provider == "ollama"). readme_coding_pipeline section 6 and rule 6 updated. Open: menu 1 'Done. Check output/coding/' line shows even when all files skipped (own PR, as PR #28 for writing). +8 tests/test_coding_s48_local_limit.py, 1730 passed, 10 deselected.
- Session 48 (cont. 22): PR #35 (c056c99, merge 47e2161; CI 44420718264): coding local 40,000-char skip. Then menu 1 end line: run_builder/run_reviewer/run_tester return (processed, skipped); new coding.coding_done_line prints 'Done: N processed, M skipped' or 'Nothing processed: M file(s) skipped (too large for local AI)' or 'Nothing processed: no files in input/coding/'. Processed = AI called, not passed. +10 tests/test_coding_s48_done_message.py, 1740 passed, 10 deselected.
- Session 48 (cont. 23): PR #36 (106e534, merge cdf37d2; CI 44423692729): menu 1 end line counts. New Readme/readme_rct_search_pipeline.txt (menu 5): AI-built PICO strategy, PubMed (RCT filter) + Europe PMC, max 100 records each, dedup by PMID/title, AI relevance score 1-10 (not screening); scoping only, not a systematic search. Open (not checked in code): stage 4 after Validator REQUIRES REFINEMENT; silent 0 on Europe PMC failure?; ranking prompt titles only?; records the AI omits from ranking lines; pico_*.json reuse; no local size check. Menu 4 (Search) readme still to write. Docs only, 1740 passed, 10 deselected.
- Session 48 (cont. 24): PR #37 (69507c1, merge 882074b; CI 44426929350): menu 5 readme. New Readme/readme_search_pipeline.txt (menu 4 Topic/Article). Open items found in search.py (each own PR): (1) failed AI call saved as '[ERROR] ...' output and screen says 'Complete.' (_call_llm line 306); (2) article type 5 'Protocol' uses research support[pt] (line 50); (3) Europe PMC non-200 gives no error line, only 'No results found' (line 151); (4) abstract fetch failure silent (lines 278-279), abstracts matched by position; (5) DuckDuckGo stale: search.py docstring line 6, unused DDG_API/DDG_HTML, menu text 'web synopsis' (main.py 1973), cloud gate list main.py 422, README line 148; (6) Article ignores small-model limit. Docs only, 1740 passed, 10 deselected.
- Session 48 (cont. 25): PR #38 (3a09832, merge 71d999d; CI 44429253836): menu 4 readme. Search open item (1) fixed: a failed or empty AI answer (text starting "[ERROR]" or blank) now writes no file and no report; Topic and Article print "AI call failed - no file written." with the error and stop, without "Complete." (search.py _ai_failed). Limit: an error returned without the "[ERROR]" prefix is not caught. readme_search_pipeline section 4 and rule 4 updated. +5 tests/test_search_s48_ai_error.py; 1745 passed, 10 deselected. Remaining search items (each own PR): (2) Protocol filter research support[pt], (3) silent Europe PMC HTTP errors, (4) silent abstract fetch and matching by position, (5) stale DuckDuckGo references.
- Session 48 (cont. 26): PR #39 (04eaf49, merge 5632991; CI 44445638349): failed search AI call writes no file. Search open item (2) fixed: menu 4 article type 5 (Protocol) filter was "research support[pt]" (funded research, not protocols); now ("clinical trial protocol"[pt] OR "study protocol"[ti] OR "trial protocol"[ti] OR "review protocol"[ti] OR "protocol for a"[ti] OR "protocol design"[ti]), bracketed because _pubmed_search joins "(query) AND <filter>". First version used protocol[ti]; PubMed check (asthma, first 10) found 4/10 study protocols (rest clinical protocols such as BLUE-protocol), so replaced by title phrases: 10/10 study protocols. Limit: misses untagged protocols with other title wording. readme_search_pipeline table, section 3 note and rule 7 updated. +4 tests/test_search_s48_protocol_filter.py; 1749 passed, 10 deselected. Live run also showed: Europe PMC read timeout prints an error line (OK); the [LOCAL AI] notice still names DuckDuckGo; the 'Output :' line names only the .md although the .docx is written. Remaining search items (each own PR): (3) silent Europe PMC HTTP errors, (4) silent abstract fetch and matching by position, (5) stale DuckDuckGo references incl. [LOCAL AI] notice, (6) 'Output :' line should name .md and .docx.
- Session 48 (cont. 27): PR #40 (6728487 + 1de5623, merge 20f5044; CI 44452299094): menu 4 Protocol filter now ("clinical trial protocol"[pt] OR study-protocol title phrases). Search open items (5) and (6) fixed: DuckDuckGo removed from main.py SEARCH_SERVICES (so the [LOCAL AI] notice and cloud prompt name only PubMed and Europe PMC), the search.py docstring, unused DDG_API/DDG_HTML, an empty 'DuckDuckGo web search' heading, README confidentiality paragraph and readme_search_pipeline section 6; menu text now 'Europe PMC synopsis'; 'Found N web results' now 'Found N Europe PMC record(s)'; 'Output :' line names the .md and, if written, the .docx (Topic and Article). tests/test_data_destinations.py now expects no DuckDuckGo for search. +6 tests/test_search_s48_ddg_output.py; 1755 passed, 10 deselected. Older HANDOFF entries that mention DuckDuckGo are left as history. Remaining search items (each own PR): (3) silent Europe PMC HTTP errors, (4) silent abstract fetch and matching by position.
- Session 48 (cont. 28): PR #41 (4402a71, merge 6129ac1; CI 44455029011): DuckDuckGo mentions removed, Output line names .md and .docx. Search open item (3) fixed: _europepmc_search handled only HTTP 200 and returned [] silently for 429/500/503, so menu 4 Topic showed only "No results found"; now prints "[SEARCH] Europe PMC error: HTTP <code> - no records read. Try again later." and still returns []. PubMed (_pubmed_search) already printed its errors (raise_for_status -> 'PubMed search error' / 'PubMed summary error'), no change. readme_search_pipeline section 4 updated. +4 tests/test_search_s48_http_error.py; 1759 passed, 10 deselected. Remaining search item: (4) silent abstract fetch and matching by position.
- Session 48 (cont. 29): PR #42 (f694d4a, merge 06f1551; CI 44458643588): Europe PMC HTTP error prints an error line. Search open item (4) fixed: _pubmed_fetch_abstracts asked for plain text, split it on blank lines and gave block i to record i (an abstract could land under the wrong record), and a failed fetch was silent (except: pass). Now retmode=xml, parsed with xml.etree.ElementTree, abstracts mapped by PMID to each record's uid; structured abstracts keep labels; records without an abstract get '' (prompt shows [Abstract not available]); a failed fetch prints "[SEARCH] PubMed abstract fetch error: ... - summary uses titles only." and the run continues. The abstract no longer repeats title/authors/journal (listed separately in the prompt). readme_search_pipeline section 3 updated. +6 tests/test_search_s48_abstract_match.py; 1765 passed, 10 deselected. All menu 4 open items from cont. 24 now done. Suggested live check: menu 4 Article, type 3, open newest ARTICLE_*.md, compare each abstract with its title.
- Session 48 (cont. 30): PR #43 (d37d73e, merge 89e3593; CI 44472574114): PubMed abstracts matched by PMID. Live check before merge (menu 4 Article, type 3 RCT, query asthma, Ollama gemma4:e4b): 15/15 records got an abstract, each summary fitted its own title. Same run showed AI errors (overview said 'eight RCTs' for 15; comparison said pSTAT6 fell 'in the lungs' where its own summary said systemically), off-topic records via journal names (plain query matches all fields) and LaTeX left in the text. Docs only: readme_search_pipeline refreshed (header date, section 1 note on fields and [tiab], section 5 LaTeX note, section 7 abstract-fetch question removed, rules 3 and 5). Possible small item: run strip_latex (OCR output.py) on search output. 1765 passed, 10 deselected (unchanged).
- Session 48 (cont. 31): PR #44 (ae49b72, merge 4874ff0; CI 44474834210): readme_search_pipeline refreshed. Version bumped 2.6.0 -> 2.7.0 (minor: behaviour changes and removals, nothing users rely on breaks). 2.7.0 = Session 48 PRs #14-#44: local AI size limits (appraisal and one-pass writing skip files over 80,000 chars, coding over 40,000) with written/skipped end lines; OCR vision default qwen3-vl, submenu, docx tables, short record names, keeps work when summary/save/synopsis fails; unused DocumentReader, RAGUtils, easyocr and opencv removed (startup ~1.7s -> ~0.5s, no PyTorch); test leak into output/writing fixed; menu 4 fixes (failed AI call writes no file, Protocol filter, no DuckDuckGo, Europe PMC HTTP error line, abstracts matched by PMID); pipeline readmes for OCR, appraisal, writing, coding, RCT search and search. RoB 2 D4 stays High (reviewer option A). No CHANGELOG file exists; this line and the Session 48 lines are the release notes. +5 tests/test_s48_version.py; 1770 passed, 10 deselected.
- Session 48 (cont. 32): PR #45 (e05fe8d, merge be7c980; CI 44478291626): version 2.7.0; release v2.7.0 tagged on be7c980 (https://github.com/KW75/AI_kcMedicalResearch/releases/tag/v2.7.0). Only branch: main. 1770 passed, 10 deselected (unchanged).
- Session 48 (cont. 33): Search LaTeX (branch search-strip-latex): strip_latex and its _LATEX_* patterns moved from pipelines/ocr/output.py to pipelines/shared/latex.py, because search.py must not import the OCR package (output.py imports python-docx at top level, while search skips the .docx without it); output.py imports it back, so the OCR tests are unchanged. Menu 4 runs it on the Topic synopsis (after the References cut, before the ground-truth URLs are added) and on the Article summary (after the _ai_failed return), so the .md, .docx and report log are all clean. readme_search_pipeline section 5 LaTeX note updated. +6 tests/test_search_s48_strip_latex.py; 1776 passed, 10 deselected.
- Session 48 (cont. 34): PR #46 (36824dd, merge e72820d; CI 44486082532): search strip_latex merged. 1776 passed, 10 deselected.
- Session 48 (cont. 35): Menu 5 checks (branch docs-rct-checks): readme_rct_search_pipeline section 7 rewritten from Not checked to Checked in the code, with line numbers at e72820d. Answered: stage 4 always runs after REQUIRES REFINEMENT; abstracts are sent; a failed Europe PMC search prints a line; a reused pico_*.json is only read and each run writes its own. Gaps found, not fixed (one test-first PR each): (a) the ranking prompt sends the Validator answer as PICO Question (previous_response, lines 665/783); (b) ranked PMID/title/URL are taken from the AI line and not matched to fetched records; records left out are dropped silently above 50%, and the fallback uses position scores under the relevance heading (833-911); (c) PubMed errors give 0 records with no message and no timeout (89-114); (d) call_ai returns [MOCK] text when main.call_ai cannot be used (288-308; known since Session 29); (e) the Validator gate is a substring check (709); (f) no local size check for the ranking prompt. Docs only; 1776 passed, 10 deselected.
- Session 48 (cont. 36): PR #47 (96e51c7, merge c9ce7df; CI 44489112622): menu 5 readme section 7 checked in the code. 1776 passed, 10 deselected.
- Session 48 (cont. 37): Menu 5 gap (a) fixed (branch rct-rank-pico): the ranking prompt PICO Question was previous_response, i.e. the Validator answer (last stage). rct_search.py now keeps formulator_response (set only when the Formulator answer does not start with [ERROR) and sends rank_pico = formulator_response or (topic + pico_manual_context). readme_rct_search_pipeline section 7 item updated. Remaining gaps (b)-(f) from cont. 35. +3 tests/test_rct_s48_rank_pico.py (normal, Formulator error, Formulator prompt missing); 1779 passed, 10 deselected.
- Session 48 (cont. 38): PR #48 (6b7e8a4, merge 5a1b3de; CI 44492622761): menu 5 ranking prompt gets the Formulator PICO. 1779 passed, 10 deselected.
- Session 48 (cont. 39): Menu 5 gap (b) fixed (branch rct-rank-match): new rct_search._match_ranked keeps only fetched PMIDs, once each (first line wins), with title/URL/source from the fetched record; every fetched record the AI did not score is listed last with score None (shown as -, _score_text). Both position-score fallbacks (AI error; under 50% parsed) removed. Sort: scored first, then unscored. Screen line: Ranking check: N of K records scored by the AI; X invented, Y repeated, Z left out. .md table, .docx and CSV show - for unscored; both captions say unscored records (-) last. readme section 7 item updated. Remaining gaps (c)-(f) from cont. 35. +3 tests/test_rct_s48_rank_match.py; 1782 passed, 10 deselected.
- Session 48 (cont. 40): PR #49 (7f37928, merge a8da3ff; CI 44495803981): menu 5 ranked list matched to fetched records. 1782 passed, 10 deselected.
- Session 48 (cont. 41): Menu 5 gap (c) fixed (branch rct-pubmed-errors): fetch_pubmed_articles now prints [PubMed] Search failed / Fetch failed / XML could not be read with the error and still returns []; both urlopen calls use timeout=30 (Europe PMC already did both). Found: tests/test_rct_search.py::test_fetch_pubmed_articles_success uses Mock(), which cannot be used in a with block, so it never reached the parse and only checked isinstance(list); the new test covers the success path with a real context-manager fake. readme section 7 item updated. Remaining gaps (d)-(f) from cont. 35. +4 tests/test_rct_s48_pubmed_errors.py; 1786 passed, 10 deselected.
- Session 48 (cont. 42): PR #50 (73da3d8, merge 5639b81; CI 44499272426): menu 5 PubMed errors print a line; both PubMed requests use timeout=30. 1786 passed, 10 deselected.
- Session 48 (cont. 43): Menu 5 gap (d) fixed on branch rct-no-mock: call_ai in rct_search.py returned "[MOCK] ... response for: ..." when main could not be imported or the AI call raised ImportError/AttributeError, and the pipeline used it as a real stage or ranking answer. Now it raises RuntimeError (from exc); the stage loop turns it into "[ERROR in <role>: ...]" (Formulator answer not kept) and a ranking error lists all records unscored. Remaining gaps (e)-(f) from cont. 35. +4 tests/test_rct_s48_no_mock.py; 1790 passed, 10 deselected.
- Session 48 (cont. 44): PR #51 (c9bf3eb, merge 901f162; CI 44502286156): menu 5 call_ai raises RuntimeError instead of a [MOCK] answer. 1790 passed, 10 deselected.
- Session 48 (cont. 45): Menu 5 gap (e) fixed on branch rct-validator-verdict: the gate was "APPROVED FOR DOWNLOAD" in previous_response.upper(), so the echoed template "[APPROVED FOR DOWNLOAD / REQUIRES REFINEMENT]" (validator-prompt.md line 32), "NOT APPROVED FOR DOWNLOAD", or the Searcher answer when the Validator was skipped all counted as approved. New _validator_verdict reads the first line after the last "Overall decision:" of validator_response (else the whole answer); approved only with APPROVED FOR DOWNLOAD and no REQUIRES REFINEMENT / NOT APPROVED; error, dry run, empty -> REQUIRES REFINEMENT. Stage 4 still always runs. New gap (g) found: if formulator-prompt.md is missing no pico_*.json is saved, and the ranking update (newest file in output/rct_search) and the copy to input/sr/ use an older run's file. Remaining: (f) no local size check, (g). +15 tests/test_rct_s48_validator_verdict.py; 1805 passed, 10 deselected.
- Session 48 (cont. 46): PR #52 (6e11820, merge 2dabcfe; CI 44505664310): menu 5 Validator gate needs one clear verdict (_validator_verdict). 1805 passed, 10 deselected.
- Session 48 (cont. 47): Menu 5 gap (g) fixed on branch rct-pico-own-file: the ranking update and the copy to input/sr/ used the newest pico_*.json in output/rct_search, so with formulator-prompt.md missing (no file saved) the ranking went into an older run's file and that file was copied; a dry run also wrote its [DRY RUN] article into it. rct_search.py now keeps saved_pico_path (set after the save) and uses only that file; if None it prints "No PICO JSON saved in this run" and asks no copy question. Seen, not fixed: a dry run prints "Found 0 PubMed + 0 Europe PMC = 1 unique articles" (the dry-run article is counted under neither source; screen text only). Remaining: (f) no local size check. +3 tests/test_rct_s48_pico_own_file.py; 1808 passed, 10 deselected.
- Session 48 (cont. 48): PR #53 (86d42d0, merge 9aebbc5; CI 44508851682): menu 5 ranking goes only into this run's pico_*.json (saved_pico_path). 1808 passed, 10 deselected.
- Session 48 (cont. 49): Menu 5 gap (f) fixed on branch rct-rank-size: one ranking prompt held every record with its full abstract (up to 200) with no size check; Ollama num_ctx = OLLAMA_CONTEXT (providers.py line 313) holds prompt + answer, and main.call_ai passes no max_tokens, so the answer limit is call_ollama_provider default 8192 - too small for 200 rating lines. New _rank_batches (provider ollama only): each batch prompt fits (OLLAMA_CONTEXT - 8192 - 1000) * 3 characters (same formula as ocr/engine.py _budget_chars) and holds at most 109 records (80% of 8192 / 60 tokens per line); a block too big alone gets its own batch; abstracts not cut. One call per batch, answers joined for _match_ranked; a failed batch prints "Ranking batch i of n failed" and leaves only its records unscored; all failed -> [ERROR ranking articles: ...] as before. Cloud providers: one prompt. New finding, not fixed: providers.py lines 344/355 tell the user to raise OLLAMA_NUM_PREDICT, but no code reads that variable (num_predict = max_tokens, default 8192). All menu 5 gaps (a)-(g) from cont. 35/45 now fixed. +6 tests/test_rct_s48_rank_size.py; 1814 passed, 10 deselected.
- Session 48 (cont. 50): PR #54 (51b18b5, merge 68498c0; CI 44513821077): menu 5 local AI ranks in batches that fit OLLAMA_CONTEXT (_rank_batches). All menu 5 gaps (a)-(g) closed (PRs #48-#54). 1814 passed, 10 deselected.
- Session 48 (cont. 51): OLLAMA_NUM_PREDICT fixed on branch ollama-num-predict: README.md, .env.example and flashcard-help.html list OLLAMA_NUM_PREDICT=8192 and two providers.py error messages say to raise it, but no code read it. New providers.ollama_num_predict() (default 8192, like ollama_temperature); call_ollama_provider max_tokens now defaults to None and then uses it (main.call_ai menus, OCR engine.py); streaming.py reads it; ocr/engine.py _budget_chars and rct_search _rank_batches use it for the answer budget (the 109-record cap scales with it). SR stages keep their explicit fixed limits (screening 1024, RoB2 2048, extraction 4096 - explicit max_tokens wins); both error messages now add "(menus and OCR; SR stages use fixed limits)". An invalid value raises ValueError, same as OLLAMA_TEMPERATURE. readme_rct_search_pipeline section 7 intro and Local AI item updated. Still open (screen text only): a dry run prints "Found 0 PubMed + 0 Europe PMC = 1 unique articles". +8 tests/test_s48_ollama_num_predict.py; 1822 passed, 10 deselected.
- Session 48 (cont. 52): PR #55 (fba43b1, merge 50c52db; CI 44526938659): OLLAMA_NUM_PREDICT is read (providers.ollama_num_predict; menus, OCR, streaming, OCR and menu 5 size checks). 1822 passed, 10 deselected.
- Session 48 (cont. 53): Docs refresh (branch docs-rct-refresh): readme_rct_search_pipeline sections 1-6 brought in line with PRs #48-#55 (header; pico_<time>.json holds the Formulator PICO, not saved in a dry run or with the Formulator skipped; query saved only in this run's file; section 5 shuffle, PMID matching, unscored "-", Ranking check line, local batches; section 6 .csv only without python-docx, pico json contents, copy question, dry run incl. the "0 + 0 = 1" count slip); section 7 line numbers replaced by function names; section 8 rules 3 and 6 updated. readme_sr_pipeline checked: no change needed (no pipelines/sr code changed in PRs #46-#55; no readme tells SR users to raise OLLAMA_NUM_PREDICT). Docs only; 1822 passed, 10 deselected.
- Session 48 (cont. 54): PR #56 (6aac389, merge 2d5f43e; CI 44529767661): readme_rct_search_pipeline sections 1-8 match PRs #48-#55; "shuffled except in a dry run" checked in the code (if not dry_run before random.shuffle). Docs only; 1822 passed, 10 deselected.
- Session 48 (cont. 55): Dry-run count line fixed (branch rct-dry-run-count): a dry run printed "Found 0 PubMed + 0 Europe PMC = 1 unique articles" (the fake test record counted as found; seen in cont. 47 and cont. 51). rct_search.py now prints "Dry run: no searches sent, 1 fake test record." in a dry run; real runs keep the Found line. Seen, not fixed (screen text only): a dry run still prints "Searching PubMed/Europe PMC for relevant articles..." and "Ranking check: 1 of 1 records scored by the AI", though no search or AI call happens. readme section 6 dry-run note updated. +2 tests/test_rct_s48_dry_run_count.py; 1824 passed, 10 deselected.
- Session 48 (cont. 56): PR #57 (04325fa, merge 22117f9; CI 44532324547): menu 5 dry run prints "Dry run: no searches sent, 1 fake test record." instead of the "0 + 0 = 1" count line. 1824 passed, 10 deselected.
- Session 48 (cont. 57): Readme/evidence/s26_issue11/ removed from the repo (branch remove-s26-evidence): three Session 26 issue #11 run files (nondet_baseline_20260829_111509.json, nondet_t0seed42_20260829_111835.json, nondet_agree3_20260829_113202.json), all added in b847c55. No code, test, script or CI used them, and Readme/evidence held nothing else. A local copy is kept outside the repo in D:\AI_kcMedicalResearch_archive\s26_issue11 (not in git); git history still has them at b847c55. The three HANDOFF mentions (Session 28 priorities, Ang flapping note, Ang S26/S27 item) now point to commit b847c55. Docs only; 1824 passed, 10 deselected.
- Session 48 (cont. 58): PR #58 (7db6fd4, merge b179486; CI 44536050957): Readme/evidence/s26_issue11 removed (unused Session 26 run files; local copy in D:\AI_kcMedicalResearch_archive\s26_issue11). 1824 passed, 10 deselected.
- Session 48 (cont. 59): HANDOFF catch-up (branch handoff-pr58): Branch row and cont. 58 record PR #58; Current State heading now says for Session 49, as of Session 48 close; SR pipeline row now says the SR code is on main since PR #9, and its old "On main: qwen3-vl-plus path as in Session 39" sentence is removed. Local only, not in git: chroma_db/ (git-ignored) moved to D:\AI_kcMedicalResearch_archive\chroma_db_20261119 (33 orphan folders plus 7 leftover collections: 3 appraisal, 3 sr, 1 writing; all 26 Jul - 14 Aug 2026). rag.py is per-session by design and recreates chroma_db on the next RAG run; delete the archive copy (~41 MB) after one RAG run works. Seen, not fixed: (a) delete_collection leaves the segment folder on disk and a crashed session leaves whole collections (clear_session not reached), so chroma_db fills up again; possible fix: clear old collections and orphan folders when RAG starts. (b) utils/path_utils.py line 108 builds chroma_db/{mode}_rag_db, but rag.py line 49 opens chroma_db directly, so that helper looks unused. Docs only; 1824 passed, 10 deselected.
- Session 48 (cont. 60): PR #59 (2db7569, merge 28c1ab5; CI 44541995089): HANDOFF records PR #58 (Branch row, cont. 58), Current State heading for Session 49, SR pipeline row says SR code is on main since PR #9, cont. 59 records the local chroma_db archive move and two chroma findings. Docs only; 1824 passed, 10 deselected.
- Session 48 (cont. 61): Dry-run screen text fixed (branch rct-dry-run-screen): a dry run no longer prints "Searching PubMed/Europe PMC for relevant articles..." (no search is sent) or "Ranking check: 1 of 1 records scored by the AI" (the ranking is fake); _match_ranked(..., dry_run=True) prints "Dry run: fake ranking, no AI call." instead. Real runs unchanged. Closes the "Seen, not fixed" note in cont. 55. readme section 6 dry-run note updated. +4 tests/test_rct_s48_dry_run_screen.py; 1828 passed, 10 deselected.
- Session 48 (cont. 62): PR #60 (9f56894, merge d09b4cd; CI 44548555728): menu 5 dry run prints no "Searching PubMed/Europe PMC" lines and "Dry run: fake ranking, no AI call." instead of "Ranking check". 1828 passed, 10 deselected.
- Session 48 (cont. 63): .gitattributes gets "*.txt text eol=lf" (branch gitattributes-txt-lf). Before, "* text=auto" with core.autocrlf=true checked the 13 readme and requirements .txt files out as CRLF on Windows (repo copies were already LF, so no file content changes), and edit scripts that stop on CR needed a CRLF exception (seen in cont. 61). After merging, re-check out those files once to get LF on disk. +2 tests/test_gitattributes_txt_lf.py; 1830 passed, 10 deselected.
- Session 48 (cont. 64): PR #61 (67ce097, merge 2b34bce; CI 44551167493): .gitattributes "*.txt text eol=lf"; the 14 tracked .txt files and the new test file were checked out again locally, so they are LF on disk. 1830 passed, 10 deselected.
- Session 48 (cont. 65): Unused rag_db helpers removed (branch remove-rag-db-helper): PathManager.get_rag_db_path(mode) and get_rag_db(mode) in utils/path_utils.py built chroma_db/<mode>_rag_db, but rag.py _get_client opens chroma_db directly and nothing called them (git grep: only path_utils.py and the re-export in utils/__init__.py, also removed). chroma_db_dir kept (the folder list created on import uses it). Closes finding (b) in cont. 59; finding (a), chroma_db leftovers, stays open. +4 tests/test_s48_no_rag_db_helper.py; 1834 passed, 10 deselected.
- Session 48 (cont. 66): PR #62 (a98428b, merge a9304e5; CI 44555429237): unused rag_db helpers removed (PathManager.get_rag_db_path, get_rag_db and the utils re-export); chroma_db_dir kept. 1834 passed, 10 deselected.
- Session 48 (cont. 67): chroma_db leftovers fixed (branch rag-clear-db): rag._get_client now calls _clear_db_folder(_DB_PATH) once before PersistentClient opens chroma_db, which empties the folder and prints "[RAG] Cleared old chroma_db (N items)."; a failed delete prints "[RAG] Could not clear old chroma_db: ..." and the run goes on. Safe because every run uses a new random session_id (main.py uuid4) and no run reads an earlier run's collection. Leftovers came from runs where clear_session was not reached (main.py calls it in finally only if rag_enabled, so a failure inside index_uploads or a closed window left the collection) and from segment folders that delete_collection leaves on disk. An injected client (set_client, used by tests) never clears. Only runs that index files open the client (dry runs and empty input folders do not touch chroma_db). Limit: two RAG runs at the same time in two windows would clear each other's data. Closes finding (a) in cont. 59. Local: delete D:\AI_kcMedicalResearch_archive\chroma_db_20261119 after one real RAG run works. +4 tests/test_rag_s48_clear_db.py; 1838 passed, 10 deselected.
- Session 48 (cont. 68): PR #63 (7635745, merge f07959d; CI 44559377447): chroma_db emptied once before the RAG client opens it (rag._clear_db_folder); a failed delete warns and the run goes on. 1838 passed, 10 deselected.
- Session 48 (cont. 69): HANDOFF records PR #63 (branch handoff-pr63; Branch row, cont. 68). Session 48 PRs #59-#63: HANDOFF catch-up, menu 5 dry-run screen text, .txt checked out as LF, rag_db helpers removed, chroma_db cleared at RAG start; 1824 -> 1838 tests. Open: one real RAG run to confirm the chroma_db clear (then delete D:\AI_kcMedicalResearch_archive\chroma_db_20261119); optional release v2.8.0 for PRs #46-#63; Open Issues #2 and #3. Docs only; 1838 passed, 10 deselected.
- Session 48 (cont. 70): PR #64 (920226c, merge 434b2fa; CI 44560740500): HANDOFF records PR #63 (Branch row, cont. 68) and the Session 48 summary (cont. 69). Docs only; 1838 passed, 10 deselected.
- Session 48 (cont. 71): Finding: the interactive session main() in SOURCE_CODE/main.py (def at line 2204) is unreachable. run_cli sends every --mode to its own handler and raises ValueError for anything else (comment at lines 2716-2719, after the SR KeyError bug #43); no other file calls it, only tests (e.g. test_main_coverage.py). Everything RAG-related lives only inside main(): choose_role (called only at 2246), build_project_context (only at 2283), the utils.rag imports (2234, 2344), so index_uploads, retrieve and clear_session never run and no menu item opens chroma_db. The chroma_db clear from PR #63 is correct and tested but guards code that does not run; the empty project chroma_db/ folder is made by path_utils at start (git-ignored, harmless). No real RAG run is possible, so the test planned in cont. 67/69 is dropped. Local: the archive moved to D:\AI_kcMedicalResearch_local-reference\AI_kcMedicalResearch_archive (D:\AI_kcMedicalResearch_archive named in earlier entries no longer exists); it holds only s26_issue11 (git also has these files at b847c55); the chroma_db_20261119 copy is no longer there (nothing lost: no code can read it). Open (user decides): A remove main(), choose_role, build_project_context, utils/rag.py and their tests, then check whether chromadb and its pyarrow==12.0.1 pin are still needed; B wire RAG into one mode on purpose (design and tests first); C leave it as recorded dead code. Docs only; 1838 passed, 10 deselected.
- Session 48 (cont. 72): PR #65 (d4d21c6, merge d64aa5b; CI 44566195257): HANDOFF records PR #64 (Branch row, cont. 70) and the main()/RAG finding (cont. 71). Docs only; 1838 passed, 10 deselected.
- Session 48 (cont. 73): Option A, step A1 (branch remove-interactive-main): the unreachable interactive main() is removed from SOURCE_CODE/main.py together with the names only it used (choose_role, build_project_context, truncate_context, start_session_transcript, append_to_transcript, print_session_summary, save_rct_search_links, _read_article_files, ARTICLE_EXTENSIONS, ARTICLE_SIZE_LIMIT, import uuid); utils/rag.py deleted and the utils/__init__.py lazy map (_LAZY) removed, so the PR #63 chroma_db clear goes with it. Tests removed: tests/test_rag.py, tests/test_rag_s48_clear_db.py, TestMainInteractiveLoop, TestE2EAppraisal, the 6 main()-helper tests in test_main.py, test_sr_mode_never_reaches_choose_role (SR routing stays pinned by test_sr_mode_routes_to_launcher). Docs: main.py docstring, flashcard-help RAG card, PRD.md, architecture.md (rag.py and the already-removed document_reader.py). Local only: 11 docs files checked out again for LF on disk (9 were w/crlf, PRD.md and architecture.md were w/mixed); docs/rct_search/topic.md.example and docs/search/topic.md.example stay CRLF on disk (text=auto; a "*.example text eol=lf" rule would fix it). Step A2 still open: chromadb in requirements, pysqlite3 in conftest.py, pyarrow==12.0.1 pin and its test, EMBEDDING_* in main.py/.env.example/README/Setup_Instructions/flashcard-help, nomic-embed-text pull, chroma_db_dir. Seen, not fixed: (a) nothing writes reports/session_*.md any more (only start_session_transcript did), so list_sessions, read_session, delete_session, export_session, rename_session and show_stats only show old files; flashcard-help lines 90/242 and PRD.md line 77 still mention session transcripts. (b) the live test test_call_ai_fallback_to_ollama, run by name without -m "not live", calls DeepSeek through FALLBACK_PROVIDERS and gets HTTP 400. -35 tests, +15 tests/test_s48_no_interactive_main.py; 1818 passed, 10 deselected.
- Session 48 (cont. 74): PR #66 (f61c126, merge 84bc0fc; CI 44632680355): option A step A1, unreachable main() and the RAG code removed (cont. 73). After the merge tests/test_s48_no_interactive_main.py was checked out again for LF on disk. 1818 passed, 10 deselected.
- Session 48 (cont. 75): Option A, step A2 (branch remove-chromadb): chromadb removed from requirements-base.txt, requirements-ci.txt and requirements-local.txt; pysqlite3-binary (CI) and the sqlite3 override in tests/conftest.py removed; pyarrow==12.0.1 pin removed from requirements-local.txt (only chromadb needed it; nothing imports pyarrow; the local .venv had pyarrow 24.0.0 required only by streamlit); EMBEDDING_PROVIDER/EMBEDDING_MODEL removed from main.py, .env.example (with the unused UPLOAD_DIR), README and flashcard-help; the nomic-embed-text pull removed from .env.example, README and Setup_Instructions (launcher tests that hide embedding models stay); PathManager.chroma_db_dir and the chroma_db/ .gitignore line removed, so chroma_db is no longer created. Streamlit leftovers removed: flashcard-help --ui row and Render/UptimeRobot deployment card, PRD.md UI lines, architecture.md ui/app.py, streaming.py docstring; the README note for pre-v2.4.7 Streamlit users is kept on purpose. Local only: tracked eol=lf files that were CRLF or mixed on disk were checked out again (tests/conftest.py among them). -1 test (pyarrow pin), +17 tests/test_s48_no_chromadb.py; 1834 passed, 10 deselected. After merge (local): pip uninstall -y chromadb streamlit pyarrow (the .venv had chromadb 1.5.9 and streamlit, not the pinned set; or rebuild .venv from requirements-local.txt), delete the empty D:\AI_kcMedicalResearch\chroma_db folder, optionally ollama rm nomic-embed-text. Still open: .gitignore, .env.example and *.example check out as CRLF (text=auto); reports/session_*.md readers (cont. 73 (a)).
- Session 48 (cont. 76): PR #67 (d33205d, merge a8f6ae7; CI 44637315438): chromadb, pysqlite3-binary and the pyarrow==12.0.1 pin removed from requirements; EMBEDDING_*, chroma_db_dir, the chroma_db/ ignore line and Streamlit/Render doc leftovers removed. Local: chromadb 1.5.9, streamlit 1.60.0, pyarrow 24.0.0 uninstalled from .venv, chroma_db folder deleted. Fresh installs no longer get these packages; existing installs keep them until pip uninstall (harmless). requirements.txt itself never listed chromadb. 1834 passed, 10 deselected.
- Session 48 (cont. 77): DeepSeek default model name fixed (branch handoff-pr67): the API rejected deepseek-v4-flash with HTTP 400 ("The supported API model names are deepseek-flash, ..."); local .env had DeepSeek-V4.1-Flash, also rejected. providers.py default, .env.example, tests/test_live_providers.py and the PRD.md provider table now say deepseek-flash; probe reply OK. The live test test_call_ai_fallback_to_ollama reached DeepSeek through FALLBACK_PROVIDERS=deepseek,qwen, so its 400 came from the model name, not the code (live tests never run in CI). Colleagues with an existing .env must change DEEPSEEK_MODEL themselves (.env is git-ignored). traice test data keeps deepseek-chat as a sample label. +2 tests/test_s48_deepseek_model.py; 1836 passed, 10 deselected.
- Session 48 (cont. 78): PR #68 (9dd342a, merge 9df7ab5; CI 44642591312): DeepSeek default model deepseek-flash (providers.py, .env.example, test_live_providers.py, PRD.md); HANDOFF records PR #67 (cont. 76, 77). gh pr merge reported "already merged" (merged earlier on GitHub); branches gone. 1836 passed, 10 deselected.
- Session 48 (cont. 79): API error hints (branch api-error-hints): providers.api_error_message used by the 6 provider handlers and 3 streaming handlers; first part "<Provider> HTTP error <code>: <reason>" unchanged, then the provider reply (one line, max 300 chars), a hint by status code (400/404/422 model name, 401/403 API key, 402/429 credit, 5xx try later) and the closing line "Update the LLM to the latest model; for cloud providers, make sure the API has enough tokens." _is_transient_error ignores text after the "Server reply:" marker, so fallback is unchanged. relevance_screener already logs the reply body and stops on 401/403; untouched. Qwen checked live: qwen-plus-latest and qwen3-vl-plus HTTP 200, both among 103 DashScope models; no change. DeepSeek /models lists deepseek-flash, deepseek-v4-pro. claude-opus-4-7 -> claude-opus-5-5 in sr config.yaml, relevance_screener default and html/pdf report label defaults (not checked live: no Anthropic key). gpt-4o-mini and llama-3.3-70b-versatile not checked (no keys). Finding, not changed: User-level Windows variable ANTHROPIC_MODEL=deepseek-v4-pro[1m] (probably set for another tool) overrides .env because load_dotenv does not override; harmless without an Anthropic key. Docs: .env.example model-name notes, README "API errors" section, Setup_Instructions troubleshooting section. Next, PR #70: launcher Setup "update local models" (ollama pull again) and "check cloud models" (list current names, change .env only after confirm). +12 tests/test_s48_api_error_hints.py; 1848 passed, 10 deselected.
- Session 48 (cont. 80): PR #69 (e470d09, merge 9faf06f; CI 44654550778): providers.api_error_message in the 6 provider and 3 streaming handlers (provider reply, hint by status code, closing line "Update the LLM to the latest model; for cloud providers, make sure the API has enough tokens."); fallback unchanged; claude-opus-4-7 -> claude-opus-5-5 (SR config, relevance_screener, report labels, README line 395); .env.example model-name notes, README "API errors", Setup_Instructions troubleshooting. A real DeepSeek 400 now shows "The supported API model names are deepseek-flash, deepseek-v4-pro". 1848 passed, 10 deselected.
- Session 48 (cont. 81): Launcher model updates (branch setup-model-updates): 10 Setup -> 2 Local AI -> 3 Update pulled models (lists pulled models, asks y/N, ollama pull each; one failure does not stop the rest; Ctrl+C stops). 10 Setup -> 4 Cloud AI models: new SOURCE_CODE/cloud_models.py (stdlib only, like ollama_models) lists each provider model list for providers with a key (no tokens), shows each *_MODEL value and its source (system variable, .env or providers.py default, read from providers.py source), marks it listed or not, offers the .env.example name only if the provider lists it and saves to .env only after y; a system variable that overrides .env gets a warning instead. Help stays Setup item 3. Never switches to a newer model on its own (SR repeatability). flashcard-help has no Setup section; unchanged. README API errors and Setup_Instructions troubleshooting point to both options. +18 tests/test_s48_setup_model_updates.py; 1866 passed, 10 deselected.
- Session 48 (cont. 82): PR #70 (1f1eff9, merge bf5ecfc; CI 44669784494): launcher 10 Setup -> 2 Local AI -> 3 Update pulled models and 10 Setup -> 4 Cloud AI models (SOURCE_CODE/cloud_models.py); README, Setup_Instructions, HANDOFF cont. 80/81. 1866 passed, 10 deselected.
- Session 48 (cont. 83): .gitattributes gets "*.example text eol=lf" (branch gitattributes-example-lf): "* text=auto" with core.autocrlf=true checked .env.example and docs/rct_search/topic.md.example, docs/search/topic.md.example out as CRLF on Windows; repo copies already LF, no content changes. Edit scripts no longer need a CRLF exception for .env.example. After merge the .example files were checked out again once (LF on disk). .gitignore and .gitattributes themselves stay text=auto (CRLF on disk); not changed. +2 tests/test_s48_gitattributes_example_lf.py; 1868 passed, 10 deselected.
- Session 48 (cont. 84): PR #71 (68217f6, merge ebfe623; CI 44671324554): .gitattributes "*.example text eol=lf"; .env.example and docs/*/topic.md.example checked out again, LF on disk; HANDOFF records PR #70 (cont. 82, 83). 1868 passed, 10 deselected.
- Session 49 (cont. 85): SaMD docs first (branch samd-docs): decision-log entry "2026-11-20: SaMD mode replaces launcher menu 9" (--mode samd; input/samd/, reports/samd/<run_id>/, output/samd/<run_id>/ .html opened in the browser + .md + .docx; Ollama default, cloud gate, intended-use statement; version 3.0.0 when it ships); last "Status: Pending commit" (Restructure docs/) set Done, line 41 (MAX_ITERATIONS) still Pending, unchecked. architecture.md and PRD.md rewritten (ASCII tree; providers.py, ollama_models.py, OCR, reference/ = developer standardisation material, assets/ = desktop shortcut icons; PRD 8 modes, provider table matches providers.py, Docker/auto-detect/session-transcript/CI-planned lines removed). Intermediate SaMD steps go to reports/samd/ (no records/ folder). Replace-Whole now refuses a missing or near-empty source file (an unsaved VS Code tab emptied PRD.md once; restored). HANDOFF Branch row gets PR #71 (PR #69 restored), cont. 84. +5 tests/test_s49_samd_docs.py; 1873 passed, 10 deselected.
- Session 49 (cont. 86): PR #72 (9804efb, merge 632dce6; CI 44676679532, run on main after the merge; PR checks had not started - wait for checks before merging). Launcher menu 9 is SaMD (branch samd-menu): MODES ('9', 'SaMD', '--mode samd'); --dry-run stays a main.py flag (C Custom flags). main.py: --mode samd; data_destinations lists only the chosen provider for samd; ocr_provider_error refuses groq/deepseek/anthropic for samd ("SaMD: ... clinical photos and lab images"; OCR text unchanged); SaMD cloud banner names clinical photos, lab reports and case text and asks to remove identifiers; dispatch to new SOURCE_CODE/pipelines/samd/cli.py (stdlib stub: INTENDED_USE, lists input/samd/, creates it if missing, no AI call). pick_provider treats SaMD like OCR (vision lists, no text-model list, own wording). Open for PR E: check whether run_cli also runs a general cloud gate for samd (would double the banner). test_launcher_menu.py menu 9 updated, +1 launcher test; +15 tests/test_s49_samd_mode.py; 1889 passed, 10 deselected.
- Session 49 (cont. 87): PR #73 (e271b2d, merge 65f6fc3; CI PR run 44679919386, main run 44680534947): launcher menu 9 SaMD stub; checked by hand (9 -> Groq refused, Enter -> intended use + input/samd/ list; C Custom flags --dry-run works - without --mode it runs coding, the --mode default; flashcard to say so in PR G). SaMD step 1 (branch samd-load), no AI call: pipelines/samd/cli.py choose_files (Enter = all, '3,1' = those in list order, bad number = not run), read_clinician_text (ends at the first empty line or EOF - pasted notes with blank lines are cut after the first paragraph; consider a '.' end marker in PR E), file_kind, new_run_id (YYYYMMDD_HHMMSS like SR), save_step1 -> reports/samd/<run_id>/ clinician_input.txt, inputs.json (run_id, provider, model, files name/kind/bytes, clinician_text_chars), run.log; no files and no text = not run, nothing written; output/samd/ not touched. Gate check: run_cli line 2302 runs confirm_data_destinations for every mode incl. samd before dispatch, so the confirm hook given to samd_cli.run must be used only when offering cloud after no local vision model (as OCR _offer_cloud), else the cloud banner shows twice; pin in PR E. +14 tests/test_s49_samd_load.py, 2 stub tests in test_s49_samd_mode.py now pass answers (no files and no text -> None); 1903 passed, 10 deselected.
- Session 49 (cont. 88): PR #74 (63baafc, merge e71057c; CI PR run 44683113370, main run 44684103995): SaMD step 1; checked by hand. PR #75 (d9c68a4, merge c1ea5b4; CI PR run 44702316154, main run 44702560329): SaMD steps 2-3. Its commit and PR title wrongly repeat PR #74's ("SaMD step 1 - ...") because D:\commit_msg.txt was not rewritten, and README/HANDOFF were not staged; counts and this cont. added afterwards (branch samd-docs-88). From now on the update script writes D:\commit_msg.txt itself. Decided: doctor's text keeps ending at the first empty line (same as other modes; prompt says to put notes with blank lines in a .txt file); option (a) one AI call per image page + one reasoning call. SaMD steps 2-3: all chosen files read first via OCR reader (unreadable file = stop before any AI call; .md dropped from inputs); one call per image page, reply starts TYPE: TEXT (transcribed) or TYPE: PHOTO (described, no diagnosis) -> step2_<nn>_<file>.txt; case.md; one reasoning call with 6 fixed headings -> reasoning.md (intended use on top); missing headings warned; failed/empty reply or case over the OCR context budget = no answer written; no model = stop after step 1. choose_call: --provider qwen/openai does not ask again (run_cli gate already asked); Ollama uses the shared vision picker; no local vision model -> cloud offer, confirm asked once. Real runs (qwen3-vl:30b-a3b-instruct, 3 files incl. 7-page PDF): 20261120_142307 called Hb 13.7 (13.5-17.3) anaemia, replaced typed age 62 with 71, called troponin <10 elevated, EBV 6.9 (<9.0) borderline, TSH 5.77 (0.27-4.20) normal, ignored the typed rash, invented absent signs. Prompt rules added (compare with reference range, premise check, state both ages, address typed findings, no invented absent findings); 20261120_152500 fixed most but kept IDA as working diagnosis while saying no anaemia and invented why a test was ordered -> 2 more rules (explain main complaint from abnormal findings; no invented test reasons), not rerun. Transcription checked against the paper copies: Hb 13.7, TSH 5.77 (0.27-4.20) and creatinine 94 in file 2, HbA1c 6.1 in file 3 all match; errors in run 1 were interpretation, not reading. Lesson: prompt rules alone do not make a local model read ranges right; PR F adds a code-computed in/out-of-range table at the top of the report. PR G: launcher banner still Version 2.7.0 and Modes line lacks samd; architecture.md says prompts/samd/ (prompts are constants in cli.py); flashcard: --dry-run without --mode runs coding. Test inputs carry patient initials in file names: rename to neutral names. +28 tests/test_s49_samd_ai.py (fixtures keep step-1 tests offline); 1931 passed, 10 deselected.
- Session 49 (cont. 89): PR #76 (96395ae, merge b0e9f7e; CI main run 44704341657): docs only, HANDOFF cont. 88 and test count for PR #75. 1931 passed, 10 deselected.
- Session 49 (cont. 90): SaMD report step (branch samd-le-ge-symbols): new SOURCE_CODE/pipelines/samd/report.py - parse_results() reads result rows (name, value, unit, reference) from transcriptions/text layers (photos skipped), status() gives HIGH/LOW/normal/unclear/no range, check_answer() warns when the AI calls an in-range result abnormal or cites a number with a unit not found in the sources; report symbols mapped to ASCII before matching (U+2264/2266 <=, U+2265/2267 >=, full-width U+FF1C/FF1E < >, en/em dash U+2013/2014 -) so those rows are no longer dropped; reference-note lines (unit in brackets, or range/dash left in the name, e.g. "Increased risk for future diabetes 5.7 - 6.4 6.1 - 6.9 (IFG)") rejected; explicit symbol table, not NFKC (NFKC breaks units like x10^9/L superscripts and micro sign); the OCR Route B check was looked at and not reused (different problem). cli.py writes output/samd/<run_id>/report.html and opens it in the browser (tests patch open_browser). +37 tests/test_s49_samd_report.py, +10 tests/test_samd_s49_symbols.py; 1978 passed, 10 deselected. Open: text results (e.g. "Bilirubin - Urine NEGATIVE Negative") still skipped as non-numeric.
- Session 49 (cont. 91): PR #77 (722a746, merge 6e066d3; CI main run 44720480612): SaMD report step (cont. 90). Checked by hand by re-parsing reports/samd/20261120_170939 with the new parser (that report.html was made before the fix): ALT/AST <= rows, Bili. Total 11 umol/L <=21 and eGFR >=60 parsed as normal; IFG risk-band note rejected. The AI answer bilirubin 11 umol/L was in the source (Bili. Total), not invented. 1978 passed, 10 deselected.
- Session 49 (cont. 92): SaMD answer checks and report notes (branch samd-answer-checks): report.py _value_cited() used by the in-range check - a number is not counted as the value when it ends a range ("3-6"), is followed by a time word ("6 months") or is part of a longer number ("6.5"); fixes the false warning "Monocytes 6 % ... Repeat CBC in 3-6 months ... anaemia". The "numbers not found in the sources" check is unchanged. parse_line rejects report notes via _NOT_RESULT: names with "up to"/"Upto" or "percentile", and HKLAS/HOKLAS accreditation lines; a name ending in ":" is still accepted (Glucose: 5.2 mmol/L pinned). Re-check of reports/samd/20261120_170939: 54 rows, no warnings, only HbA1c shows no range. +15 tests/test_s49_samd_answer_checks.py; 1993 passed, 10 deselected. Open: (1) HbA1c 6.1 % no range (bands printed on lines below); (2) text results such as NEGATIVE still skipped; (3) AI interpretation errors numbers cannot catch (e.g. Free T4 15.4 called upper limit of 12.0-22.0) - clinician decides.
- Session 49 (cont. 93): PR #78 (0c2785e, merge 706f059; CI main run 44725072856): SaMD answer checks and report notes (cont. 92). 1993 passed, 10 deselected.
- Session 49 (cont. 94): SaMD HbA1c bands (branch samd-hba1c-bands): report.py _add_bands() - a result printed without a range and followed within 2 lines by a header row naming it ("Interpretation  HbA1c (%)  FBS") gets the bands of its own column as the reference (FBS column ignored); a band label wrapped onto the next lowercase line is joined; reading stops at a blank line, so Note: lines are not read; the value is marked "(value in band)" in every band it falls in, and status is the new "see bands" (sorted with unclear, above normal; not used by the in-range check). Bands may overlap: the paper report really prints Non Diabetic < 6.4 and Increased risk 5.7 - 6.4 (checked by the user), so no single band is picked. Report footer explains "see bands". Re-check of reports/samd/20261120_170939: 54 rows, none at no range; HbA1c 6.1 % in Non Diabetic < 6.4, Increased risk 5.7 - 6.4 and Target <= 7.0, not in Diagnostic >= 6.5. +10 tests/test_s49_samd_hba1c_bands.py; 2003 passed, 10 deselected. Open: (1) text results such as NEGATIVE still skipped; (2) AI interpretation errors numbers cannot catch (e.g. Free T4 15.4 called upper limit of 12.0-22.0) - clinician decides.
- Session 49 (cont. 95): PR #79 (33aecd2, merge c06eb1d; CI main run 44727916769): SaMD HbA1c bands (cont. 94). 2003 passed, 10 deselected.
- Session 49 (cont. 96): SaMD urinalysis and text results (branch samd-text-results): the whole urinalysis section of reports/samd/20261120_170939 returned None, including the abnormal Protein - Urine 1+ (up arrow, ref Up to trace) that neither the table nor the AI answer mentioned. report.py _parse_other() is a fallback when the main pattern fails: text values from a fixed list (NEGATIVE, POSITIVE, TRACE, NIL, NOT SEEN, 1+ to 4+), count ranges with a unit (RBC 1-3 cell/HPF), numbers without a unit only with a printed a - b range (pH, SG), and 'up to N' refs read as <=N; up/down arrow is the H/L flag. _text_status(): NEGATIVE/NIL/NOT SEEN normal; TRACE normal vs Up to trace, HIGH vs Negative; 1+ to 4+/POSITIVE HIGH; no printed ref = no range. Text and range values are left out of the in-range check and of _add_bands; empty unit shows '-'. Still None (pinned): Colour YELLOW/Clarity CLEAR, EBV interpretation lines, HbA1c band lines, HKLAS, Upto lines. Edit-script bug seen and fixed before commit: str.replace changed a 'return None' anchor inside the new function too (infinite recursion); anchors must be counted after inserting new code. +26 tests/test_s49_samd_text_results.py; 2029 passed, 10 deselected. Open: (1) EBV (VCA) IgA 6.9 U <9.0 has its name two lines above, still skipped; (2) Colour/Clarity descriptive rows skipped; (3) urine WBC/RBC share names with blood counts (Source column tells them apart); (4) AI interpretation errors numbers cannot catch - clinician decides.
- Session 49 (cont. 97): PR #80 (d9a461a, merge efa8cd7): SaMD urinalysis and text results (cont. 96). 2029 passed, 10 deselected.
- Session 49 (cont. 98): SaMD value row named from line above (branch samd-ebv-name-above): report.py _name_above() / _parse_nameless() - a line that starts with a number and has no name ("6.9 U <9.0") takes its name from the nearest line above with ASCII letters, at most 2 lines up; a Chinese-only line is skipped; a blank line, a header (Tests / Interpretation / Ref. Range), a _NOT_RESULT note or a line that is itself a result gives no name; a trailing '#' (not HOKLAS-accredited) is dropped. The value line is parsed as "Result <line>" by parse_line, so value/unit/ref/status rules are unchanged. Tests failed first (2 of 8, no row) with report.py stashed. Re-check of reports/samd/20261120_170939: 70 -> 71 rows (70 includes the PR #80 urinalysis rows); only new row EBV (VCA) IgA - NPC 6.9 U <9.0 normal; the EBV interpretation lines are still not rows. check_answer now warns when the AI calls it borderline (as in run 20261120_142307). +9 tests/test_s49_samd_ebv.py; 2038 passed, 10 deselected. Open: (1) Colour/Clarity descriptive rows skipped; (2) urine WBC/RBC share names with blood counts (Source column tells them apart); (3) AI interpretation errors numbers cannot catch - clinician decides.
- Session 49 (cont. 99): PR #81 (bc7a896, merge 241ee37): SaMD value row named from line above (cont. 98). 2038 passed, 10 deselected.
- Session 49 (cont. 100): Release 2.8.0 (branch release-v2.8.0): version 2.7.0 -> 2.8.0 in the 7 places tests/test_s48_version.py keeps in step (SOURCE_CODE/main.py VERSION, SOURCE_CODE/pipelines/__init__.py __version__, README line 6, 2 lines each in scripts/windows/AI_kcMedicalResearch_CLI.bat and scripts/macos/Mac_kcMedicalResearch_CLI.sh) and in the test itself; docs/project/PRD.md version line no longer says 3.0.0 target. User decision: 2.8.0, replacing the cont. 85 plan of 3.0.0 for SaMD. Covers PR #46-#81 (after the 2.7.0 bump in PR #45): Session 48 fixes (search and menu 5, chromadb/RAG removal, API error hints, launcher model updates, LF rules) and the Session 49 SaMD mode (launcher menu 9, steps 1-4, report, answer checks, HbA1c bands, urinalysis and text results, value row named from line above). No test added; 2038 passed, 10 deselected. Lesson: a v2.8.0 tag was first pushed on 241ee37 (still VERSION 2.7.0) and deleted; tag only after main shows the new VERSION. After merge: tag v2.8.0 on the merge commit and publish the GitHub release 'v2.8.0 (Session 49)'. Next small PR: launcher Modes line (scripts/launcher.py line 287) and main.py line 3 ('six workflow modes') do not list ocr / samd.
- Session 49 (cont. 101): PR #82 (c818ab0, merge 7e28535, merged 2026-11-21; CI run 44824029724 green: test (3.11), test-local-pins): release 2.8.0. Annotated tag v2.8.0 on 7e28535 pushed; GitHub release 'v2.8.0 (Session 49)' published as Latest with D:\publish_v280.py (gh pr create, gh pr checks, gh pr merge --merge, tag only after main shows VERSION 2.8.0, gh release create --verify-tag --latest). Branches samd-ebv-name-above and release-v2.8.0 deleted on GitHub and locally; samd-text-results already gone; only main left.
- Session 49 (cont. 102): Mode lists (branch s49-mode-lists): launcher banner second Modes line adds samd (scripts/launcher.py _modes2; the W(42 - len) padding stays >= 0). SOURCE_CODE/main.py docstring lines 3-4 rewritten from the code: 'Workflow modes (--mode): coding, writing, rct_search, appraisal, search, sr, ocr, samd.' and 'AI providers: ollama (default when .env sets none; local only), openai, anthropic, deepseek, groq, qwen.' (old text: six modes without ocr/samd, and deepseek (default)). No counts in the text, so nothing to go stale. Tests read the launcher MODES list and the argparse choices from code (4 failed first, then passed). +4 tests/test_s49_modes_lines.py; 2042 passed, 10 deselected.
- Session 49 (cont. 103): PR #83 (5b6c3ad, merge 5c62201, merged 2026-11-21; CI run 44825418490 green: test (3.11), test-local-pins): launcher banner and main.py docstring list every mode (cont. 102). 2042 passed, 10 deselected. Merge dates in this file are local time (UTC+8); gh prints UTC (e.g. PR #81 21:29Z on 2026-11-20 = 2026-11-21 local).
- Session 49 (cont. 104): SaMD Colour/Clarity rows (branch samd-colour-clarity): report.py _parse_descriptive(), called when _parse_other() finds nothing: a name starting Colour/Color/Clarity/Appearance (Chinese part kept, as in other urine rows) and a value from a fixed upper-case list (YELLOW, PALE/DARK YELLOW, STRAW, AMBER, ORANGE, RED, BROWN, COLOURLESS, CLEAR, SLIGHTLY TURBID, TURBID, CLOUDY, HAZY), then '-' or nothing. Ref empty, status 'no range' for every word (assistant default, not a user decision; RED/BROWN/TURBID changed to ABNORMAL by user decision in cont. 106: the report prints no reference, so the program does not judge RED or TURBID; clinician decides). Colour/Clarity removed from test_not_a_result (pinned None in cont. 96). Tests failed first (7 of 10). Re-check of reports/samd/20261120_170939: 71 -> 73 rows; new rows Colour 順色 YELLOW and Clarity 清晰度 CLEAR, both no range; none removed. +10 tests/test_s49_samd_colour.py, -2 cases; 2050 passed, 10 deselected. Open: (1) urine WBC/RBC share names with blood counts (Source column tells them apart); (2) AI interpretation errors numbers cannot catch - clinician decides.
- Session 49 (cont. 105): PR #84 (b8033b7, merge b44f57e, merged 2026-11-21; CI run 44827032732 green: test (3.11), test-local-pins): SaMD Colour/Clarity rows (cont. 104). 2050 passed, 10 deselected.
- Session 49 (cont. 106): Colour/Clarity abnormal words (branch samd-colour-abnormal): user decision - RED, BROWN and TURBID get status ABNORMAL (report.py _DESC_ABNORMAL; STATUS_ORDER 0 so sorted first, bold like HIGH/LOW); every other word stays 'no range' (SLIGHTLY TURBID, CLOUDY, HAZY, AMBER, ORANGE, DARK YELLOW, ...). cont. 104 corrected: 'no range' for every word had been the assistant's default, not a user decision. Tests failed first (4 of 7 new). Re-check of reports/samd/20261120_170939: 73 rows, unchanged (run has only YELLOW and CLEAR). check_answer not changed. +7 tests, -1 case in tests/test_s49_samd_colour.py; 2056 passed, 10 deselected. Open: (1) urine WBC/RBC share names with blood counts (Source column tells them apart); (2) check whether check_answer warns when the AI calls an ABNORMAL colour/clarity row normal; (3) AI interpretation errors numbers cannot catch - clinician decides.
- Session 49 (cont. 107): PR #85 (4d35f9f, merge bb70a23, merged 2026-11-21; CI run 44829019891 green: test (3.11), test-local-pins): RED/BROWN/TURBID ABNORMAL (cont. 106). Probe there: check_answer gave [] for 'Urine colour RED is normal.'. 2056 passed, 10 deselected.
- Session 49 (cont. 108): Out-of-range result called normal (branch samd-called-normal): report.py check_answer gets a second loop - rows with status HIGH, LOW or ABNORMAL warn 'The answer may call an out-of-range result normal' when a sentence names the row (_row_named: a number value via _value_cited; a text value needs the first word of the test name, colour/color, and the value) and says normal/within, with no high/low/abnormal word (_ABNORMAL) and no 'not normal' (_NOT_NORMAL). Existing warnings unchanged. Tests failed first (3 of 9). Real answer reports/samd/20261120_170939/reasoning.md: no new warning (the answer calls no flagged row normal); the user reviewed them before commit. +9 tests/test_s49_samd_called_normal.py; 2065 passed, 10 deselected. Open: (1) urine WBC/RBC share names with blood counts (Source column tells them apart); (2) a text-value row is warned only when the sentence names both the test word and the value ('urine protein is normal' without '1+' is not caught); (3) AI interpretation errors numbers cannot catch - clinician decides.
- Session 49 (cont. 109): PR #86 (6652cba, merge bcb6189, merged 2026-11-21; CI run 44830505098 green: test (3.11), test-local-pins): out-of-range result called normal is warned (cont. 108). 2065 passed, 10 deselected. Not in release v2.8.0 (PRs #83-#86 are on main only; a 2.8.1 would carry them).
- Session 49 (cont. 110): Urine microscopy names (branch samd-urine-names): blood and urine counts are in the same file (step2_02_labs_2022-11.pdf.txt), so the Source column could not tell 'WBC 白血球' 4.9 x10e9/L from 'WBC 白血球' NIL cell/HPF. report.py _mark_urine(), called in parse_results: a row with unit /HPF or /LPF and no 'Urine' in its name gets ' - Urine' after the English name, Chinese part kept (lab style 'pH - Urine 酸鹼度'). Tests failed first (4 of 6). Re-check of reports/samd/20261120_170939: 73 rows, 3 renamed (WBC - Urine 白血球, RBC - Urine 紅血球, Epithelial Cell - Urine 上皮細胞); real-answer warnings unchanged. +6 tests/test_s49_samd_urine_names.py; 2071 passed, 10 deselected. Open: (1) urine rows with no unit (Casts NOT SEEN) are not marked - a section-based rule (after 'URINALYSIS') would be needed; (2) a text-value row is warned only when the sentence names both the test word and the value; (3) AI interpretation errors numbers cannot catch - clinician decides.
- Session 49 (cont. 111): PR #87 (27851b6, merge fd79f89, merged 2026-11-21; CI run 44832200869 green: test (3.11), test-local-pins): urine microscopy rows named '- Urine' (cont. 110). 2071 passed, 10 deselected.
- Session 49 (cont. 112): Urine section names (branch samd-urine-section): report.py parse_results tracks the URINALYSIS section - starts at an upper-case 'URINALYSIS' line (_URINE_START; the later mixed-case 'Urinalysis CLAB-MBB011' does not start one), ends at the next 'Released By' line (_URINE_END) or after 60 lines (_URINE_MAX guard). _mark_urine(row, in_urine) names every row inside it '- Urine' unless the name already says Urine; the /HPF /LPF rule outside the section is unchanged. Checked read-only on all 3 step2 lab files (runs 142307, 152500, 170939): same layout, no rows between 'Released By' and 15 lines after. Colour and Clarity included: assistant default, user did not decide. Tests failed first (5 of 10). Re-check of reports/samd/20261120_170939: 73 rows, 5 renamed (Colour, Clarity, Specific Gravity, Casts, Mucous - each '- Urine'); real-answer warnings unchanged. +10 tests/test_s49_samd_urine_section.py; 2081 passed, 10 deselected. Open: (1) a text-value row is warned only when the sentence names both the test word and the value; (2) AI interpretation errors numbers cannot catch - clinician decides; (3) PRs #83 onward are not in release v2.8.0 (a 2.8.1 would carry them).
- Session 49 (cont. 113): PR #88 (64d59c5, merge 53fac25, merged 2026-11-21; CI run 44833591898 green: test (3.11), test-local-pins): rows in the URINALYSIS section named '- Urine' (cont. 112). 2081 passed, 10 deselected.
- Session 49 (cont. 114): Urine row called normal without its value (branch samd-urine-called-normal): report.py _row_named - a flagged (HIGH/LOW/ABNORMAL) row whose name contains Urine is also named by its test word next to 'urine'/'urinary' ('urine protein', 'urinary protein', 'urine dipstick protein', 'protein in the urine'); a row whose name starts with Urine (Urine Crystal) still needs its value. Suppression unchanged (high/raised/abnormal word, 'not normal'). 'Blood counts and urine glucose are normal' does not name Blood - Urine. Tests failed first (4 of 10). Real answer reports/samd/20261120_170939/reasoning.md: no new warning. +10 tests/test_s49_samd_urine_normal.py; 2091 passed, 10 deselected. Open: (1) 'urinalysis normal apart from protein 1+' is warned (false alarm since cont. 108: no 'apart from/except' rule); (2) AI interpretation errors numbers cannot catch - clinician decides; (3) PRs #83 onward are not in release v2.8.0 (a 2.8.1 would carry them).
- Session 50 (2026-11-26): PR #89 (5395ae7, merge f6d3e54, merged 2026-11-21; CI run 44834547934 green: test (3.11), test-local-pins): urine row called normal without its value (Session 49 cont. 114). 2091 passed, 10 deselected.
- Session 50 (cont. 1): Exception clause (branch samd-apart-from): report.py _claim_part - check_answer's out-of-range-called-normal loop reads each sentence without its exception clauses: from 'apart from', 'aside from', 'other than', 'besides', 'save for', 'with the exception of' or 'except (for)' to the next comma or semicolon, else to the end of the sentence. 'Urinalysis normal apart from protein 1+' and 'Everything except urine protein is normal' are no longer warned; 'Apart from protein 1+, urine blood is normal' still warns for Blood - Urine; a row named before the clause ('Urine protein is normal apart from the colour') still warns; the warning quotes the whole sentence. Change: a high/raised/abnormal word inside the clause no longer hides a normal claim outside it. 'exception' (longer word) is not a clause. The in-range-called-abnormal loop is unchanged. Tests failed first (9 of 13). Real answer reports/samd/20261120_170939/reasoning.md: warnings unchanged (0 before, 0 after). +13 tests/test_s50_samd_apart_from.py; 2104 passed, 10 deselected. Assistant defaults, not user decisions: the word list and the comma/semicolon end of a clause. Closes the Session 49 'apart from' false alarm. Open: (1) AI interpretation errors numbers cannot catch - clinician decides; (2) PRs #83 onward are not in release v2.8.0; release 2.8.1 next.
- Session 50 (cont. 2): PR #90 (1041377, merge de31bfb, merged 2026-11-26; CI run 45824591834 green: test (3.11), test-local-pins): exception clause (cont. 1). 2104 passed, 10 deselected.
- Session 50 (cont. 3): SaMD readme (branch samd-readme, user request): Readme/readme_SaMD_pipeline.txt, same layout as readme_sr_pipeline.txt - what the mode is and is not, design principles, steps 1-4, how rows are read and named (parse_line, _parse_other, _parse_descriptive, name from the line above, HbA1c bands, '- Urine'), statuses, the three answer checks with the exception clause, run and report files, user decisions vs assistant defaults, honest limitations, worked example (made-up urinalysis lines from the tests, staff name replaced). +7 tests/test_s50_samd_readme.py keep it in step: every name() in the readme exists in pipelines/samd, STATUS_ORDER words, RED/BROWN/TURBID, exception words, _URINE_MAX 60, and the worked example's rows and three sentences run through parse_results/check_answer. Tests failed first (7 of 7). 2111 passed, 10 deselected. No code change. Next: release 2.8.1 (PR #83 onward; release scripts need the new main hash).
- Session 50 (cont. 4): PR #91 (65a4e03, merge f6c8a33, merged 2026-11-26; CI run 45830618137 green: test (3.11), test-local-pins): SaMD readme (cont. 3). Check run confirmed in code: results.json written in step 4 (cli.py line 357), INTENDED_USE on top of reasoning.md (line 444), HEADINGS as in the readme. 2111 passed, 10 deselected.
- Session 50 (cont. 5): Release 2.8.1 (branch release-v2.8.1): version 2.8.0 -> 2.8.1 in the 7 places tests/test_s48_version.py keeps in step (SOURCE_CODE/main.py VERSION, SOURCE_CODE/pipelines/__init__.py __version__, README line 6, 2 lines each in scripts/windows/AI_kcMedicalResearch_CLI.bat and scripts/macos/Mac_kcMedicalResearch_CLI.sh) and in the test itself (docstring, EXPECTED); docs/project/PRD.md version line. Covers PR #83-#91 (after release 2.8.0 in PR #82): launcher Modes line and main.py docstring list every mode/provider (#83); urine Colour/Clarity rows read (#84); RED/BROWN/TURBID = ABNORMAL, user decision (#85); out-of-range row called normal is warned (#86); /HPF /LPF rows and rows in the URINALYSIS section named '- Urine' (#87, #88); urine row called normal without its value (#89); exception clause ('normal apart from protein 1+') not warned (#90); Readme/readme_SaMD_pipeline.txt, user request (#91). Number 2.8.1 as planned in the Session 49 handoff (open item 4). No test added; 2111 passed, 10 deselected. After merge: D:\publish_v281.py tags v2.8.1 on the merge commit only when main shows VERSION 2.8.1 (Session 49 lesson), and publishes 'v2.8.1 (Session 50)' as Latest.
- Session 50 (cont. 6): PR #92 (1357527, merge 859834a, merged 2026-11-26; CI run 45833685299 green: test (3.11), test-local-pins): release 2.8.1 (cont. 5). Tag v2.8.1 on 859834a, pushed only after main showed VERSION 2.8.1 in main.py and pipelines/__init__.py; GitHub release 'v2.8.1 (Session 50)', Latest. 2111 passed, 10 deselected.
- Session 50 (cont. 7): Session-close checklist (D:\look_s50_close.py, read-only, at 859834a): (1) README 'Tests: 2111 passed, 10 deselected' = pytest --collect-only 2111/2121 (10 deselected); (2) 56 closed issue numbers from 2923cc3:Readme/RESOLVED_ISSUES.md, 0 '(#N)' citations in README.md or Current State .. Next work (201 lines); (3) Open Issues = README Known Issues (#2 Medium, #3 Low); (4) spot check: report.py _claim_part, _EXCEPT_CLAUSE, _URINE_MAX = 60, _DESC_ABNORMAL present; HANDOFF Version 2.8.1 and Tests 2111; Readme/readme_SaMD_pipeline.txt present. All clean. This PR (branch s50-close): Current State heading for Session 51, Branch row 859834a, Version row tag recorded. No code change; 2111 passed, 10 deselected. Lessons (Session 50): Python 3.11 f-strings take no backslash inside braces; a child python fed through a pipe on Windows must read stdin as bytes and decode UTF-8 (the Chinese text in report.py broke otherwise); doc-sync tests compare phrases with whitespace collapsed (a wrapped line broke 'with the exception of'); gh 2.97 'release view --json' has no isLatest field (use gh release list); a file opened with 'code' exists only after Ctrl+S (check with Test-Path). Open: record this PR in the next PR; assistant defaults not confirmed by the user (Colour/Clarity named '- Urine'; name from up to 2 lines above; URINALYSIS section ends after 60 lines; exception-clause words and the comma/semicolon end); SaMD row rules were built on one laboratory's layout - a second lab's report would test them (user decides); Known Issues #2, #3; older Next work items unchanged.
- Session 50 (cont. 8): PR #93 (20e3900, merge db7a836, merged 2026-11-26; CI run 45835572322 green: test (3.11), test-local-pins): session close (cont. 7). The session then continued, so D:\HANDOFF_next_chat.md written by that PR is superseded. 2111 passed, 10 deselected.
- Session 50 (cont. 9): OCR -> Finance (branch ocr-finance, user request): menu 8 with several files offers '3. Finance'; pipelines/ocr/finance.py run_finance reads each invoice by the Synopsis routes (read_text), one AI call per invoice returns JSON (date, particulars = invoice header, currency, amount, category), the program converts with rates from input/ocr/finance_rates.csv (template written when missing; local currency line), Decimal rounded half up, subtotal per category and total; a row is shown but 'not in total' when the amount is not in the invoice text, or there is no amount, currency or rate, or the reply is not JSON. Outputs output/ocr/<header>_FINANCE.csv (plain numbers, UTF-8 no BOM), .html, .docx (python-docx), .pdf (PyMuPDF Story, no WeasyPrint); OCR text + AI reply per invoice in reports/ocr/<header>/<stem>_OCR.txt. readme_ocr_pipeline.txt section 8. Tests failed first (16 of 16). +16 tests/test_s50_ocr_finance.py; 2127 passed, 10 deselected. User decisions: the Finance option and its columns/formats; version 3.0.0 with signature 'Dr. Keith KW CHAN' + https://kw75.github.io/Credential/ (next PR). Assistant defaults, not confirmed: local currency HKD, rates typed in the file (no online lookup), the category list, the keep-out rules, Finance offered only with 2+ files (one file = record + SUMMARY as before). Real run on the user's invoices still to do before release 3.0.0.
- Session 50 (cont. 10): PR #94 (c1bacf2, merge 4543f0e, merged 2026-11-26 (local 22:38); CI run 45840746932 green): OCR menu 8 -> 3 Finance (cont. 9). First real run (wisehill) accepted by the user, with three requests (cont. 11).
- Session 50 (cont. 11): OCR Finance follow-up (branch ocr-finance-rates, user requests): rates file moved to reference/ocr_finance/Reference_exchange_rates.txt (git-ignored; old input/ocr/finance_rates.csv copied once; lines code,rate,date, lenient forms incl. the user's '* 1 USD ≈ 7.84 HKD' and 'Local Currency: HKD'; scripts/check_no_bom.py and scripts/strip_bom.py skip ocr_finance (test_strip_bom keeps both lists equal), as Notepad saved the file with a BOM); run_finance reads every invoice first, then lists the rates of only the currencies used and asks CODE RATE (Enter = use, Ctrl+C = no table), saves changes with the date; outputs add an 'Exchange rates used' table. reader.py reads .eml (date/from/subject + body, HTML to text, nbsp to space, PDF/image attachments as pages) and .txt files that are emails. A date that is not a real calendar date (Apple receipt '2026年37月10日') is flagged with the email date, row kept. Tests failed first (18 of 19); 2146 passed, 10 deselected. Assistant defaults, not confirmed: git-ignoring the rates file, the CODE RATE prompt form, keeping impossible-date rows in the total.
- Session 50 (cont. 12): PR #95 (ec6f8b9, merge 04a32d6, merged 2026-11-26 (local 23:55); CI run 45853471013 green): OCR Finance follow-up (cont. 11). Two stops on the way, both assistant errors: the user's rates file ('Local Currency: HKD', '* 1 USD ≈ 7.84 HKD') was first read as all SKIPPED (parser fixed; the check run now stops on any skipped line), and Notepad saved it with a BOM (check_no_bom.py and strip_bom.py skip ocr_finance; test_strip_bom.py keeps their lists equal). Lessons: a check run must stop by itself when the user's own data is not read, not rely on the user reading the output; a script in chat must be one code block (a stray fence cut one script in half).
- Session 50 (cont. 13): Release 3.0.0 (branch release-v3.0.0, user request): version 2.8.1 -> 3.0.0 in the 7 places tests/test_s48_version.py keeps in step (its misnamed test_main_version_is_2_7_0 renamed test_main_version_matches_expected; OLD = 2.8.1). Signature 'Dr. Keith KW CHAN' + https://kw75.github.io/Credential/ below the version line: scripts/launcher.py banner() (By row under Version; Python and Runs move down one logo row; a Credential row under the logo), the Windows and macOS launcher headers, the venv shell banner (activate_venv.bat); the link in magenta in the launcher menu and the venv shell (user request). tests/test_main.py pinned VERSION to start with '2.' (the first --apply stopped there; now '3.'; lesson: grep tests for the old major version before a major bump). Readme/readme_ocr_pipeline.txt: .eml added to the file-type lines (intro, Route A), section 8 rewritten: how to run Finance, rates file forms, rates prompt, .eml, checks (user request). PRD version line. Tests failed first (6 of 6); +6 tests/test_s50_v300_signature.py; 2152 passed, 10 deselected. User decisions: version 3.0, the signature text and link, the link in magenta, the OCR readme update. Assistant defaults, not confirmed: the 3.0.0 form, the banner layout.
- Session 50 (cont. 14): OCR menu tweaks on release-v3.0.0 before the 3.0.0 release was published (user request after a real run with 18 files): a blank line between the file list and 'Write them as' (cli._ask_kind), and the Finance choice on one line in the user's wording ('3. Finance  - all invoices sum up to one table with subtotals + total (CSV/HTML/DOCX/PDF)', 89 chars). Tests failed first (2 of 2); +2 tests/test_s50_ocr_menu_lines.py; 2154 passed, 10 deselected. User decisions: the blank line and the Finance wording.
- Session 50 (cont. 15): PR #96 (9ecaacc, merge 3e32b98, merged 2026-11-27 (local 06:04); CI run 45902170582 green): release 3.0.0 - commits f01e39a (version 2.8.1 -> 3.0.0, signature + magenta Credential link in launcher menu, .bat, .sh and venv shell; tests/test_main.py now pins '3.'; OCR readme: .eml in the intro and Route A lines, Finance bullet, section 8 rewritten) and 9ecaacc (cont. 14, OCR menu). Tag v3.0.0 on 3e32b98; release 'v3.0.0 (Session 50)' Latest. 2154 passed, 10 deselected.
- Session 50 (cont. 16): close-out. Lessons: a check run must stop by itself when the user's own data is not read (rates file all SKIPPED); one code block per script in chat (a stray fence cut a script in half); grep tests for the old major version before a major bump (test_main.py pinned '2.'); scripts/check_no_bom.py and strip_bom.py skip lists must stay equal (test_strip_bom.py); a fix script must be run with python, not only opened with code, and 'D:\x.py' without python only opens the file; an --apply script that stops leaves a local branch - undo it before the next try. Open: record this closing PR in HANDOFF in the next PR; user decisions this session: OCR Finance, rates file in reference/ocr_finance/, rates prompt, .eml input, version 3.0, signature + link in magenta, blank line and Finance wording in the OCR menu, OCR readme update. Assistant defaults, not confirmed: Finance - rates file git-ignored, CODE RATE prompt form, impossible-date rows kept in the total, the category list, Finance only with 2+ files, PDF via PyMuPDF Story (Chinese text in the PDF accepted by the user as 'ok', not checked row by row); 3.0.0 form and the banner layout; SaMD defaults as before (Colour/Clarity '- Urine', nameless value row looks up 2 lines, URINALYSIS ends after 60 lines, exception words and the comma/semicolon end). README Known Issues #2 (WeasyPrint) and #3 (Anthropic/Gemini geo-restricted) unchanged; older Next work unchanged.

## Session 51 - 2026-11-27 - main (docs only)

- Opening checks (D:\s51_look.py, read-only): main = origin/main =
  74acaff, working tree clean; VERSION 3.0.0; tag v3.0.0 on 3e32b98;
  release 'v3.0.0 (Session 50)' Latest. README 2154 = collected 2154
  (10 deselected). Closed-issue citations: 56 numbers read from 2923cc3,
  0 stale hits. Open Issues = Known Issues: #2 Medium, #3 Low.
- Session 50 open item done: PR #97 (2e2aeed, merge 74acaff, merged
  2026-11-27 06:10 local; CI run 45902841069 green) - docs: Session 50
  close, HANDOFF records PR #96, tag v3.0.0 and the close-out. Current
  State Branch row now names 74acaff.
- Three leftover local branches deleted with D:\s51_branches.py (each
  commit in main, branch gone from origin; git branch -d):
  ocr-finance-rates ec6f8b9, release-v3.0.0 9ecaacc, s50-close2 2e2aeed.
  Undo: git branch <name> <sha> (full SHAs printed by the script).
  Remote branches untouched. Why gh pr merge --delete-branch left them
  was not checked; from this PR on, the PR script deletes the local
  branch itself after the merge if it is still there.
- No code change; tests unchanged: 2154 passed, 10 deselected.
- Still not confirmed by the user: the assistant defaults listed in
  Session 50 (cont. 16) (Finance; 3.0.0 form and banner layout; SaMD row
  rules). README Known Issues #2 and #3 and the older Next work unchanged.
- Lesson: the opening look script lists local branches other than main,
  so leftovers are caught at session open.
- Open: record this PR in HANDOFF in the next PR script.

## Session 51 (cont. 1) - 2026-11-27 - branch s51-finance-categories

- Recorded: PR #98 (99c6d1c, merge 7798d16, merged 2026-11-27 06:56 local;
  CI run 45907704909 green) - docs: Session 51, HANDOFF records PR #97 and
  the branch cleanup. This time gh pr merge --delete-branch removed the
  local branch itself, so the three Session 50 leftovers had another
  cause (not checked).
- User decisions (Session 51) on the Finance defaults of Session 50
  (cont. 16): rates file git-ignored, CODE RATE prompt, impossible-date
  rows kept in the total: confirmed. Category list: confirmed, with
  eleven names added (below). PDF: 'all chinese characters in pdf rows
  are ok' - confirmed by the user.
- Not answered: 'Finance only with 2+ files' stays an assistant default.
  The user's reply put the new names after '5'; the assistant read them
  as additions to the category list (item 4), not as an answer to item 5.
- OCR Finance categories 8 -> 19 (pipelines/ocr/finance.py CATEGORIES; the
  AI prompt line is built from it, so the prompt offers all 19):
  Utilities, Telecommunications, Maintenance, Cleaning, Miscellaneous,
  Entertainments, Insurance, Transportation, Parking Fees, Petrol,
  Car_maintenance. Readme/readme_ocr_pipeline.txt Categories line updated.
- Assistant defaults (not confirmed): the user's spellings kept as written
  (Entertainments, Parking Fees, Car_maintenance); new names placed before
  Other, Other kept last; Miscellaneous kept next to Other, Maintenance
  next to Car_maintenance, Transportation next to Travel (the AI chooses
  per invoice). The match stays exact apart from case, so an AI answer
  'Car maintenance' (space) becomes Other with a flag.
- First apply (D:\s51_finance_cats.py) stopped at the failing-first step
  before any source edit: the readme test compared the readme with
  CATEGORIES, so it passed while both still had 8 names. Branch and test
  file removed by hand; D:\s51_finance_cats2.py also checks each new name
  in the readme. Lesson: a sync test cannot fail first; add a check of
  the new content itself.
- Tests failed first (3 of 5); +5 tests/test_s51_finance_categories.py;
  2159 passed, 10 deselected.
- Open: record this PR in HANDOFF in the next PR script.

## Session 51 (cont. 2) - 2026-11-27 - main (docs only)

- Recorded: PR #99 (584497e, merge 442a6ff, merged 2026-11-27 07:37
  local; CI run 45911806364 green) - OCR Finance: 11 more categories
  (19 in total, Other last). Failing-first 3 of 5; 2159 passed,
  10 deselected. Local branch removed by gh pr merge --delete-branch.
- User decisions (Session 51), closing the Session 50 (cont. 16) list:
  - Finance offered only with 2+ files: confirmed ('1-3 ok').
  - Version form 3.0.0 (user wrote '3.0'): confirmed.
  - Banner layout (signature 'Dr. Keith KW CHAN' and the magenta
    Credential link under the version line; launcher menu, .bat, .sh,
    venv shell): confirmed.
  - SaMD row rules (pipelines/samd/report.py), confirmed by the user
    ('ok') after the assistant recommended keeping all five:
    1 Colour/Clarity inside URINALYSIS named '- Urine' (_mark_urine);
    2 nameless value row takes its name from at most 2 lines above
      (_name_above; stops at blank, header, note or result);
    3 URINALYSIS section ends at 'Released By' or after 60 lines
      (_URINE_MAX = 60);
    4 exception words: apart from, aside from, other than, besides,
      save for, with the exception of, except (for) (_claim_part);
      'but' deliberately not added ('Protein is high but blood is
      normal' would hide blood);
    5 an exception part ends at the next comma or semicolon, else at
      the end of the sentence (known gap: no comma -> no warning).
- Now no Session 50 assistant default is left unconfirmed. Still an
  assistant default: the category spellings, order and overlaps of
  PR #99 (Session 51 cont. 1).
- Optional, not done: a read-only count of lines between 'URINALYSIS'
  and 'Released By' in the user's reports (counts only, no names or
  values) to check whether 60 can be tighter.
- No code change; tests unchanged: 2159 passed, 10 deselected.
- README Known Issues #2 and #3 and the older Next work unchanged.
- Open: record this PR in HANDOFF in the next PR script.

## Session 51 (cont. 3) - 2026-11-27 - branch s51-samd-page-end

- Recorded: PR #100 (fd9aa03, merge 7c4bcc3, merged 2026-11-27 07:53
  local; CI run 45913379880 green) - docs: Session 51, HANDOFF records
  PR #99 and the user's decisions.
- SaMD urine section, measured on the user's runs (counts only):
  D:\s51_urine_count.py first reported 'no Released By' and 31-38 lines
  - wrong: it matched 'Released By' at the line start, the code searches
  anywhere in the line. D:\s51_urine_pages.py follows parse_results
  exactly: 3 sections (runs 20261120_142307, _152500, _170939), all on
  page 7 of 7, each ending at 'Released By' after 23-26 lines, 18 rows,
  no page break inside. The 60-line guard never acted; no past report
  named another page's rows '- Urine'.
- Latent gap found: cli.py joins a file's pages ('--- page N (kind) ---')
  and parse_results reads the joined text, so a section without
  'Released By' ran into the next page for up to 60 lines.
- User decision (Session 51, option B over docs-only A): the urine
  section also ends at a page-break line (report._PAGE_BREAK). 'Released
  By' and the 60-line guard unchanged (rule 3 otherwise as confirmed).
- Real-run re-check: rows and rows named Urine per step-2 file the same
  before and after the change (10 files).
- SaMD readme lines mentioning the urine section: 6 (not edited
  here; update in the next docs PR if they describe the end rule).
- Assistant defaults (not confirmed): page-break pattern '^--- page \d+ \('
  (the exact cli.py marker); made-up test lines Glucose/Sodium/Potassium.
- Tests failed first (1 of 5); +5 tests/test_s51_samd_urine_page_end.py;
  2164 passed, 10 deselected.
- Open: record this PR in HANDOFF in the next PR script.

## Session 51 (cont. 4) - 2026-11-27 - branch s51-samd-layouts

- Recorded: PR #101 (160c876, merge 564013c, merged 2026-11-27 08:20
  local; CI run 45915935699 green) - SaMD: urine section also ends at a
  page break. Failing-first 1 of 5; 2164 passed; the user's 10 step-2
  files gave the same rows and Urine names before and after.
- User asked what happens when a report says 'Signed' instead of
  'Released By', and gave samples of two other labs (run 20261127_083749,
  1 photo + 2 scanned PDFs). The 2025 PDF has a urinalysis, four
  'Signed' lines and no 'Released By': its section ran to the end of
  the file (last page). The photo lab ends with 'Medical Technologist'.
- Found with counts and masked shapes (D:\s51_layout_look.py,
  s51_shape_look.py, s51_parser_look.py): the Session 49 parser was
  built on one lab's column order. Other labs: row numbers before the
  name, Chinese names after the English one, arrows before the value,
  value - range - unit order with (M). Results: rows missing (photo 9 of
  11 numbered rows, the whole 2025 blood count incl. 4 of 5 arrow rows),
  numbered rows named from the range line above (nameless-value path),
  and the reference limit read as the value ('6.00 < 5.20 mmol/L').
- Fix (this PR): parse_line now wraps the unchanged Session 49 parser
  (_parse_line_v1): one arrow anywhere -> H/L flag; leading row number
  dropped; value - range - unit order (_parse_vru); limit-as-value
  readings rejected; _parse_nameless refuses numbered rows
  (_numbered_row).
- Real-run re-check, run 20261127_083749 (old->new): 01 rows 2->8, with range 2->7, with flag 0->1, range-line name 2->0, limit as value 0->0;
  02 rows 53->53, with range 40->40, with flag 0->0, range-line name 5->5, limit as value 0->0; 03 rows 24->54, with range 10->47, with flag 0->5, range-line name 0->0, limit as value 7->0.
- Earlier runs (first lab's layout): unchanged.
- Assistant defaults (not confirmed): (M)/(F)-type marker dropped from
  the range; only a line with exactly one arrow gets the arrow flag;
  made-up test lines.
- Still open: labelled / sex bands not read (CPK Female/Male, CEA
  Non-smoker/Smoker, SCC 'Upto', PSA 'under 4 ng/ml', Vit D bands);
  range note lines in the 2024 PDF read as rows ('Optimal : < x');
  Globulin warning matched a sentence on tumour markers (value 19 vs
  'CA19-9', _value_cited not yet read); urine names by known tests
  (2 of 16 not in the assistant's list); SaMD readme lines 156-157 and
  249 still give the old end rule; 'Signed' ends no section.
- report.html of run 20261127_083749 was made by the old parser: re-run SaMD.
- Tests failed first (5 of 8); +8 tests/test_s51_samd_layouts.py;
  2172 passed, 10 deselected.
- Open: record this PR in HANDOFF in the next PR script.

## Session 51 (cont. 5) - 2026-11-27 - branch s51-samd-answer-check

- Recorded: PR #102 (fd4e3c6, merge fd3761c, merged 2026-11-27 10:17
  local; CI run 45927223681 green) - SaMD: read other labs' layouts.
  Failing-first 5 of 8; 2172 passed. Earlier runs parsed the same. Run
  20261127_083749 old->new: 01 rows 2->8, with range 2->7, flag 0->1,
  range-line names 2->0; 03 rows 24->54, with range 10->47, flag 0->5,
  limit-as-value 7->0; 02 unchanged (53 rows, 5 range-note rows remain).
- User re-ran SaMD (run 20261127_102001, new parser): 6 warnings. Assistant's
  reading: 5 false - Urea 5.4, Creatinine 88 and 100 in a 'from X to Y'
  trend sentence ('increased', 'rose'); Protein Total 69 g/L matched
  'ESR 69 mm/hr'; Glucose 6.4 HIGH 'called normal' in 'above the normal
  range'. 1 true - 7.0 mmol/L (a diagnostic threshold) not in the sources.
  Run 083749 earlier: Globulin 19 matched 'CA19-9'.
- Fix (this PR, check_answer only; table and status unchanged): new
  _cites_row replaces _value_cited for row matching (in-range check and
  _row_named): a number glued to letters (CA19-9) or starting a range is
  not a value; a number followed by a different unit is not that row
  (IU = U, micro sign = u); in the in-range check, numbers inside 'from X
  to Y' / 'X -> Y' are skipped. The called-normal check ignores 'above /
  below / outside / beyond / exceeds / higher than / lower than (the)
  normal'. _value_cited itself unchanged.
- Real-run re-check (warning counts only): 20261127_102001 in-range called abnormal 4->0, out-of-range called normal 1->0, numbers not in sources 1->1;
  20261127_083749 in-range called abnormal 0->0, out-of-range called normal 1->0, numbers not in sources 1->1. Earlier runs: changed in 1 run(s), accepted by the user (--accept-old).
- Assistant defaults (not confirmed): the unit word list for the unit
  check; trend skip only in the in-range check (a called-normal sentence
  with a trend still warns); a number with no unit after it still matches.
- Not yet checked by the user: report.html of 20261127_102001 (photo T4 /
  CA19.9 names and ranges, 2025 lipid values).
- Still open: labelled / sex bands (CPK Female/Male, CEA smoker bands, SCC
  'Upto', PSA 'under 4 ng/ml', Vit D bands); range-note rows in the 2024
  PDF; urine names by known tests; 'Signed' / 'Medical Technologist' end
  no urine section; SaMD readme end-rule lines 156-157, 249.
- Tests failed first (4 of 8); +8 tests/test_s51_samd_answer_check.py;
  2180 passed, 10 deselected.
- Open: record this PR in HANDOFF in the next PR script.

## Session 51 (cont. 6) - 2026-11-27 - branch s51-samd-labelled-ranges

- Recorded: PR #103 (2b666fd, merge 30e26f3, merged 2026-11-27 16:14
  local; CI run 45963902791 green) - SaMD: fewer false warnings in the
  answer check. Failing-first 4 of 8; 2180 passed. Run 102001 warnings
  4/1/1 -> 0/0/1 (left: 7.0 mmol/L threshold not in the sources); run
  083749 Globulin warning gone. Earlier run 20261120_182309 accepted
  (--accept-old): its row-4 warning first quoted sentence 4, where the
  value was only the start of a range ('9.9-9.9%' band, row unit mmol/L);
  it now quotes sentence 22 for the same row (D:\s51_old_run_look.py).
- Labelled ranges, measured with D:\s51_bands_look.py (masked shapes):
  photo (run 102001 step2_01) AFP and CA19.9 read; SCC 'Upto 2.5' read
  since PR #102 (HIGH, <=2.5, flag H); CPK (Female / Male lines), CEA
  (Non-smoker / Smoker lines) and Vitamin D (Recommended Range + 4 band
  lines) missing; PSA 'x ng/ml under 4 ng/ml' read, per the code, with
  the limit 4 as the value and the result inside the test name.
- Fix (this PR, report.py): a labelled band at the end of a result line
  and same-form band lines below it; '... Recommended / Reference Range'
  and the 'label range' lines below (max 6); 'under / below / less than
  N' -> '<N', 'over / above / more / greater than N' -> '>N', a repeated
  unit after the limit dropped (only when the line did not parse); a
  reading whose test name holds '<number> <row unit>' is refused. Band
  rows: ref = every band, '(value in band)' marks, status 'see bands'
  (no band picked: sex / smoking unknown), report flag kept. Band lines
  used are not read again (parse_results 'used').
- Real-run re-check, rows old->new: 102001 01 rows 8->11, see bands 0->3, no range 1->0, with flag 1->2;
  02 rows 50->51, see bands 0->1, no range 10->10, with flag 0->0; 03 rows 54->54, see bands 0->0, no range 7->7, with flag 2->2.
  083749 01 rows 8->11, see bands 0->3, no range 1->0, with flag 1->2.
- Earlier runs (first lab): unchanged.
- Assistant defaults (not confirmed): 'see bands' for sex / smoker /
  category bands (CPK with a value above both bands is not marked HIGH
  by the program; the lab's arrow shows); limit words and band-marker
  words as listed; up to 6 band lines; up to 4 label words.
- Still open: 2024 PDF lipid section - all 10 rangeless rows are
  reference-note lines read as results ('Normal : < 1.7 mmol/L' shape,
  limit as value); lipid results themselves not yet checked by the user;
  urine names by known tests; 'Signed' / 'Medical Technologist' end no
  urine section; SaMD readme end-rule lines 156-157, 249; user's by-eye
  check of report.html (run 102001 made before PR #103 and this PR).
- Tests failed first (5 of 7); +7 tests/test_s51_samd_labelled_ranges.py;
  2187 passed, 10 deselected.
- Open: record this PR in HANDOFF in the next PR script.
## Session 51 (cont. 7) - 2026-11-27 - SaMD: reference-note lines are not results

- Recorded: PR #104 (cfb89ab, merge aec1cd3, merged 2026-11-27 16:42 local; CI run 45967530896 green) - SaMD: read labelled ranges. 5 of 7 new tests failed first; 2187 passed, 10 deselected.
- User checked against the PDFs after PR #104 ('all confirmed with pdf'): CPK, CEA, Vitamin D, PSA and SCC rows, and step2_02 line 271 (a lipid risk-factor note, not a result).
- PR #104 check run showed one new row in the 2024.08 PDF (run 20261127_102001 step2_02 line 271, value 'x-y', status 'see bands'); user chose option A: merge PR #104, remove the row here with the other note rows.
- Assistant correction: line 274 (name, value, unit, limit) was thought to be a real result left without a range; D:\s51_lipid_look.py showed it already has its range. All 11 rows without a range (or with a range as value) in that file are reference notes.
- Fix (pipelines/samd/report.py): new _is_note_row; parse_line returns None for a row with no printed range (or a range as the value), no H/L flag, and a note word in the test name (normal, optimal, desirable, borderline, high, low, risk, factor(s), target, patient(s), adult(s), ref, recommended, ideal, goal). 'high/low density' and 'high/low sensitivity' do not count.
- Rule chosen with D:\s51_note_rule_look.py (read-only): R1 (note word) removes 24 rows: 11 in 20261127_102001 step2_02 and 13 in 20261127_083749 step2_02 (two more there, lines 228 and 230: the same PDF transcribed differently); 0 in every other file. R2 (note word plus colon, '<'/'>' or range value) rejected: it misses the '... - Low risk 9.9' note lines (219, 220).
- Known limit: a real result with a note word in its name, no printed range and no flag would be dropped.
- Not changed: 42 rows without a range and without a note word (text results, HbA1c without bands etc.).
- Tests: +6 (tests/test_s51_samd_note_lines.py), 4 failed first; 2193 passed, 10 deselected.
- Reports made before this PR (runs 20261127_083749, 20261127_102001) are out of date; re-run SaMD.
- Open: Readme/readme_SaMD_pipeline.txt not yet updated for PR #101, PR #104 and this PR; '- Urine' naming for known urine tests only; record this PR in HANDOFF in the next PR script.
## Session 51 (cont. 8) - 2026-11-27 - main (docs only)

- Recorded: PR #105 (b9e75ea, merge 22db194, merged 2026-11-27 17:31 local; CI run 45974138310 green) - SaMD: reference-note lines are not results. 4 of 6 new tests failed first; 2193 passed, 10 deselected. Only the 24 planned note rows went (13 in 20261127_083749 step2_02, 11 in 20261127_102001 step2_02); every other step-2 file parses as before.
- Before PR #105 was applied the user confirmed run 20261127_083749 step2_02 line 228 is a note (lines 228 and 230 were the two extra rows there).
- Assistant mistake: the first PR #105 script used Path.read_text(newline=...), which needs Python 3.13 (venv is 3.11). It crashed at the first file read; nothing was changed. Fixed with open(..., newline='').
- SaMD re-run 20261127_173019 (Ollama qwen3-vl:30b-a3b-instruct, same three files, typed text 'third_test'), the first run with PR #104 and PR #105: the user checked the report against the PDFs and the scan: all OK (2024.08 lipid section shows only real results; CPK, CEA, Vitamin D, PSA and SCC as after PR #104).
- Warnings in that run: 2, both correct (the answer was wrong, not the checker): Creatinine 100 umol/L (62 - 115) called elevated; PSA 1.013 ng/ml (0.00 - 4.00) called raised. The false warnings fixed by PR #103 did not return.
- Not checked by code: the answer named CKD stage 3 with eGFR 68 (KDIGO G2 is 60-89, G3 below 60; CKD also needs > 3 months or markers of kidney damage). Option, not planned: warn when a named CKD stage does not match an eGFR in the table.
- Readme/readme_SaMD_pipeline.txt: section 'Session 51 changes (2026-11-27)' appended (PR #101 to PR #105); line 157 now also names the page break (PR #101).
- No code change; tests unchanged: 2193 passed, 10 deselected.
- Open: '- Urine' naming only for known urine tests (a report ending in 'Signed' instead of 'Released By'); README Known Issues #2 (WeasyPrint) and #3 (geo-restriction); older Next work; record this PR in HANDOFF in the next PR script.
## Session 51 (cont. 9) - 2026-11-27 - SaMD: '- Urine' only for known urine test names

- Recorded: PR #106 (bce7540, merge f111070, merged 2026-11-27 18:55 local; CI run 45985890449 green) - docs: Session 51, HANDOFF records PR #105 and run 173019; SaMD readme. 2193 passed, 10 deselected; readme test accepted the new line 157 wording.
- D:\s51_urine_names_look.py (read-only; English test names only, no values): 6 step-2 files have a urine section (17 rows each in 20261120_142307 / _152500 / _170939, 16 each in 20261127_083749 / _102001 / _173019); 30 distinct names, all urinalysis items; 0 rows after a 'Signed'-type line inside a section. Script matches results.json for 083749, 102001 and 173019; 20261120_170939 results.json has 0 '- Urine' rows (assistant guess, not checked: made before the naming existed).
- Assistant correction: earlier messages said 2 of the 16 '- Urine' rows in the 2025.07 PDF were not urine names; wrong (the old look script compared with a short list missing 'Sp. Gravity', 'Leuk. esterase'). No wrong '- Urine' row seen in the user's runs; this PR is a guard.
- Fix (pipelines/samd/report.py): new _URINE_NAME (name starts: ph, sp, specific gravity, protein, glucose, ketone, bilirubin, urobil, blood, nitrit, leuc, leuk, rbc, wbc, epith, cast, granular, hyaline, crystal, bacteria, yeast, mucu, muco, colour/color, clarity, appearance, others); inside a URINALYSIS section only these are named '- Urine'; a /HPF or /LPF unit is still named anywhere. Prefixes so AI misspellings (Urobiligen, Urobililogen) still match. User confirmed the list ('ok'), including 'Others'.
- Known limit: names shared with blood tests (Glucose, Protein, Blood, Bilirubin) cannot be told apart by name.
- Real runs: every step-2 file parses the same as before.
- Open: four names hold a result ('Blood Trace *', 'Mucus +', 'Granular Cast Nil', 'Hyaline Cast Nil'); waiting for the user to say what the Result column shows. README Known Issues #2 and #3; CKD-stage check (option); record this PR in HANDOFF in the next PR script.
- Tests: +7 (tests/test_s51_samd_urine_names.py), 3 failed first; 2200 passed, 10 deselected.
## Session 51 (cont. 10) - 2026-11-27 - SaMD: urine rows printed as result - reference - unit

- Recorded: PR #107 (29b45af, merge f21f1c3, merged 2026-11-27 19:26 local; CI run 45990264447 green) - SaMD: '- Urine' only for known urine test names. 3 of 7 new tests failed first; 2200 passed, 10 deselected; every step-2 file parsed as before.
- CORRECTION to Session 51 (cont. 8): run 20261127_173019 was not 'all OK'. The user found in report.html (2025.07 PDF) 'Blood - Urine 尿血 Trace *' with result NEGATIVE (the result had moved into the name; the lab's abnormal 'Trace *' showed as negative / no range), the same shift for Hyaline and Granular Cast ('Nil' in the name), and reported urine Protein 1+ missing.
- D:\s51_urine_text_look.py (read-only) on 173019 step2_03: this lab prints name - result [*] - reference [- unit]; the parser expects result - unit - reference. Wrong rows: Blood (Trace * Negative), Mucus (+ Nil, abnormal hidden), Hyaline / Granular Cast (Nil Nil /HPF), Bacteria / Yeast (Nil Nil, 'Nil' read as unit); no row for WBC, RBC, Ep. Cell ('x (- y) < z cells/ul'). Protein 1+ IS read there (1+, ref Negative, HIGH); HIGH rows sort to the top of the table. Waiting for the user to say whether it is in report.html.
- Assistant mistakes: guessed the cause was mixed-case 'Trace' (wrong: the '*' is) and that Protein was dropped (wrong for 173019). The look script printed raw lines and so showed the name of the lab staff member who signed the report (not the patient); later scripts print parsed fields only. Check runs since PR #102 compared old with new code only, so they could not see rows both read wrongly.
- Fix (pipelines/samd/report.py): _URINE_PAIR, _pair_text_status, _parse_urine_pair; in parse_results, inside a URINALYSIS section, a line with no row or a row with no reference is read as name - result [*] - reference [- unit]. '*' becomes the report flag. TRACE, +, 1+ to 4+, POSITIVE against Negative / Nil are HIGH; count ranges get a status from the '<N' limit.
- Not in this PR: Colour / Appearance 'Yellow Yellow' (still no row); 'Crystals (1) Nil' (one value); 'Ep. Cell' not in _URINE_NAME (no '- Urine', harmless).
- Real runs: the first lab's runs (20261120_*) parse the same; 2025.07 PDF rows change as shown in the check run.
- Tests: +7 (tests/test_s51_samd_urine_pairs.py), 6 failed first; 2207 passed, 10 deselected.
- Open: re-run SaMD and check the 2025.07 urine rows against the PDF; Protein 1+ question; README Known Issues #2 and #3; CKD-stage check (option); record this PR in HANDOFF in the next PR script.
## Session 51 (cont. 11) - 2026-11-27 - main (docs only)

- Recorded: PR #108 (f2ab2cc, merge 28ddff7, merged 2026-11-27 20:05 local; CI run 45995476280 green) - SaMD: urine rows printed as result - reference - unit. 6 of 7 new tests failed first; 2207 passed, 10 deselected; first lab's runs (20261120_*) parse as before; 2025.07 PDF urine rows 54 -> 57 in runs 083749, 102001, 173019.
- Corrections to the cont. 10 log: Protein 1+ was NOT missing. It is in report.html (value 1+, ref Negative, HIGH; HIGH rows sort to the top of the table); the user had misread it ('sorry my mistake'). No Protein bug. RBC: user checked the PDF: 10-17 against < 9 cells/ul, lab printed no mark; HIGH is correct (status is computed from the printed range, not the lab's flag).
- SaMD re-run 20261127_200428 (Ollama qwen3-vl:30b-a3b-instruct, same three files, typed text 'final_check'), the first run with PR #108: user checked the 2025.07 urine rows against the PDF: all match (Protein 1+, Blood TRACE *, Mucus +, RBC 10-17 HIGH; casts, Bacteria, Yeast NIL against Nil; WBC and Ep. Cell present).
- Warning in that run: 1, correct: Creatinine 100 umol/L (62 - 115) called elevated. The answer again named CKD stage 3 with eGFR 68 (KDIGO G2).
- GAP found by the user: the answer does not mention any urine result (Protein 1+, Blood trace, RBC 10-17, Mucus +, all HIGH in the table). check_answer warns only when a result is called the wrong thing, not when an abnormal result is left out. Next: a read-only count of abnormal rows not named in each answer, then a PR adding a warning 'Abnormal results not mentioned in the answer'.
- Readme/readme_SaMD_pipeline.txt: the PR #106 'Session 51 changes' known limit ('can still name other rows on the same page') was out of date after PR #107; now says only blood rows whose name is also a urine test (Glucose, Protein, Blood, Bilirubin) can still be named '- Urine'. Assistant mistake: not updated in PR #107.
- No code change; tests unchanged: 2207 passed, 10 deselected.
- Open: abnormal-results-not-mentioned warning (next); CKD-stage check (option); Colour / Appearance 'Yellow Yellow' and 'Crystals (1) Nil' not read; README Known Issues #2 (WeasyPrint) and #3 (geo-restriction); record this PR in HANDOFF in the next PR script.
## Session 51 (cont. 12) - 2026-11-27 - SaMD: warn when the answer leaves out abnormal results

- Recorded: PR #109 (25ddce2, merge 776ba9f, merged 2026-11-27 21:08 local; CI run 46004234593 green) - docs: Session 51, HANDOFF records PR #108 and run 200428; SaMD readme. Docs only; 2207 passed, 10 deselected; SaMD readme 'Signed' known-limit sentence updated.
- D:\s51_unmentioned_look.py (read-only; English test names and statuses only), table rebuilt with today's code: run 20261127_200428 has 15 abnormal rows and the answer leaves out 8 (loose rule), including all four urine rows the user found missing (Protein, Blood, RBC, Mucus). Other runs from today: 083749 6, 102001 9, 173019 10; 20261120 runs 0-3.
- Rules compared: 'strict' (full name) gave false 'named' for urine RBC / Blood (the answer spoke of blood RBC and 'blood') and Protein(Total) ('total'); the checker's _row_named needs value and unit, so it missed rows named without a value (Albumin, Protein(Total), RBC Count). 'Loose' chosen; user confirmed ('OK').
- Fix: report.unmentioned_abnormal(rows, answer) appended to pipelines/samd/report.py; pipelines/samd/cli.py adds its result to the check_answer warnings. Abnormal = HIGH, LOW, ABNORMAL, or 'see bands' with the lab's own flag (e.g. CPK). Named = a distinctive English word of the test name in the answer (total, free, serum, count, ... ignored); a urine row (' - Urine', or /HPF, /LPF unit) needs 'urine' / 'urinary' in the same sentence. One warning; urine results grouped; repeated names once.
- Known limit: a word used in another sense ('C-reactive protein') counts as named; the warning reduces silent omissions but cannot rule them out.
- Real runs: parsing unchanged; the warning each run would get was shown in the check run.
- Tests: +6 (tests/test_s51_samd_unmentioned.py), 6 failed first; 2213 passed, 10 deselected.
- Open: re-run SaMD to see the new warning; CKD-stage check (option); Colour / Appearance 'Yellow Yellow' and 'Crystals (1) Nil' not read; README Known Issues #2 (WeasyPrint) and #3 (geo-restriction); record this PR in HANDOFF in the next PR script.
## Session 51 (cont. 13) - 2026-11-27 - SaMD: CKD stage in the answer against the eGFR

- Recorded: PR #110 (98ce161, merge 7b37e06, merged 2026-11-27 21:32 local; CI run 46007703064 green) - SaMD: warn when the answer leaves out abnormal results. All 6 new tests failed first; 2213 passed, 10 deselected; parsing unchanged. Run 20261127_200428 would list: Platelet Count, Protein(Total), Globulin, Platelets; urine: Protein, Blood, RBC, Mucus. Not yet checked: whether report.html shows the cli.py warnings.
- User asked to add the CKD-stage check before the next SaMD re-run, so one re-run tests PR #110 and this PR.
- Why: runs 20261127_173019 and 20261127_200428 named 'CKD stage 3' with eGFR 68 (KDIGO G2 is 60-89; G3 is 30-59).
- Fix: report.ckd_stage_mismatch(rows, answer) appended to pipelines/samd/report.py; pipelines/samd/cli.py adds it after the PR #110 line. eGFR from the table row (name eGFR / GFR / estimated glomerular); if none, from 'eGFR ... N' in the answer. Stage forms: 'CKD stage 3', 'chronic kidney disease (CKD) stage 3', 'stage 3 CKD', 'CKD G3a'. KDIGO: G1 >=90, G2 60-89, G3a 45-59, G3b 30-44, G4 15-29, G5 <15; stage 3 = G3a or G3b; '>N' / '<N' values handled. A stage after not / no / without / rule out / exclude / unlikely / risk / progress / prevent / avoid in the same sentence is skipped.
- Known limits: only stage vs eGFR is checked, not whether CKD is the right diagnosis (needs > 3 months or markers such as proteinuria); with two eGFR values a stage fitting either is accepted; negation is a word list.
- Real runs: the check run showed the warning each run would get; 173019 and 200428 warn.
- Tests: +7 (tests/test_s51_samd_ckd_stage.py), 7 failed first; 2220 passed, 10 deselected.
- Open: re-run SaMD and check both new warnings (and whether report.html shows them); Colour / Appearance 'Yellow Yellow' and 'Crystals (1) Nil' not read; README Known Issues #2 (WeasyPrint) and #3 (geo-restriction); record this PR in HANDOFF in the next PR script.

## Session 51 (cont. 14) - 2026-11-27 - SaMD eGFR value-only row
- PR #111 (4dc8ef8, merge 43e03cc, merged 2026-11-27 21:49 local; CI run 46010087383 green) - SaMD: CKD stage in the answer against the eGFR. 7 of 7 new tests failed first; 2220 passed, 10 deselected.
- SaMD re-run 20261127_215019 (Ollama qwen3-vl:30b-a3b-instruct, same three files, typed 'urine_check'): both new warnings shown in the terminal and in report.html, both correct. Not mentioned: CPK, RBC Count, Platelet Count, Monocytes, Globulin, RBC, Platelets, ESR; urine: Blood, RBC, Mucus. CKD: answer named stage 3 and 3a with eGFR 68 (G2).
- User confirmed the 2025.07 PDF prints eGFR 68. The table had only the 2024.08 row (>=60): the AI took 68 from the transcription correctly; the parser missed the row.
- D:\s51_egfr_look.py (read-only): in all five 20261127 runs the 2025.07 line is 'e-GFR <Chinese>, <Chinese> 68' - name and value only; unit in a note below ('eGFR unit: ml/min/1.73m2'), reference in a note ('eGFR >90 is normal unless there is other evidence of kidney disease'). Every reader returned None. The 2024.08 row (>=60) is read in every run, also when split over three lines (name, Chinese line, value line; _name_above).
- Fix: _parse_egfr_only after parse_line in report.py; parse_line keeps its old rules and falls back to it, eGFR only. Value as printed; unit and reference left empty (status 'no range'), not taken from the notes (user may still choose '>90' from the note later). Note lines starting with a number are not read.
- 3 of 5 new tests failed first; 2225 passed, 10 deselected. Real-run re-check: one new row (value 68) in step2_03 of each 20261127 run; nothing else changed.
- Known limit: value-only rows of other tests are still not read.
- Still open: (1) urine Protein counted as mentioned in run 215019 although the answer never gives 1+ (check should need the result value in the sentence); (2) 'mild elevation in ... creatinine (100 umol/L)' got no in-range-called-abnormal warning (word list may lack 'elevation'; not yet checked); (3) Colour/Appearance 'Yellow Yellow', 'Crystals (1) Nil'. Record this PR in HANDOFF in the next PR script.

## Session 51 (cont. 15) - 2026-11-27 - SaMD answer checks: urine value, 'elevation'
- PR #112 (de1adb4, merge 5f931b4, merged 2026-11-27 23:01 local; CI run 46020821514 green) - SaMD: read the eGFR row printed as name and value only. 3 of 5 new tests failed first; 2225 passed, 10 deselected. Real runs: one new row (e-GFR 68, no range) in step2_03 of each 20261127 run, nothing else; CKD warning for run 215019 now also shows 'eGFR 68 (table) = G2'.
- D:\s51_answer_gaps_look.py (read-only) on run 215019 gaps: (1) urine Protein 1+ counted as mentioned because a urine row only needed 'urine' + test word in one sentence ('Urine protein quantification ... proteinuria'); (2) 'mild elevation in ... creatinine (100 umol/L)' not warned: _ABNORMAL had 'elevated' but not 'elevation'.
- Fix: urine rows count as named only with the result value in the same sentence (1+, trace, +, 10-17; en dash accepted), _value_in_sentence; blood rows unchanged. _ABNORMAL gains 'elevations?'. Not added on purpose: 'lower' ('lower urinary tract symptoms'), 'declined' ('eGFR has declined ... 88 umol/L creatinine'), rise/rose/increase (trend rule).
- Known limits: 'proteinuria' without the value now warns (safe side); 'due to elevated urea and creatinine' without a number still gives no warning.
- 2 of 6 new tests failed first; 2231 passed, 10 deselected.
- Still open: Colour/Appearance 'Yellow Yellow', 'Crystals (1) Nil'; optional '>90' eGFR note as reference. Record this PR in HANDOFF in the next PR script.

## Session 51 (cont. 16) - 2026-11-27 - SaMD: 'urinalysis' is a urine word
- PR #113 (8198667, merge 4db6405, merged 2026-11-27 23:15 local; CI run 46023029199 green) - SaMD: answer checks - urine results need the value; 'elevation'. 2 of 6 new tests failed first; 2231 passed, 10 deselected. Applied with --accept-old: runs 083749 and 102001 gained 'urine: Protein' in the not-mentioned warning; run 215019 gained urine Protein and the Creatinine 100 'mild elevation' in-range warning; other runs same.
- Before --accept-old, D:\s51_protein_look.py (read-only) printed every 'protein' sentence of runs 083749, 102001, 215019: none gives the urine Protein value (1+). 083749 even says 'No proteinuria ... is reported' and 'no overt proteinuria on urinalysis'. The one 102001 sentence flagged by the look script had 'trace blood', not the protein value. Both new warnings correct.
- Fix (this PR): _URINE_SENTENCE matches urine, urinary and urinalysis, so 'Urinalysis shows protein 1+' counts as naming urine Protein. _row_named unchanged (it already reads the value). Value rule of PR #113 kept: 'urinalysis' without the value still warns.
- 2 of 5 new tests failed first; 2236 passed, 10 deselected.
- Still open: (1) negative statements about a HIGH urine result without a number ('No proteinuria', 'Normal urine RBC' in run 083749) give no called-normal warning; only the not-mentioned warning catches Protein, indirectly; needs a read-only look first. (2) Colour/Appearance 'Yellow Yellow', 'Crystals (1) Nil'. (3) optional '>90' eGFR note as reference. Record this PR in HANDOFF in the next PR script.

## Session 51 (cont. 17) - 2026-11-27 - SaMD: denied urine findings, negated abnormal words
- PR #114 (00f370b, merge b032581, merged 2026-11-27 23:23 local; CI run 46024266951 green) - SaMD: 'urinalysis' counts as a urine word. 2 of 5 new tests failed first; 2236 passed, 10 deselected; all 7 runs same.
- D:\s51_called_normal_look.py (read-only) rebuilt every table with today's parser. Lesson: saved results.json is out of date for runs made before later parser PRs (083749: 9 abnormal rows missing; 102001 and 173019: urine Blood, Mucus, RBC missing; 20261120 runs: most rows). The PR #113/#114 check runs compared on results.json, so their 'same' for those runs did not cover the missing rows. A real SaMD run always parses fresh; from this PR on, PR scripts rebuild tables with parse_results.
- With the rebuilt table, 'Normal urine RBC' (083749) already warns (out-of-range called normal) - not a code gap.
- Real gaps found: (1) denials by medical term not linked to the row: 'No proteinuria', 'no overt proteinuria' (083749, urine Protein 1+), 'no hematuria confirmed' (102001, urine Blood trace, RBC 10-17). (2) 'There is no evidence of anaemia as ... RBC count is 4.45 (both within normal range)' (083749, RBC 4.45 LOW 4.50-6.30): 'anaemia' counted as an abnormal word, so no called-normal warning.
- Fix: denied_urine_findings (no/not/without/absence of/negative for/nil up to 3 words before proteinuria, albuminuria, haematuria, pyuria, glycosuria, ketonuria; matching urine row HIGH/ABNORMAL); one line in cli.py after the CKD line. _abnormal_claim replaces _ABNORMAL.search: an abnormal word with a negation up to 3 words before it in the same clause is not an abnormal claim.
- Known limits: the second 083749 'no evidence of anaemia' sentence also has 'elevation in ESR', so still no warning; 'proteinuria is absent' not read; 'no data on proteinuria' may warn. Found by the first check run (stopped, nothing changed): a value written with the table's own spaced unit ('4.45 x 10^12/L') is not linked to the row by _row_named; the answers' form 'x10<superscript 12>/L' works. Not yet looked at.
- 7 of 8 new tests failed first; 2244 passed, 10 deselected.
- Still open: Colour/Appearance 'Yellow Yellow', 'Crystals (1) Nil'; optional '>90' eGFR note as reference. Record this PR in HANDOFF in the next PR script.

## Session 51 (cont. 18) - 2026-11-28

Previous PR: PR #115 (1adbc45, merge afc58c0, merged 2026-11-27 23:41 local; CI run 46026943872 green) - SaMD: warn on denied urine findings; negated abnormal words.

Fresh run 20261127_234356 (Ollama qwen3-vl:30b-a3b-instruct, 3 files): the three
warnings were correct. Two read-only looks (D:\s51_look_answer_gaps.py, _gaps2.py)
found three matching gaps:
- 'RBCs' (plural) did not name the urine RBC row -> false 'not mentioned'. The en dash
  in '10-17' was already handled by _value_in_sentence.
- 'Urinary albumin-to-creatinine ratio' named serum Albumin (LOW, 2024), so Albumin
  was left out of the not-mentioned list (also in 083749, 102001, 200428, 215019).
- _DENY_RE allowed no comma between 'No' and the term: 'No proteinuria, haematuria,
  or ...' denied Protein only.
Change: unmentioned_abnormal reads sentences with _RATIO_PHRASE (albumin/protein-to-
creatinine ratio) removed; for urine rows only, _PLURAL_ABBR reads 'RBCs' as 'RBC'.
First check-only run applied the plural to blood rows too: urine '10-17 RBCs/ul' then
named blood RBC Count / RBC (LOW) in 234356 and 173019; the urine-only rule and the
guard test test_urine_rbcs_does_not_name_blood_rbc fix that.
_DENY_RE allows commas and stops at but/however/although/though/yet/whereas/except;
this also stops 'No proteinuria but haematuria is present' being read as a denial.
Tests: tests/test_s51_samd_mention_deny.py (11; 5 fail first). Old vs new
compared on the saved results.json of the runs (not rebuilt; old runs may miss rows).
Still open from the same run: AFP 2.24 'mild elevation' not warned because 'within'
anywhere in the sentence skips it (check_answer, _NORMAL; '..., but all tumour markers
remain within non-cancerous ranges'); Vitamin D 35.9 called 'insufficient' while in
the 'Enough 30-100' band (no band-name check yet); 'if PSA remains elevated' (no
number, known limit).

## Session 51 (cont. 19) - 2026-11-28

Previous PR: PR #116 (7960bbd, merge 7fb88c0, merged 2026-11-28 05:44 local; CI run 46072001990 green) - SaMD: plural abbreviations (urine), urine ratios, comma lists.

Run 20261127_234356: 'Supported by elevated SCC (2.94 ng/ml) and mild elevation in AFP
(2.24 ng/ml), but all tumour markers remain within non-cancerous ranges.' gave no
warning although AFP 2.24 is in range (<15.0): check_answer skipped the whole sentence
because _NORMAL ('within') matched anywhere in it (look D:\s51_look_answer_gaps2.py).
Change: the in-range-called-abnormal loop judges each clause (report._clauses,
_CONTRAST: ';', but, however, although, though, whereas); a clause warns when it cites
the row (_clause_cites), has an abnormal claim (_abnormal_for_row) and no normal/within
word. The warning still quotes the whole sentence. User decision: 'AFP 2.24 is
elevated, but within the normal range' warns (self-contradicting).
First check-only run showed two false warnings, fixed before apply: 'CRP is low at
0.8 mg/L (<5.0)' (170939; 'low' for a '<X' range is not abnormal, and 'high' for a
'>X' range) and GGT 10 taken from '4.45 x 10(sup)12/L' (200428).
First apply stopped at the full suite (nothing pushed; local branch undone):
rewriting the '10' of 'x10e9' in every clause broke the unit match of 'WBC 4.9 x10e9/L
is low.' (tests/test_s49_samd_answer_checks.py::test_unit_x10_is_not_a_time_word).
Now only a row whose value is 10 reads the clause with that '10' hidden (_EXP_TEN);
the WBC sentence is a guard test in the new file. Lesson: the in-memory check runs
only the new tests; old tests guard old behaviour - put a known old case in the new
file when a change touches shared matching.
New true warnings: LDL 1.71 'elevated' (102001), 'borderline high' (173019); PSA 1.013
'elevated ... but within' (102001); cholesterol 3.35 / LDL 1.71 'elevated ... but
within' (200428); AFP (234356).
Tests: tests/test_s51_samd_clause_split.py (10; 4 fail first, 3 guards).
Still open: Vitamin D 35.9 called 'insufficient' while in the 'Enough 30-100' band
(band-name check; word list needs the user's approval); 'if PSA remains elevated'
(no number, known limit); the 'x 10^12' exponent may also be read as a value of a
row valued 10 by _cites_row in other checks (only the in-range clause check is guarded).

## Session 51 (cont. 20) - 2026-11-28

Previous PR: PR #117 (2526e90, merge 105d89d, merged 2026-11-28 06:07 local; CI run 46074448696 green) - SaMD: in-range result called abnormal, per clause.

Run 20261127_234356: Vitamin D 35.9 ng/ml (band 'Enough 30-100') was called
'insufficient' ("in the 'insufficient' range per source, which defines <10 as
deficiency, 10-30 as insufficient, and >30 as sufficient"); no check compared band
names. New report.band_name_mismatch(rows, answer); cli.py calls it after
denied_urine_findings. Rules approved by the user (Session 51 cont. 19 close):
1) word list: deficient/deficiency -> Lack/Deficiency band; insufficient/
insufficiency -> Insufficiency; sufficient/adequate/enough -> Enough/Sufficiency;
toxic/toxicity/toxicosis/excess -> Toxicosis/Toxicity. 2) A band word right after a
range and 'as' is a definition (_DEF_BEFORE). 3) Only rows whose band labels are all
in the list (CPK Female/Male, CEA Non-smoker/Smoker skipped). 4) Per clause
(_clauses, _clause_cites); negated words skipped (_NEG_BEFORE).
Tests: tests/test_s51_samd_band_name.py (10; all fail first - new
function and cli line). Old vs new compared on the saved results.json of the runs.
Known limits: definitions not in 'range as word' form ('30-100 = sufficient') count
as claims; 'enough' is a common word (only read in a clause with the value).

## Session 52 - 2026-11-28

Previous PR: PR #118 (c60194f, merge dbd6ccd, merged 2026-11-28 06:21 local; CI run 46075898449 green) - SaMD: band name in the answer.

Opening check (D:\s52_look.py): VERSION 3.0.0, tag v3.0.0; README Tests 2275 =
collected 2275 (10 deselected); Open Issues = Known Issues = [2, 3]; main = dbd6ccd
clean, local branches: main. The closed-issue citation grep was not run (no issue
citations touched). User: finish the remaining tests before one full SaMD run.
Probes on short sentences confirmed and fixed (report.py):
- 'RBC 4.45 x 10^12/L is within normal range' gave no warning: 'x' is in _TIME_WORDS,
  so the value was skipped; 'x10e12/L' did not match unit 'x 10^12/L'. _pow10 writes
  power-of-ten units one way ('x10^12') in _cites_row for the text and the row unit;
  the '10' of 'x 10(sup)12' is then no value in any check (open item from cont. 19).
- 'Proteinuria is absent' / 'was not seen' were not denials: _DENY_RE gets patterns
  for a negation after the term (absent, not seen/detected/present/found, negative,
  nil), stopping at contrast words.
- 'No data on proteinuria' warned, 'does not exclude proteinuria' was a denial: the
  words before the term stop at data/information/results/records/mention/tests/
  tested/testing/measured/assessed/checked/exclude/rule.
- 'C-reactive protein' named Protein(Total): _named_protein (not-mentioned check).
- Parser: 'Colour 中 Yellow Yellow' / 'Appearance 中 Clear Clear' (any case, reference
  word) and 'Crystals (n) 中 Nil' rows (_parse_s52_extra after parse_line); 'Ep. Cell'
  added to _URINE_NAME. Assistant defaults: colour equal to its reference = normal,
  RED/BROWN/TURBID = ABNORMAL, other differing word = unclear; Crystals without a
  reference = no range.
Tests: tests/test_s52_samd_checks_parser.py (17; 13 fail first, 4 guards).
Warnings compared on saved results.json; parser compared on rows rebuilt from case.md.
Known limit kept: claims with no number ('if PSA remains elevated', 'due to elevated
urea and creatinine'). Still the user's choice: eGFR note '>90' as reference (default
no). A unit with a different exponent ('4.45 x10(sup)9/L' for RBC) no longer names the
row. Next: one full SaMD run on the three files.

## Session 52 (cont. 1) - 2026-11-28

- Recorded: PR #119 (27fe6d4, merge 474b299, merged 2026-11-28 06:53 local; CI run 46079183075 green) - SaMD: units, denials, urine parser leftovers.
- This PR: SaMD 'not mentioned' check accepts plural test words ("platelets" names Platelet Count); short capital forms (RBC, WBC, ESR) stay exact, so urine "RBCs" still never names blood RBC rows.
- Parser: a result line with a lone '-' in the unit column is read (dash dropped, line read again; refused if low > high or the value changes). Found in run 20261128_065727: the 2024 A/G Ratio row (up arrow, above range) was missing from the table; the AI had read it correctly. The user confirmed the row against the PDF.
- A/G Ratio counts as named only by "A/G" or "albumin/globulin" (before, any word "ratio", including "albumin-to-creatinine ratio", named it).
- Tests: 12 new (6 fail first, 6 guards); suite 2304 passed, 10 deselected.
- Comparisons now rebuild each run's table from case.md with old and new parser; the old rebuild of the newest run equals its results.json.
- Open: claims without numbers (e.g. "normal albumin levels" when the 2024 albumin is LOW; "remains elevated"); answers suggesting tests already done (serum albumin, total protein); eGFR ">90" note (default no).

## Session 52 (cont. 2) - 2026-11-28

- Recorded: PR #120 (662435f, merge 80d465d, merged 2026-11-28 08:33 local; CI run 46088355541 green) - SaMD: plural test names, lone '-' unit column, A/G naming.
- Found in run 20261128_084253: the AI writes the 2024 white-cell differential numbers in the right order (% then absolute per cell) but puts the names on the wrong lines (or none), so a low absolute count was named after another cell, or dropped. The user confirmed the 2024 values against the PDF. In 2 runs the absolute numbers were lost in step 2.
- This PR: parse_results re-pairs the differential by position (report order), only if the names present are in order and every pair passes WBC x % = absolute (15%, at least 0.15); partial blocks re-pair their full pairs. Absolute rows are '<cell> (absolute)'. New differential_problems(described) warning in cli.py: absolute counts missing, block read in part, or check failed (rows kept). 'absolute' alone no longer names a row.
- Also: a dipstick grade ('1+') is no longer read as a value; it gave a false in-range warning for the new Basophils 1 % row in run 20261127_173019.
- Tests: 15 new (10 fail first, 5 guards); suite 2319 passed, 10 deselected.
- Local only: reference/SaMD/ holds copies of the three SaMD lab reports for development; it is ignored through .git/info/exclude (never committed). Lesson: never ignore all of reference/ - it holds tracked SR samples; tests/test_gitignore_input.py failed when the rule was 'reference/' (caught by the local full suite, not CI).
- Open: answers denying a blood finding ('no significant lymphopenia') are not checked; step-2 prompt could ask for % and absolute on one line (separate decision); claims without numbers; answers suggesting tests already done; eGFR '>90' note (default no).

## Session 52 (cont. 3) - 2026-11-28

- Recorded: PR #121 (fc82894, merge 9443d41, merged 2026-11-28 10:41 local; CI run 46099103759 green) - SaMD: white-cell differential re-paired by position, WBC x % check.
- This PR: two new answer checks on finding words linked to rows and direction (anaemia -> Hb LOW, lymphopenia -> Lymphocytes (absolute) LOW, hypercalcaemia -> Calcium HIGH, ... 23 words). denied_blood_findings: the answer denies a finding the table shows. unsupported_findings: the answer claims a finding while every matching row is read and none is in that direction. Not counted: 'no symptoms/signs/mention of', 'rule out', 'screen for', 'risk of', 'unlikely', 'if ... develops'; urine rows; tests not in the table.
- Found in run 20261128_084253: 'no significant ... lymphopenia' (Lymphocytes (absolute) LOW) and 'if hypercalcemia persists' (both calcium results normal).
- Tests: 19 new (all fail first: new functions); suite 2338 passed, 10 deselected.
- Open: answers suggesting tests already done (needs a qualifier list: 'CPK isoenzymes' names CPK); step-2 prompt could ask for % and absolute on one line (user decision); 'normal albumin levels' across two dates; eGFR '>90' note (default no).

## Session 52 (cont. 4) - 2026-11-28
- Previous PR: PR #122 (8509899, merge 45218f1, merged 2026-11-28 11:11 local; CI run 46101489818 green) - SaMD: finding words checked against the table (denied, not shown)
- PR #122 rules not logged before: a finding word is not a claim when the same clause hedges it ("typically", "usually", "classically", "characterised/characterized by", "would be considered if ... were"), when it sits in a differential label (8 words or fewer before a spaced en dash, em dash or hyphen; a leading "- " list mark is ignored), or after "no symptoms/signs/mention of", "rule out", "screen for", "risk of", "unlikely", "if ... develops". "Not indicated/suggested/supported" counts as a denial. Known limit: a patient sentence such as "has anaemia, which typically ..." is skipped.
- This PR: the step-2 image prompt (IMAGE_PROMPT in SOURCE_CODE/pipelines/samd/cli.py) keeps "do not summarise, correct or add anything", with one exception: a test with more than one result gets one line per result starting with the test name, and "(absolute)" after the name on the absolute-count line. Cause: the 2024 CBC scan was copied with names on the first lines only, so names shifted onto the wrong numbers (PR #121 repairs this by position). Pages with a text layer do not use the prompt.
- Tests: 8 new in tests/test_s52_samd_prompt_lines.py (3 fail first; guards: old prompt rules kept, the new layout parses into 10 named rows with Lymphocytes (absolute) LOW and no differential warning). Saved runs unchanged: the prompt only affects new runs.
- Not proven by tests: whether the model follows the new sentence. Check on the next full run: the step2 file for the 2024 CBC shows one line per result, 10 white-cell rows named correctly, no differential warning. Re-pairing and the WBC x % check stay as backup.
- Lesson (look scripts): in Python 3.11 a global flag such as (?i) must start the pattern; inside joined patterns use (?i:...).
- Open: eGFR ">90" note (user decision); answers suggesting tests already done; "normal albumin" across dates; numberless claims ("if PSA remains elevated").

## Session 52 (cont. 5) - 2026-11-28
- Previous PR: PR #123 (55d1755, merge b88ad03, merged 2026-11-28 11:39 local; CI run 46103738672 green) - SaMD: step-2 prompt, one line per result
- Full run 20261128_114340 (after PR #123): the model ignored the new prompt sentence (no '(absolute)', names not repeated). All 10 differential values were copied in order, but from Eosinophils on each reference range slipped down one line (a % line without its range, a lone range line at the end), so re-pairing refused and 'may be mislabelled' appeared; the low absolute lymphocyte count was shown under the name Monocytes.
- This PR: (1) PR #123 prompt sentence reverted (IMAGE_PROMPT back to 'do not summarise, correct or add anything; write [illegible] ...'); the 3 prompt tests in tests/test_s52_samd_prompt_lines.py now check the old wording, layout guards kept. (2) Differential with slipped ranges: lone range line(s) at the end are dropped; if 10 values alternate % / absolute, names are in report order and every pair passes WBC x % (15%, at least 0.15), values are re-paired by position; rows from the first % line without a range on show 'no range' (a missing status is safer than one from the wrong range), with a warning to check them. (3) 'while' is a contrast word in _CONTRAST, so 'Elevated PSA (...): While within normal limits ...' is judged per clause and warns. (4) Wait messages in cli.py: 'Reading the chosen files ...' before read_sources; Ollama only: 'Checking the local AI models ...' before the model list and 'Loading the local AI model ...' after 'AI: Ollama ... (local).' (inside choose_call, so a cloud fallback does not show it).
- Tests: 13 new in tests/test_s52_samd_wait_slip_while.py (7 fail first), 3 prompt tests rewritten. The check-only pass ran every SaMD test file old vs new in isolation.
- Lessons: a Select-String filter on cell names hid the unnamed % lines and led to a wrong reading (numbers 'lost'); print the whole block. The HANDOFF Tests row is now written in full by each script (its note had been stale since PR #119).
- Open: eGFR '>90' note (user decision); answers suggesting tests already done; 'normal albumin' across dates; numberless claims; clinical errors no word check catches (eGFR called urine output, organ-specific suggestions that do not fit the patient).

## Session 52 (cont. 6) - 2026-11-28
- Previous PR: PR #124 (6a114f1, merge 43ab15b, merged 2026-11-28 13:30 local; CI run 46112250645 green) - SaMD: wait messages, slipped differential ranges, 'while' clauses, PR #123 prompt reverted
- Full run 20261128_133722 (after PR #124): the three wait messages appeared in order; the model copied the differential correctly (10 rows, Lymphocytes (absolute) LOW, no differential warning); all 8 warnings correct.
- This PR: (1) unmentioned_abnormal: 'urine/urinary protein' and 'protein in the urine' no longer name blood rows (Protein(Total) was missed); urine rows still read the sentence as written. (2) parse_line wrapper: 'Blood group  O Positive' gives test 'Blood group', value 'O POSITIVE' (status no range).
- Left as is: 'Mucus + +' (the model dropped 'Nil') gives status unclear - honest for a missing range.
- Tests: 6 new in tests/test_s52_samd_urine_protein.py (4 fail first).
- Lesson (look scripts): masking digits and Chinese is not enough - English signer names on 'Released By' / 'Approved by' / 'Report signed by' lines leaked into a look output. Print only the target block, or mask letters.
- Next: SaMD close-out docs PR (known limits; SaMD frozen), then the Data Analysis pipeline.

## Session 52 (cont. 7) - 2026-11-28

- Record of the previous PR: PR #125 (d459ae1, merge cc7bbf4, merged 2026-11-28 17:51 local; CI run 46132216908 green) - SaMD: urine protein wording, blood group value.
- This PR: readme_SaMD_pipeline.txt gets 'Known limits and freeze'. The SaMD pipeline is frozen: bug fixes only. No code change.
- Tests: 3 new in tests/test_s52_samd_known_limits.py (all fail first). Suite 2368 passed, 10 deselected; SaMD (-k samd) 448.
- Decision: the data_analysis pipeline reads CSV and Excel (.xlsx); openpyxl is added and pinned in B2.
- Data_analysis plan (one PR each; every number computed by Python, never by an AI model; local only; synthetic test data; pinned versions; must work on the venv and the CI pins):
  - B1: register the data_analysis mode in the menu; input/, reports/, output/ data_analysis folders (exist, git-ignored) with gitignore tests; update docs/project/architecture.md.
  - B2: load CSV/XLSX; detect each column as categorical or continuous; report missing values; create Readme/readme_data_analysis_pipeline.txt.
  - B3: Comparison submenu - continuous: Welch t test or Mann-Whitney U; 3+ groups: one-way ANOVA or Kruskal-Wallis; categorical: chi-square, or Fisher's exact when expected counts < 5; p values.
  - B4: Effect size submenu - Cohen's d / Hedges' g, rank-biserial r, eta squared; Cramer's V, odds ratio with 95% CI.
  - B5: Correlation submenu - Pearson or Spearman with p values; correlation matrix; optional Benjamini-Hochberg adjustment.
  - B6: Random forest submenu - scikit-learn (add and pin); classifier or regressor by outcome type; fixed seed, train/test split and cross-validation; permutation importance.
  - B7: report (html/md/docx), finish the readme, end-to-end test on synthetic data.
- Not in the first version: paired tests; models other than random forest.
- Lessons (two stops in cont. 6): a check on a row name must allow the Chinese label after the English name; a check built on re.match must end in 'is not None' before it is used as True/False.

## Session 53 - 2026-11-28

- Record of the previous PR: PR #126 (c94ea3b, merge 5b6a8d4, merged 2026-11-28 18:17 local; CI run 46133646253 green) - SaMD: known limits, pipeline frozen; data_analysis plan.
- This PR (data_analysis B1): --mode data_analysis registered. main.py: --mode choice, docstring, epilog example, dispatch to pipelines/data_analysis/cli.py. data_destinations('data_analysis', any provider) = [] and confirm_data_destinations returns True with no prompt (no AI call; nothing leaves the machine). Launcher menu 7 runs main.py --mode data_analysis with no provider, model or time-limit question (NO_AI_MODES); the coming_soon branch stays for future placeholders. The step lists .csv/.xlsx in input/data_analysis/ (Excel ~$ lock files ignored, other files named, .xls hint); loading comes in B2.
- Docs: architecture.md - SaMD built and frozen, new 'Data Analysis Mode' section, menu 7 no longer 'coming soon'. PRD.md: the ninth mode is no longer 'planned'. path_utils.py and test_path_utils_dirs.py: comments only.
- Tests: 16 new in tests/test_s53_data_analysis_mode.py (all fail first). tests/test_launcher_menu.py: the menu-7 placeholder test is replaced by test_data_analysis_runs_main_without_ai_questions and the table row updated (both fail first; count unchanged). tests/test_gitignore_input.py +4 paths (guards; the ignore rules already existed). Suite 2388 passed, 10 deselected.
- Decision: data_analysis asks no AI questions (every number from Python). AI wording in a later report would be a separate decision.
- Next: B2 - load CSV/XLSX, column types, missing values; openpyxl added and pinned (venv and CI pins); Readme/readme_data_analysis_pipeline.txt.

## Session 53 (cont. 1) - 2026-11-28

- Record of the previous PR: PR #127 (636c00a, merge abf92ba, merged 2026-11-28 18:47 local; CI run 46136652635 green) - Data analysis B1: --mode data_analysis registered (menu 7, no AI).
- This PR (data_analysis B2): new pipelines/data_analysis/table.py - read_table (CSV as UTF-8, BOM accepted, other encodings refused with a Save As CSV UTF-8 message; .xlsx via openpyxl), sheet_names, clean_blanks (whitespace-only text = missing), describe_column / describe_table (type + reason), rows_with_missing, report_lines. cli.py: one file used without a question, several -> number (Enter = 1, 0 = stop); several sheets -> number; everything shown is saved in reports/data_analysis/<run_id>/run.log. No cell value is printed or logged (names and counts only).
- Type rule (assistant default, user did not choose another): true/false -> categorical; whole numbers with at most CATEGORICAL_MAX_LEVELS = 10 distinct values -> categorical; other numbers -> continuous; text -> categorical; dates -> date (not analysed); no values -> empty. Notes: text column >= 80% numbers; text column with every value different (> 10). No manual override yet.
- Pins: requirements-local.txt openpyxl==3.1.5, et-xmlfile==2.0.0; requirements-base.txt openpyxl>=3.1.5 (pandas 3 needs >= 3.1.5). Installed in the venv by hand before the PR.
- Docs: new Readme/readme_data_analysis_pipeline.txt; architecture.md (B2 built, run.log, Readme files).
- Tests: 29 new in tests/test_s53_data_analysis_load.py (all fail first). tests/test_s53_data_analysis_mode.py: _run passes input_fn (run() now asks with several files); count unchanged. Suite 2417 passed, 10 deselected.
- Next: B3 Comparison submenu (Welch t / Mann-Whitney U; ANOVA / Kruskal-Wallis; chi-square / Fisher's exact).

## Session 53 (cont. 2) - 2026-11-28

- Record of the previous PR: PR #128 (0b4046e, merge 48b4e8e, merged 2026-11-28 19:22 local; CI run 46139355533 green) - Data analysis B2: load CSV/XLSX, column types, missing values.
- This PR (data_analysis B3): new pipelines/data_analysis/compare.py (compare, check_normal, format_p, label, ordered). cli.py: analysis menu after the column table (1 = Comparison, repeatable; Enter or 0 = stop); outcome and group picked by their # in the column table; results also in run.log.
- Rules: continuous outcome - Shapiro-Wilk per group (p < 0.05 = not normal; < 3 values or all equal = not normal, Shapiro not called); 2 groups Welch t / Mann-Whitney U (two-sided); 3+ groups one-way ANOVA / Kruskal-Wallis; every group >= 2 values. Categorical outcome (<= 10 values) - chi-square (Yates for 2 x 2), Fisher's exact for 2 x 2 with an expected count < 5; larger tables with small expected counts get a warning. Group column categorical with 2-10 groups. Rows with outcome or group missing left out and counted.
- Privacy (user agreed): group labels and per-group summaries (n, mean, SD, median, IQR; counts and %) are printed and logged; a single cell value never is.
- B1 bug fixed: main.run_cli checked the API key of the provider (.env DEFAULT_PROVIDER or --provider) for every mode, so --mode data_analysis refused to run with a cloud provider named and no key. data_analysis now skips the key check and the cloud gate (if not non_ai_flags and args.mode != 'data_analysis'). Found when the check-only pass ran the B1 test in a temp copy with no .env. Test: test_run_cli_needs_no_api_key (fails first).
- s53_look4 probe (venv scipy 1.17.1 vs CI pins scipy 1.13.1): all test statistics identical; 1.13.1 raises in shapiro below 3 values and in fisher_exact beyond 2 x 2; pandas 2.2.2 warns on groupby of category dtype (not used). Temp pinned venv in %TEMP%\s53_pins_venv (reusable).
- Script change: the check-only pass now also runs the new tests on the NEW code in a temp copy (section 4b), so a wrong pinned number stops before --apply. It also caught the B1 bug above.
- Docs: Readme/readme_data_analysis_pipeline.txt (3.7 Comparison, privacy principle, limits); architecture.md (B3 built).
- Tests: 31 new in tests/test_s53_data_analysis_compare.py (all fail first). tests/test_s53_data_analysis_load.py: _run answers 0 at the analysis menu; count unchanged. Suite 2448 passed, 10 deselected.
- Next: B4 Effect size submenu (Cohen's d / Hedges' g, rank-biserial r, eta squared; Cramer's V, odds ratio with 95% CI).

## Session 53 (cont. 3) - 2026-11-28

Recorded: PR #129 (31a07e6, merge 18d5c8c, merged 2026-11-28 20:19 local; CI run 46143911018 green) - Data analysis B3: Comparison submenu; data_analysis needs no API key

Data analysis B4: Effect size (menu 2). New SOURCE_CODE/pipelines/data_analysis/effect.py:
effect() runs compare() first, so the effect size belongs to the test picked: Welch t ->
Hedges' g (95% CI), Mann-Whitney U -> rank-biserial r, ANOVA -> eta-squared,
Kruskal-Wallis -> epsilon-squared, 2 x 2 -> odds ratio (Woolf CI; 0.5 added to every cell
when a cell is 0) and risk difference (Wald CI), larger tables -> Cramer's V. Formulas
written out (scipy odds_ratio gives 0 and no upper limit with a zero cell); identical on
scipy 1.17.1 and 1.13.1 (s53_look6, 22 same). Two groups: first group = reference.
Privacy: a continuous group with fewer than 3 values (compare.MIN_SUMMARY_N) shows only n.
Tests: +21 tests/test_s53_data_analysis_effect.py, all fail first on the old code.
Next: B5 Correlation.

## Session 53 (cont. 4) - 2026-11-29

Recorded: PR #130 (fbc9951, merge 631c9dd, merged 2026-11-29 05:21 local; CI run 46190994057 green) - Data analysis B4: Effect size; small groups show only n

Data analysis B5: Correlation (menu 3). New SOURCE_CODE/pipelines/data_analysis/correlate.py:
two numeric columns (continuous or whole-number codes; text, true/false, date and empty
refused); rows with both values, at least 5 pairs; constant column refused before scipy.
Pearson r if both continuous and both Shapiro-Wilk normal, else Spearman rho; reason printed.
95% CI by Fisher z (Spearman: SE sqrt(1.06 / (n - 3)), approximate); no CI at 1 or -1.
Identical on scipy 1.17.1 and 1.13.1 (s53_look7, 24 same). Only n, coefficient, CI and p
printed. Script fixes carried over from B4: temp copy includes root .txt files; step 5 writes
code and docs before the focused tests.
Tests: +20 tests/test_s53_data_analysis_correlate.py, all fail first on the old code.
Next: B6 Random forest (scikit-learn).

## Session 53 (cont. 5) - 2026-11-29

Recorded: PR #131 (6347851, merge ee7e030, merged 2026-11-29 05:45 local; CI run 46193068454 green) - Data analysis B5: Correlation (Pearson r / Spearman rho)

Data analysis B6: Random forest (menu 4). New SOURCE_CODE/pipelines/data_analysis/forest.py:
one outcome; every other usable column a predictor (continuous, codes, true/false, text with
<= 10 values as one 0/1 column per value; dates, empty, constant, text > 10 values and
all-different whole numbers left out with the reason). Categorical outcome -> classifier
(2-10 values, >= 5 rows each), continuous -> regressor; 500 trees, seed 0; >= 30 complete
rows. 5-fold CV (stratified): accuracy, balanced accuracy, ROC AUC (2 values) / R-squared,
RMSE; permutation importance on held-out rows, top 10 with SD. scikit-learn imported inside
forest() (menu works without it). Pins: scikit-learn==1.9.1, joblib==1.6.0,
threadpoolctl==3.8.0, cloudpickle==3.1.3, narwhals==2.29.0 (local); scikit-learn>=1.9.1
(base). Identical numbers on dev venv and CI pins (s53_look8, 21 same). Wheels (s53_look10):
Windows, macOS 11+ Intel, macOS 12+ Apple Silicon - no change, scipy 1.13.1 already needed
macOS 12 on Apple Silicon. Tests use 50 trees / 3 shuffles; rules and rankings, not exact
numbers. B5 end-message test renamed (end message now names the report files).
Tests: +20 tests/test_s53_data_analysis_forest.py, all fail first on the old code.
Next: B7 report files (.html / .md / .docx).

## Session 53 (cont. 6) - 2026-11-29

Record (previous PR): PR #132 (91da159, merge 6860754, merged 2026-11-29 06:43 local; CI run 46197901317 green) - Data analysis B6: Random forest; scikit-learn 1.9.1 pinned

Data analysis B7: report files - the last step of the B1-B7 plan.
- New SOURCE_CODE/pipelines/data_analysis/report.py: report.md, report.html
  (opened in the browser) and report.docx in output/data_analysis/<run_id>/,
  written when the menu closes and at least one analysis ran. Holds the run
  id and time, the file name (and sheet), the column table, every analysis
  of the run in order (the same lines as the screen and run.log; code block
  / <pre> / Consolas so the columns line up) and the limitations copied
  from readme section 4. No folder path (it shows the Windows user name);
  control characters left out (Word cannot hold them); a .docx error keeps
  the .md and .html. Own small writer: the frozen SaMD report code is not
  imported. python-docx was already pinned (1.1.2 local, >=1.1.0 base); no
  new library.
- cli.py: analysis_menu returns [(name, lines)] per analysis that ran; run()
  writes the report and prints "Report: output/data_analysis/<run_id>/
  report.html (also .md, .docx)"; with no analysis: "No analysis was run, so
  no report was written."
- tests/conftest.py (fixture added): autouse fixture browser_opened - webbrowser.open records the
  address in every test, so no test opens a real browser window (the B3-B6
  tests now write reports too).
- B5 end-message test renamed to test_end_message_without_an_analysis.
- Readme: section 3.11 Report files, status built, a limitation on the
  report; architecture.md: B7 built, output folder row.
- +22 tests in tests/test_s53_data_analysis_report.py, failing first
  on the old code; 2531 passed, 10 deselected.
Next: the B1-B7 plan is done; the next step is to be agreed.

## Session 53 (cont. 7) - 2026-11-29

Record (previous PR): PR #133 (ea65c2c, merge c3dbff8, merged 2026-11-29 07:25 local; CI run 46201276409 green) - Data analysis B7: report files (.md / .html / .docx)

One requirements file (user decision: one file, the others removed for clarity).
- requirements.txt is the only requirements file: exact pins, all with prebuilt
  wheels for Windows, macOS 11+ Intel, macOS 12+ Apple Silicon and Linux
  (pip --dry-run per platform, s53_look13). Kept from the old local pins:
  everything except docx2txt, pypdf, pywin32 (no code imports them; docx2txt
  0.8 had no wheel; the pywin32 306/312 conflict is gone). Added:
  pytesseract 0.3.13 (SR scanned pages; the Tesseract program stays a
  separate install), pytest 9.1.0, pytest-cov 7.1.0. Not added: pdf2image,
  biopython, tqdm (not imported); pdfplumber and weasyprint stay optional SR
  extras, named in a comment (weasyprint needs GTK/Pango on Windows).
- Removed: requirements-base.txt, requirements-ci.txt, requirements-local.txt,
  requirements-ocr.txt, SOURCE_CODE/pipelines/sr/requirements.txt.
- CI: one job (test) installs requirements.txt like the launchers, runs pip
  check, the suite and the coverage report. main has no branch protection.
  CI no longer tests the newest versions; the development venv still does.
- Updated: both launchers, README.md, readme_data_analysis_pipeline.txt,
  architecture.md, forest.py INSTALL_HINT, ocr/reader.py docstring, 9 tests.
- +7 tests in tests/test_s53_one_requirements_file.py (fail first on the old code);
  test_s48_no_chromadb runs once per requirements file, so -4 cases.
  2534 passed, 10 deselected.
Next: real data_analysis run by the user (launcher 7).

## Session 53 (cont. 8) - 2026-11-29

Record (previous PR): PR #134 (2d2d191, merge 6a82339, merged 2026-11-29 08:07 local; CI run 46204679065 green) - One requirements file: requirements.txt (exact pins); CI one job

reference/ is git-ignored (user decision, option A).
- reference/ holds local test data kept as a reference (SaMD lab reports, the
  OCR Finance rates file, SR PDFs and runs). reference/SaMD/ had been kept out
  of git only by one PC's .git/info/exclude; git log --all showed it was never
  committed.
- .gitignore: one block, reference/* ignored; only the SR worked-example files
  (reference/sr_cbt_fibromyalgia/prisma_criteria.yaml, pico_sample.json,
  study_overrides.yaml) stay tracked, as tests and docs read them. Nothing was
  untracked, so a pull deletes no file on any machine. The OCR Finance rates
  file was never tracked; reference/* still covers it.
- Checked before the change: every file then in reference/ is ignored by
  .gitignore alone (fresh repo, no global config) except the 3 SR files.
- tests/test_s50_ocr_finance2.py: the rates-folder test checks reference/*.
  architecture.md: reference/ line says git-ignored.
- +5 tests in tests/test_s53_reference_ignored.py (fresh git repo; fail first on the old
  .gitignore). 2539 passed, 10 deselected.
Next: real data_analysis run by the user (launcher 7); later the user moves
the rates file to setup.

## Session 53 (cont. 9) - 2026-11-29

Record: PR #135 (f7e4eb3, merge 357b589, merged 2026-11-29 20:31 local; CI run 46262578656 green) - reference/ git-ignored (local test data); SR example files stay tracked

HANDOFF.md moved from Readme/ to the repo root (git mv, so
`git log --follow HANDOFF.md` keeps the history). Readme/ now holds only
material for users: the pipeline readmes, Setup_Instructions_for_Users.txt
and flashcard-help.html. Changed with it: the docs/project/architecture.md
tree (HANDOFF.md as a root entry) and a comment in
tests/test_s53_one_requirements_file.py. .dockerignore line 42
('HANDOFF.md') only matches the root, so it now really keeps the log out of
Docker images. From this PR on, PR scripts update HANDOFF.md at the root.
+3 tests tests/test_s53_handoff_at_root.py (at the root, no file names
Readme/HANDOFF, architecture tree), failing first on the old layout.

Next: Setup 'Set default exchange rate' (launcher Setup menu). Local
currency plus rates of major currencies, saved to a git-ignored file;
OCR Finance uses them as defaults, a rate typed at the Finance prompt is
for that run only and is not saved. readme_ocr_pipeline.txt and
flashcard-help.html updated in the same PR.

## Session 53 (cont. 10) - 2026-11-29

Record: PR #136 (5e4fe3c, merge 51b03ef, merged 2026-11-29 21:32 local; CI run 46267154139 green) - HANDOFF.md moved to the repo root; Readme/ holds user material only

Setup 5 Set default exchange rate. New SOURCE_CODE/exchange_rates.py
(stdlib only) reads/saves docs/OCR/default_exchange_rates.txt (git-ignored,
.dockerignore'd, skipped by check_no_bom/strip_bom). The launcher screen
shows the local currency and the rates (local for 1 unit, with dates):
1 = major currencies one by one (USD EUR GBP JPY CNY HKD AUD CAD CHF SGD
minus the local one; Enter keeps, '-' removes), 2 = any other code,
3 = local currency (clears the rates after y). A missing file is copied
once from reference/ocr_finance/Reference_exchange_rates.txt (or
input/ocr/finance_rates.csv), else a template.
OCR Finance: the rates listed are the defaults; CODE RATE at the prompt is
for this run only - never saved (save_rates removed), shown as
'<date> (this run only)' in 'Exchange rates used'; RUN_ONLY_NOTE points to
Setup 5. readme_ocr_pipeline.txt step 4 and 'Exchange rates' rewritten;
README.md, Setup_Instructions_for_Users.txt, architecture.md updated.
Old tests changed: test_rates_file_lives_in_reference ->
test_rates_file_lives_in_docs_ocr; test_changed_rate_used_and_saved ->
test_changed_rate_used_for_this_run_only; two readme phrase lists.
+20 tests tests/test_s53_default_exchange_rates.py, failing first on the old code.
PR script: CI watch now waits through GitHub 504s.

Next: full refresh of Readme/flashcard-help.html (one card per mode, 1-10,
Setup, providers; v3.0.0 facts from the code), README Modes table (9
modes) and the stale '..._UI.bat' web-launcher line.

## Session 53 (cont. 11) - 2026-11-29

Record: PR #137 (0be742b, merge fa7cf6a, merged 2026-11-29 22:04 local; CI run 46270612483 green) - Setup 5 Set default exchange rate; OCR Finance prompt rate one run only

Help page refresh: Readme/flashcard-help.html rewritten from scratch. One card
per launcher menu item (1 Coding ... 9 SaMD, 10 Setup) plus Start here (Windows
and Mac), Providers and Command-line flags. The version comes from
SOURCE_CODE/main.py; the page no longer shows a test count or a coverage
figure (the old page said v2.4.6, 401 tests, ~53% coverage, 6 modes,
qwen-vl-max). Setup lists item 5 Set default exchange rate
(docs/OCR/default_exchange_rates.txt); the OCR card says a rate typed at the
Finance prompt is for this run only. Self-contained ASCII page, dark mode.

Tests: +13 tests/test_s53_help_page.py, all failing first on the old page: version,
stale claims, one card per --mode choice, card menu numbers = launcher MODES,
Setup labels exist in launcher.py, provider default models = providers.py,
every main.py flag listed, Windows and Mac start lines, links resolve.
2575 passed, 10 deselected.

Open: README.md still has the "..._UI.bat / Mac_..._UI.sh" line and a Modes
table with 6 of 9 modes - to check in a later PR.

## Session 53 (cont. 12) - 2026-11-29

Record: PR #138 (73fe2c1, merge d40f12b, merged 2026-11-29 22:44 local; CI run 46274325948 green) - Help page refresh: Readme/flashcard-help.html rewritten, facts read from the code

BOM scripts skip git-ignored files: PR #138 first stopped at check_no_bom on a
BOM in reference/data_analysis/RandomForest/...txt, a git-ignored test-data
file that can never be committed (the user stripped it by hand). Cause:
check_no_bom.py and strip_bom.py walked every file on disk and skipped only
IGNORE_DIRS names; reference/ was not one of them. Now both list files with
git ls-files -z --cached --others --exclude-standard (tracked plus new files
that are not ignored) and fall back to every file only without git (no .git
folder or git missing - the existing tmp_path tests run that way).
IGNORE_DIRS still applies. Shared functions git_files / files_to_check /
scan_mode are identical in both scripts (test checks the same list).
The OK line says which files were checked. README lines 206-207 updated.

Tests: +7 tests/test_s53_bom_skips_ignored.py, all failing first on the old code
(git repo in tmp_path: ignored reference/ BOM file skipped, tracked and new
files still caught, fallback without git, main() OK line, strip never changes
ignored files, same list in both scripts, README).
2582 passed, 10 deselected.

Open: README.md "..._UI.bat / Mac_..._UI.sh" line and Modes table (6 of 9).

## Session 53 (cont. 13) - 2026-11-29

Record: PR #139 (c9f7b01, merge 86c34d9, merged 2026-11-29 23:07 local; CI run 46276351524 green) - check_no_bom / strip_bom skip git-ignored files

README cleanup: the Modes table now has a Menu column (launcher 1-9) and all
nine modes (added Data Analysis - no AI, OCR, SaMD - decision support, not a
certified medical device), plus a line on menu 10 Setup. Removed line 60
"Use the UI launchers (..._UI.bat / Mac_..._UI.sh) for the web interface" -
those files went with the Streamlit UI (Session 33). Intro line names all
modes. Typo "((default `qwen3-vl-plus`)" fixed. The note on rotating keys
after the old Streamlit interface stays.

Tests: +5 tests/test_s53_readme_modes.py, all failing first on the old README (every
main.py --mode in the table, menu numbers = launcher MODES, no _UI launcher
line, Data Analysis row says No AI, intro names the newer modes).
2587 passed, 10 deselected.

Open: README still ends with the "Session 29 - 2026-10-22" developer notes
(lines ~364-406); they could move to HANDOFF.md.

## Session 53 (cont. 14) - 2026-11-30

Record: PR #140 (18f55bf, merge f8367f2, merged 2026-11-30 06:46 local; CI run 46319477957 green) - README: all 9 modes with menu numbers; UI launcher line removed

User download: .gitattributes marks developer files export-ignore, so GitHub
"Download ZIP" (and git archive) gives users only the app: /tests, /reference,
/HANDOFF.md, /docs/project, /.github, scripts/check_no_bom.py, strip_bom.py,
sr_score_run.py (needs tests/fixtures/sr_truth.yaml), pytest.ini, .dockerignore
are left out (393 -> about 140 files). git clone, CI and tests get everything.
Runtime grep (look 21): nothing the app runs refers to them (tests/ only in
comments; path_utils.tests_dir is a path only). Checked before the PR by
building the zip with git archive in a temp repo and running main.py
--version, loading launcher.py, compileall and the help-page links there.

Setup guide (Readme/Setup_Instructions_for_Users.txt) rewritten: Step 4 makes
.env from .env.example (Mac hides it: Cmd+Shift+.), Step 5 Choice A pulls
gemma4:e4b (was qwen2.5:14b-instruct and an old llama3.2 OLLAMA_MODEL line)
via 10 Setup -> 2 Local AI or ollama pull, plus qwen3-vl:30b-a3b-instruct for
SR, OCR and SaMD; Choice B uses 10 Setup -> 1 API keys. Exchange rates got
their own section (were inside the HTTP error section). New: Updating the
app (copy .env, docs/OCR, input/output/reports to the new folder).

README: the Session 29 developer notes at its end are removed. They were
already here (Session 29 section, about line 573); look 20 found 27 of 35
lines. The lines only the README copy had:
- under "Verified by reading the code": (call_ai_with_fallback chain = [ollama]). The 2026-09-02 macOS note ...
- FIXED (Session 40, v2.11): rob2_tool.py reads `OLLAMA_HOST` too; SR screening and RoB2 on Ollama go through call_ollama_provider (num_ctx set).
- FIXED (Session 40, v2.11): SR extraction runs on Ollama; a model without 'vision' stops the run before any AI call. Since commit 3b the launcher then offers qwen or openai (API key set, [CLOUD] banner + typed y); a direct run of pipelines/sr/main.py stops.
- the README copy said model="claude-opus-5-5" where the Session 29 section says claude-opus-4-7.
README also says the Download ZIP leaves out tests/ (use git clone);
readme_sr_pipeline.txt says the scorer comes with the full copy only.

Tests: +9 tests/test_s53_user_download.py, all failing first on the old code (git archive
leaves out developer files; archive = tracked minus developer files; rules
anchored and never on the app; Setup guide model, Setup menu, vision model;
README without Session 29; HANDOFF keeps the README-only lines; SR readme).
2596 passed, 10 deselected.

## Session 53 (cont. 15) - 2026-11-30

Record: PR #141 (5b20c7c, merge 5645030, merged 2026-11-30 07:21 local; CI run 46322625681 green) - user download without developer files; Setup guide rewrite; README notes to HANDOFF

Role prompts moved: prompts/ -> SOURCE_CODE/prompts/ (git mv, history
kept, text unchanged). Look 22: all 14 *-prompt.md files are read by the
app (menus 1-5: Coding builder/reviewer/tester; Writing writer/editor/qa
and writing-report; Appraisal appraisal/methodologist/summariser; Search
researcher; RCT Search formulator/searcher/validator), so they are not
obsolete (4487f13 once moved them out by mistake). At the top level they
looked like a settings folder users might edit; now they sit with the code.
Paths changed: main.py AI_DIR, rct_search.py AI_DIR, path_utils
prompts_dir. PathManager no longer creates a prompts folder at start: the
files ship with the app, and an empty folder would only hide a missing
file (rct_search skips a role whose prompt is missing). The RCT tests
patch AI_DIR to a temp folder, so they did not change.
The PR script now commits on the branch before the repo
tests: test_s53_user_download compares git archive HEAD with
git ls-files, so an uncommitted git mv failed it (first apply).
docs/project/architecture.md: the tree shows prompts/ under SOURCE_CODE/;
the "(prompts/samd/ planned)" note is gone (SaMD frozen since PR #126).
tests/test_s53_user_download.py: NEEDED includes
SOURCE_CODE/prompts/builder-prompt.md (the download must carry them).
Look 23: the coding roles get docs/coding/ files (DOCS_CODING in main.py),
not docs/project/; builder- and reviewer-prompt.md name
docs/project/PRD.md in their text only.

Next (not in this PR): a fingerprint check that warns when a shipped
prompt was edited; clean the damaged prompt text (\# headings and a blank
line after every line in appraisal/methodologist/summariser, lost dashes
such as "23 sentences"), with a real run before and after; PathManager
still creates an empty tests/ folder at start (seen in the download check).

Tests: +7 tests/test_s53_prompts_in_source.py, all failing first on the old code
(files in SOURCE_CODE/prompts; no top-level prompts/; main.AI_DIR; every
ROLE_FILES prompt and writing-report there; rct_search.AI_DIR; PathManager
path and no mkdir; architecture tree).
2603 passed, 10 deselected.

## Session 53 (cont. 16) - 2026-11-30

Record: PR #142 (4bdca3c, merge 491344b, merged 2026-11-30 08:17 local; CI run 46327725799 green) - prompts/ moved into SOURCE_CODE/prompts/; architecture tree updated

README.md is for developers: .gitattributes adds /README.md export-ignore,
so the user download (GitHub Download ZIP) leaves it out like HANDOFF.md.
GitHub still shows README.md on the repo page, so it now says near the
top (line 5, after the intro; line 3 unchanged): "This README.md is for
developers. For users, please follow the instructions at
Readme/Setup_Instructions_for_Users.txt" (the user's wording; README.MD
and ,txt typos fixed; the path is a link).
Files that ship to users pointed at README (look 26): both launchers
("see README Step 2" -> Setup guide Step 5, where Ollama is set up),
requirements.txt (Anaconda note -> Setup guide Step 1) and
readme_appraisal_pipeline.txt (how to run -> Setup guide). Comments in
SOURCE_CODE that name README stay (developers read them).
Setup guide kept (an earlier idea to delete it was dropped). Step 2 says
README.md and HANDOFF.md are left out and the README on GitHub is for
developers. New sections: WHAT IS IN THE APP FOLDER, and DO NOT CHANGE
THE APP'S FILES (SOURCE_CODE/prompts are the AI instructions for menus
1-5; download again to restore; edit docs/ guidelines only when that
menu's readme says so).
tests/test_s53_user_download.py: DEV_FILES includes README.md.
architecture.md "(count: README line 7)" is now line 9: fix in the
developer-docs PR (architecture.md, PRD.md, decision-log.md; look 24).

Tests: +7 tests/test_s53_readme_for_developers.py, all failing first on the old code
(download without README.md; README top pointer; no README pointers in
files users get; launchers name Setup guide Step 5; Setup guide: README
for developers, app folder, do not change the app).
2610 passed, 10 deselected.

## Session 53 (cont. 17) - 2026-11-30

Record: PR #143 (62bd492, merge f7aef4b, merged 2026-11-30 09:32 local; CI run 46335351401 green) - README.md for developers only (left out of the download); Setup guide explains the app folder

docs/project/ is developer documentation (user's decision; it stays out
of the user download). architecture.md and PRD.md rewritten from the
current code and this session's PRs; decision-log.md gets ten entries
(old entries kept as history). Each file says "Developer document".
architecture.md: tree adds scripts/check_no_bom.py, strip_bom.py,
sr_score_run.py, docs/OCR/ (git-ignored rates), .github/, .gitattributes,
pytest.ini; the tests/ count pointer names no README line number (line 7
became line 9 in PR #143); Readme/ line names the Setup guide; README.md
line says developer readme. New sections: Role prompts and guideline
files, OCR Finance exchange rates, User download (every export-ignore
rule; the new test checks the list against .gitattributes), Developer
tooling. SaMD and Data Analysis sections kept word for word.
Known gap recorded, not fixed: DOC_FILES_BY_ROLE in main.py lists
docs/coding/PRD.md, architecture.md and decision-log.md for the Coding
roles; they moved to docs/project/ on 2026-08-11, so only
coding-standards.md and test-strategy.md exist of the listed files.
PRD.md: modes numbered as the launcher menu (7 Data Analysis new, 8 OCR
with Finance, 9 SaMD frozen), 10 Setup with its five items, Distribution
(Download ZIP vs git clone); Data Analysis no longer "being built".
decision-log.md: SaMD frozen; Data Analysis without AI; one requirements
file and one CI job; reference/ git-ignored; HANDOFF.md at the root;
default exchange rates kept locally; check_no_bom skips git-ignored
files; user download without developer files and README for
developers; prompts kept in SOURCE_CODE/prompts/; docs/project/ for
developers. All existing doc checks kept (look 27: 9 test files).

Next: PathManager stops creating an empty tests/ folder; remove the
DOC_FILES_BY_ROLE dead entries; prompt fingerprint warning; prompt text
clean-up.

Tests: +9 tests/test_s53_developer_docs.py, all failing first on the old docs
(developer note; tests/ pointer; tree; export-ignore list; tooling; dead
coding entries; PRD mode numbers; PRD distribution; decision-log).
2619 passed, 10 deselected.

## Session 53 (cont. 18) - 2026-11-30

Record: PR #144 (76a1896, merge 7b4215f, merged 2026-11-30 09:55 local; CI run 46337472018 green) - docs/project for developers: architecture.md, PRD.md and decision-log.md brought up to date

Launcher 10 Setup -> 6 Create desktop shortcuts. New
SOURCE_CODE/desktop_shortcuts.py (stdlib only, like exchange_rates.py) makes
five shortcuts pointing at this copy of the app: AI_kcMedicalResearch (the
launcher: scripts/windows/AI_kcMedicalResearch_CLI.bat, or a .command file
running scripts/macos/Mac_kcMedicalResearch_CLI.sh with bash),
AI_kcMedicalResearch Help (Readme/flashcard-help.html) and
AI_kcMedicalResearch input / reports / output (folders made first if
missing). Windows: .lnk files by PowerShell WScript.Shell, paths passed in
environment variables (no quoting); Desktop from
[Environment]::GetFolderPath('Desktop'), so a Desktop moved by OneDrive works.
macOS: .command file plus symbolic links; icons from assets/*.png via
osascript, best effort (not tried on a Mac). Other systems: nothing made,
paths shown. Only the five names are replaced; the maintainer's own
AI_kcMedicalResearch_CLI.lnk (icon C:\icon_AI_kcMedicalResearch.ico) is left
alone. Run again after moving the app folder.
assets/icon_readme.ico and .png committed (the user's new Help icon). The
.ico was 3,596,138 bytes (one uncompressed 864x1009 image); remade before
this PR as 7 square PNG sizes 16-256 (37,845 bytes) like the other icons;
icon_readme.png squared to 1024x1024. Originals in D:\s53_icon_backup.
Docs: Setup guide tip after Step 3; help page Setup card item 6;
architecture.md (tree, launcher, assets line, Desktop shortcuts section);
PRD.md Setup item 6; decision-log entry (the PR #144 entry now names #144).
Noted, not changed: the maintainer's venv differs from requirements.txt in
16 of 25 pins (for example numpy 2.4.6 vs 1.26.4, pandas 3.0.3 vs 2.2.2,
httpx 0.28.1 vs 0.27.2, groq not installed); CI and users install the pins.

Next: rebuild the venv from requirements.txt; PathManager stops creating an
empty tests/ folder; remove the DOC_FILES_BY_ROLE dead entries; prompt
fingerprint warning; prompt text clean-up.

Tests: +12 tests/test_s53_desktop_shortcuts.py, all failing first on
the old code (temporary app folder and Desktop; PowerShell and osascript
replaced by fakes). tests/test_s53_default_exchange_rates.py now expects the
Setup prompt [0-6].
2631 passed, 10 deselected.

## Session 53 (cont. 19) - 2026-11-30

Record: PR #145 (52f4786, merge 2fdd902, merged 2026-11-30 14:07 local; CI run 46363914262 green) - Setup -> 6 Create desktop shortcuts (app, Help, input, reports, output); Help icon

Icons for the desktop shortcuts (Setup -> 6), user's choices after trying
them. Windows shows every desktop icon at the same size, so "double the size"
means the picture fills more of its square: icon_input, icon_reports and
icon_output filled 73%; doubling would cut the edges, so they were enlarged
1.35x to 98% (D:\s53_icon_2x.py; originals in D:\s53_icon_backup\before_2x).
Then icon_readme, icon_input, icon_reports and icon_output got a solid white
square background (square corners like the app icon; rounded was offered and
declined) so they show on any Desktop (D:\s53_icon_white.py; previous files
in D:\s53_icon_backup\before_white). Each .ico keeps 7 square 32-bit PNG
sizes 16-256; each .png 1024x1024. icon_AI_kcMedicalResearch unchanged.
Windows keeps its own copies of icons: after the files changed, the Desktop
showed the old pictures until Windows was restarted (ie4uinit was not
enough). New users are not affected (no old copies).

Next: rebuild the venv from requirements.txt; PathManager stops creating an
empty tests/ folder; remove the DOC_FILES_BY_ROLE dead entries; prompt
fingerprint warning; prompt text clean-up.

Tests: +14 tests/test_s53_folder_icons.py (solid white background in
the .png and the 256-pixel .ico image of the four icons; input, reports and
output pictures fill at least 90% on white), all failing first on the old icons.
2645 passed, 10 deselected.

## Session 53 (cont. 20) - 2026-11-30

Record: PR #146 (cb3da5b, merge 4f57df7, merged 2026-11-30 14:57 local; CI run 46369973679 green) - white background for the Help, input, reports and output icons; larger folder pictures

Setup guide: the 4-line tip after Step 3 (PR #145) became a section "Make
icons on your Desktop (recommended)": start the app once from the scripts
folder, then 10 -> 6 -> Enter; the five icon names and what each opens;
choose it again after moving or renaming the folder or a new download; only
these five icons are replaced; deleting them is safe; Windows may need a
restart to show changed icon pictures (seen in Session 53 cont. 19); on a Mac
the app icon opens Terminal. Step numbers unchanged (launchers name Step 5).
The maintainer's venv was rebuilt from requirements.txt by the launcher (old
one kept as .venv.old); the full suite gave 2645 passed, 10 deselected in it,
as in CI (14 warnings: matplotlib 3.9.2 uses old pyparsing names; pyparsing
is not pinned). User zip for colleagues: git archive of main to
D:\AI_kcMedicalResearch_share (D:\s53_make_zip.py), the same files as GitHub
Download ZIP.

Next: PathManager stops creating an empty tests/ folder; remove the
DOC_FILES_BY_ROLE dead entries; prompt fingerprint warning; prompt text
clean-up.

Tests: +3 tests/test_s53_setup_guide_icons.py, all failing first on
the old guide.
2648 passed, 10 deselected.

## Session 53 (cont. 21) - 2026-11-30

Record: PR #147 (dcc362d, merge 9a6d1d6, merged 2026-11-30 15:42 local; CI run 46375491189 green) - Setup guide: Desktop icons section (10 Setup -> 6)

What users see first: START_HERE.txt at the top of the folder (Python, how to
start on Windows and Mac with the "Windows protected your PC" note, .env and
the AI choice in short, 10 Setup -> 6, and that input, reports and output
appear on first start; points to Readme/Setup_Instructions_for_Users.txt).
The user download also leaves out /.gitignore and /.gitattributes
(export-ignore; clone, CI and git archive still read the attributes).
Setup guide: Step 3 explains the Windows warning (More info -> Run anyway);
the icons section quotes the real prompt "Create them? [Y/n]"; WHAT IS IN THE
APP FOLDER says input, reports and output are not in the download. Checked in
a temp unzip of the PR #147 zip (D:\s53_look30.py): main.py --version already
makes input/, output/ and reports/ with a folder per menu (PathManager at
import), so no empty folders are shipped. It also makes an empty tests/
folder - still open. The archive test in tests/test_s53_user_download.py
now also leaves .gitignore and .gitattributes out of the app files.

Next: rebuild the colleague zip (D:\s53_make_zip.py); PathManager stops
creating tests/; DOC_FILES_BY_ROLE dead entries; prompt fingerprint warning;
prompt text clean-up.

Tests: +5 tests/test_s53_start_here.py, all failing first on the
old code.
2653 passed, 10 deselected.

## Session 53 (cont. 22) - 2026-11-30

Record: PR #148 (106e559, merge 18fecad, merged 2026-11-30 16:54 local; CI run 46385332177 green) - START_HERE.txt; user zip without .gitignore/.gitattributes; Setup guide Step 3 fixes

Tidy-up before the colleague zip. PathManager no longer has tests_dir, so a
user's copy no longer gets an empty tests/ folder at first start (only a git
clone has tests/; nothing in the app used tests_dir). DOC_FILES_BY_ROLE: the
dead docs/coding/PRD.md, architecture.md and decision-log.md entries removed
(those files live in docs/project/, developer-only); Builder keeps
coding-standards.md, Tester keeps test-strategy.md, Reviewer lists none. It is
read only by list_roles (prints prompt and guideline files), so what the AI is
sent is unchanged. architecture.md: the known gap is now marked fixed.
Checked in a user download built from the new code: main.py --version makes
input/, output/ and reports/ and no tests/.

Correction to the Session 53 (cont. 15) note: the prompts did not lose their
dashes. "2-3 sentences" etc. hold U+2013 en dashes and U+2014 em dashes; the
cp950 console could not show them (D:\s53_look32.py, UTF-8 output). The real
damage is in appraisal-, methodologist- and summariser-prompt.md only: \#,
\-, \*\*, 1\. escapes, &#x20; for a space, and a blank line after every line.

Next: clean those three prompts (show every line before and after; real
appraisal run before and after); prompt fingerprint warning; rebuild the
colleague zip.

Tests: +3 tests/test_s53_tidy_paths.py, all failing first on the old code.
2656 passed, 10 deselected.

## Session 53 (cont. 23) - 2026-11-30

Record: PR #149 (b2ca6c3, merge 097463b, merged 2026-11-30 17:21 local; CI run 46389485652 green) - PathManager no longer creates tests/; DOC_FILES_BY_ROLE lists only existing files

Appraisal (menu 3) checked end to end (D:\s53_look33.py, D:\s53_look34.py,
D:\s53_look35.py). It makes one AI call per article: the system prompt in
pipelines/appraisal/appraisal.py plus every .md in docs/appraisal/
(appraisal-guide.md, scoring-criteria.md). It never read appraisal-,
methodologist- or summariser-prompt.md; the Methodologist and Summariser
roles existed only in ROLE_FILES_APPRAISAL (printed by list_roles and
show_stats, never run). Those three prompt files, ROLE_FILES_APPRAISAL, its
ALL_MODES entry and the three DOC_FILES_BY_ROLE entries are removed (run_cli
sends appraisal straight to handle_appraisal_mode). SOURCE_CODE/prompts/ now
holds 11 files. README (menu table), docs/project/PRD.md and the
architecture.md tree line (prompts read by menus 1, 2, 4, 5) now match.

Fixes, judged against a real run (Ollama gemma4:e4b, Ang 2010 PDF,
20261130_173133):
- Disclosure: the AI was told to "append the disclosure statement" without
  being given it, and wrote its own. The code now ends the .md with
  DISCLOSURE (the .docx already had it); the AI is told not to add one.
- Bias scale: appraisal-guide.md asked for Low / Moderate / High / Critical,
  which clashed with RoB 2 and AMSTAR 2 in scoring-criteria.md. It now asks
  for the applied tool's own scale, each domain rated from the table, and
  Some concerns for an RoB 2 domain whose method is not reported.
- Format: the system prompt asks for headings, bullets and bold only (no
  tables, no LaTeX, no HTML); _write_docx shows tables and $...$ as raw text.
- Evidence Quality Statement (one paragraph, 100 words, GRADE in plain
  English) added to the guide and asked for in both prompts (wording from
  the removed summariser prompt).
- The guide no longer names roles that never run; "an medical" fixed; the
  module docstring names the real path.

Correction to the cont. 22 note: in the three appraisal prompts "2-3
sentences" used a plain hyphen and the dashes were U+2014 em dashes, not
en dashes. Nothing was lost either way.

Not changed (separate PR after the clinician checks the sources): CASP
cohort 9 items vs 12 questions; AMSTAR 2 "key items" vs the 7 critical
domains; the < 10% / 10-20% / > 20% missing-data cut-offs; no case-control
or cross-sectional checklist. Also open: _project_root() goes up five
folders (value unused); role_color still lists Appraiser/Methodologist/
Summariser colours (harmless); which other prompts are really read
(writer, editor, qa, researcher, coding outside --revise) before any
prompt fingerprint warning. Two tests in tests/test_main.py
(test_call_ai_fallback_to_ollama, test_validate_api_keys_qwen_with_key)
fail in a temp copy without .env: they depend on the developer's .env.

Next: after run (same provider, model and PDF) compared with
20261130_173133; clinical content PR; prompt audit; rebuild the colleague
zip.

Tests: +10 tests/test_s53_appraisal_prompt.py, all failing first on the old code;
tests/test_s53_prompts_in_source.py now lists 11 prompts.
2666 passed, 10 deselected.

## Session 53 (cont. 24) - 2026-11-30

Record: PR #150 (dc73b5c, merge 472e422, merged 2026-11-30 22:27 local; CI run 46438718774 green) - Appraisal: app adds the disclosure; each tool's own bias scale; plain-text output; Evidence Quality Statement; unused appraisal prompts removed

After run for PR #150 (Ollama gemma4:e4b, no time limit, Ang 2010 PDF,
20261130_223307) compared with the before run 20261130_173133:
- Disclosure: the app's DISCLOSURE once at the end, no AI-written one.
- No LaTeX ($\text{...}$ 15 -> 0), no \$, no tables; risk of bias one
  bullet per domain.
- RoB 2 levels only (no "Moderate"); missing data (12.5%) now Some concerns.
- Evidence Quality Statement present after the plain-language summary.
- Not fixed by wording: randomisation still "Low risk" although the model
  writes that concealment is not specified (guide and scoring table both
  say Some concerns) - likely a small-model limit; a larger-model run would
  tell. GRADE went Low -> Moderate with reasoning that downgrades twice
  from High (clinical content PR).
- Checked by the clinician against the PDF: FIQ PI week 6 -0.3 +/- 2.2 vs
  0.2 +/- 1.7, adjusted P = 0.5 (matches). The new "P = 0.005" for the NFR
  change at week 6 is not yet checked.

The .docx of that run showed raw **...** in every bullet: _write_docx sent
bullet and numbered lines straight into a List paragraph, never through
_add_inline_runs (plain paragraphs were fine). PR #150 asked for bullets,
which exposed it. Now bullet and numbered lines get bold/italic runs,
'*   ' bullets lose the extra spaces, and ***, * * *, ___ and --- lines are
all separators (by the code, *** used to become a lone italic "*"). The
.md output is unchanged.

Next: clinical content PR (CASP, AMSTAR 2, missing-data cut-offs,
case-control checklist, GRADE steps); prompt audit; rebuild the colleague
zip.

Tests: +5 tests/test_s53_appraisal_docx.py (lines from the real after run), all failing first
on the old code.
2671 passed, 10 deselected.

## Session 53 (cont. 25) - 2026-11-30

Record: PR #151 (c5c2d90, merge bdf24c9, merged 2026-11-30 22:56 local; CI run 46444278875 green) - Appraisal .docx: bold inside bullets; ***, ___ and --- are separators

Run after PR #151 (Ollama gemma4:e4b, no time limit, Ang 2010 PDF,
20261130_225914): .docx bullets show real bold, no ** and no stray *.
Three ratings still wrong, the reason for this PR:
- Missing data "Low risk (< 10% missing ... 12.5%)": quoted the old cut-off
  and contradicted it (the run before rated the same 12.5% Some concerns).
- Randomisation "Low risk" with concealment not reported (third run).
- GRADE Moderate after "start at High, downgrade for risk of bias and
  imprecision" (two downgrades from High = Low).

Checked by the clinician against the PDF (run 225914):
- NFR week 6: 4.4 +/- 13.7 vs -10.2 +/- 9.9 mA, P = 0.005 - matches.
- FIQ PI week 6 and 12 (adjusted P = 0.5 / 0.13), "marginal" - matches
  (the authors' own word).
- FIQ total clinically meaningful improvement 33% vs 15%, P = 0.3 - matches.
- "FIQ total ES = 0.2" - wrong outcome: 0.2 is the paper's ES for FIQ pain.
- FIQ PI ES 0.5 ("moderate") - left out.
- "Recruited from community rheumatology clinics" - not in Methods (only
  "a rheumatologist (DCA) confirmed the diagnosis"); likely invented.

Changes (wording approved by the clinician, all six points):
- scoring-criteria.md rewritten: one tool per design - RoB 2 (rows from the
  signalling-question logic; concealment not reported = Some concerns),
  CASP cohort (12 questions) and case-control (11), classic versions,
  JBI analytical cross-sectional (8 items), AMSTAR 2 (16 items, 7 critical,
  Shea 2017 overall-confidence rule). The < 10% / 10-20% / > 20% and
  "< 20% loss" cut-offs are gone (RoB 2 has none); the report states the %
  missing and the reasons in each group. GRADE: no inconsistency downgrade
  for a single study, a surrogate outcome counts as indirectness, the steps
  must be shown and must add up. Sources and the CASP CC BY-NC-SA note.
  Plain ASCII.
- appraisal-guide.md: two accuracy rules (effect size and P with the
  outcome and time point, authors' own words; "not reported" instead of
  guessing); section 5 names the tool per design and adds the CASP and JBI
  answer scales; section 7 asks for the GRADE steps (neutral example, not
  the Ang answer); study-type notes name each tool.

Size: guidelines sent with every article 6,745 -> 12,086 characters. The
appraisal.py comment budgets about 90,000 characters for article +
guidelines + prompts in a local run; Ang PDF 32,555 characters fits. An
article near the 80,000 limit may not fit (93586 of ~90000); lowering APPRAISAL_LOCAL_MAX_CHARS is a separate PR.

Next: Ang run (same settings) - check randomisation, missing data, GRADE
steps, effect sizes on the right outcome, no invented recruitment source;
prompt audit; rebuild the colleague zip.

Tests: +12 tests/test_s53_appraisal_clinical.py, all failing first on the old files.
2683 passed, 10 deselected.

## Session 53 (cont. 26) - 2026-11-30

Record: PR #152 (628b1ec, merge 0b27eab, merged 2026-11-30 23:42 local; CI run 46453016320 green) - Appraisal scoring: one tool per study design, no fixed missing-data cut-offs, GRADE steps, accuracy rules

Ang run after PR #152 (Ollama gemma4:e4b, no time limit, 20261130_234332):
- Randomisation: Some concerns (concealment not reported) - first time in
  four runs.
- Missing data: no cut-off quoted; 4 of 32 (12.5%) with reasons, not split
  by group.
- GRADE: steps add up (High - 1 (risk of bias) = Moderate), but no
  downgrade for indirectness (NFR threshold is a surrogate) or imprecision
  (n = 32, pilot); the criteria give Low.
- Effect sizes: none quoted, none misattributed; FIQ pain, FIQ PI and PHQ-8
  left out of the secondary outcomes.
- Recruitment: no invented source; the "setting" given is the IRB's
  institution; country not stated.
- Tool: RoB 2 only.
- New: +/- written as a hyphen ("mean - SD 4.4 - 13.7 mA"). The PDF text
  loses +/- and sometimes the minus sign (week 12 UC -5.4 reads "5.4" in
  the copied text; the model's -5.4 was right). Guide rule goes in PR E.
Checked by the clinician against the PDF: NFR week 12 7.3 +/- 9.2 vs
-5.4 +/- 13.5 mA, P = 0.01; NFR pain ratings weeks 6 and 12; one NSAID
washout and one PRN breach (drug diary); at least 45 per group (90) for the
clinical outcomes; Eli Lilly consulting fees < $10,000 - all match. Open:
whether the paper names a grant or funder (the report's funding line gives
only the conflict of interest).

Prompt audit (looks 36-38):
- No formatting damage in the 11 prompt files (no escapes, no doubled
  lines, LF, no BOM); "23 sentences" was the console showing en dashes.
  Only the three appraisal prompts (deleted in PR #150) were damaged.
- Sent to the AI: formulator, searcher, validator (RCT Search, menu 5);
  writing-report (--mode writing --report); builder, reviewer, tester
  (--mode coding --revise only).
- Never sent: writer, editor, qa, researcher (menus 2 and 4 use prompts in
  writing.py and search.py).

Changes (decisions 1-3 approved by the clinician):
- Deleted writer-, editor-, qa-, researcher-prompt.md; ROLE_FILES_WRITING,
  ROLE_FILES_SEARCH, their ALL_MODES keys and four DOC_FILES_BY_ROLE
  entries removed. --list-roles for a mode without prompt files says so;
  show_stats counts only the remaining roles.
- rct_search.py: the Validator gets the Formulator's PICO question (it saw
  only the Searcher's answer). Report note and Next Steps point to
  input/appraisal/ and Appraisal (menu 3), not "copy URLs" / src/main.py.
- formulator-prompt.md: one answer, no questions; guessed elements marked
  "(assumed)" and listed; P/I/C/O labels kept for the PICO JSON parser.
- searcher-prompt.md, database-guide.md: controlled vocabulary per database
  (none in Scopus / Web of Science); validated RCT filter only where one
  exists (PubMed/MEDLINE HSSS, Embase), none on CENTRAL, otherwise "no
  validated filter"; no language restriction by default (Cochrane advice);
  any user limit stated.
- validator-prompt.md, validation-criteria.md: no result-count checks (the
  strategy has not been run); the seven databases are named in the
  Validator's own checklist; Outcome terms optional; Filters and limits
  check. Verdict wording "Overall decision:" / APPROVED FOR DOWNLOAD /
  REQUIRES REFINEMENT unchanged.
- builder-, reviewer-prompt.md: no docs/project/PRD.md (developer-only, not
  in the download); "say so and stop" instead of asking; code-block example
  fixed.
- writing-report-prompt.md: repeated rules removed.
- Rewritten files are plain ASCII.

Next: PR E (APPRAISAL_LOCAL_MAX_CHARS; +/- and minus-sign rule; stale
tests/ sentence in architecture.md); optional RCT Search run with the new
prompts; rebuild the colleague zip. Later: the 26 prompts written in code
(look36 section 6).

Tests: +12 tests/test_s53_prompts_audit.py, all failing first on the old files.
2695 passed, 10 deselected.

## Session 53 (cont. 27) - 2026-12-01

Record: PR #153 (bcfb278, merge 488f15f, merged 2026-12-01 00:51 local; CI run 46466354747 green) - Prompt audit: remove unused role prompts; fix the RCT Search prompts

PR E (approved by the clinician, all four points):
- appraisal.py: the local limit was a fixed 80,000 characters for the
  article alone; the comment assumed ~3,300 characters of guidelines, but
  they are ~12,000 since PR #152. An article near 80,000 made a ~93,600
  prompt; Ollama drops the start, i.e. the guidelines, silently.
  local_article_limit() = min(80,000, LOCAL_PROMPT_BUDGET 90,000 - system
  prompt with guidelines - task text), worked out per article; a custom
  checklist lowers it. With an empty docs/ folder it stays 80,000, so the
  Session 48 limit tests are unchanged. The skip message names the limit
  for the run.
- appraisal-guide.md: sign rule (PDF text loses +/- and minus signs; run
  234332 wrote "mean - SD 4.4 - 13.7 mA"; write +/-, copy minus signs, or
  "(sign to check in the PDF)"); section 7 asks for all five GRADE domains,
  each stated (run 234332 skipped indirectness for the NFR surrogate and
  imprecision for n = 32).
- readme_appraisal_pipeline.txt: describes the new limit.
- architecture.md: "menus 1-5 read them" -> RCT Search (menu 5), --report,
  --revise; the "empty tests/ folder (planned fix)" sentence -> fixed in
  PR #149; note on the limit.

Next: Ang run (same settings) - check signs (+/-, -5.4), all five GRADE
domains, and the earlier six points; rebuild the colleague zip
(D:\s53_make_zip.py expects the new main). Open: whether the Ang paper
names a grant or funder. Later: the 26 prompts written in code (look36
section 6); optional RCT Search run with the PR #153 prompts.

Tests: +10 tests/test_s53_appraisal_limit.py, all failing first on the old code.
2705 passed, 10 deselected.

## Session 53 (cont. 28) - 2026-12-01

PR: Appraisal: no invented risk-of-bias reasons; GRADE domains before steps; LaTeX safety net; clearing old results (branch s53-appraisal-honesty).

Why: Ang run 053108 (gemma4:e4b, after PR #154) passed signs, randomisation and
missing data, but:
- GRADE arithmetic wrong again (two downgrades named, final level still Moderate;
  same in run 225914). The guide listed the final level before the domains.
- Three details not in the PDF were invented: dropouts "1 from each group",
  "rescheduling/return visits" for drug-diary breaches, an implicit
  intention-to-treat analysis (run 225914 invented recruitment clinics).
- Indirectness not downgraded for the NFR threshold; "$\rightarrow$" LaTeX in the
  text; section 7 copied the instruction line.
Decision (Dr. Chan, 2026-12-01): the NFR threshold is a surrogate outcome
(physiological measure in place of how patients feel or function), so indirectness
is downgraded. Expected Ang main-outcome grade: High - 1 (risk of bias)
- 1 (indirectness) - 1 (imprecision) = Very Low. The guide keeps a neutral example.

Changes:
- appraisal-guide.md section 5: every risk-of-bias reason from the article, else
  "not reported"; missing-data reasons only if given, else "not reported by group".
  Section 6: judge on clinical outcomes, not a surrogate alone. Section 7: five
  domains first (downgrade / no downgrade each), then the steps, then the final
  level; surrogate defined; "Write your results, not these instructions."
- scoring-criteria.md: same missing-data rule.
- appraisal.py: _clean_latex() wraps _strip_fences(): $\rightarrow$, $\geq$,
  $\leq$, $\pm$, $\times$ ... become ->, >=, <=, +/-, x; amounts like $10,000 untouched.
- readme_appraisal_pipeline.txt: known limit (invented details); section 8 says
  the app adds the AI statement (code since PR #150); LaTeX note.
- Setup guide: new CLEARING OLD RESULTS section. Help page: folders note and
  appraisal warning.
- tests/test_s53_appraisal_honesty.py: 11 tests, failed first on the old files.
Tests: 2716 passed, 10 deselected (pytest -m "not live").
Previous: PR #154 (6f69141, merge d3c6745, merged 2026-12-01 05:27 local; CI run 46516569880 green) - Appraisal: local article limit from the guideline size; sign rule; five GRADE domains
Open: rerun Ang with the new guide; rebuild the colleague zip (D:\s53_make_zip.py
with the new main).

## Session 53 (cont. 29) - 2026-12-01

Record: PR #155 (854af8c, merge eb7cbe7, merged 2026-12-01 06:09 local; CI run 46524251408 green) - Appraisal: no invented risk-of-bias reasons; GRADE domains before steps; LaTeX safety net; clearing old results (branch s53-appraisal-honesty)

Ang rerun with the new guide (Ollama gemma4:e4b, no time limit, Ang 2010 PDF, 20261201_062734; file output/appraisal/APPRAISAL_Arthritis Care Research - 2010 - Ang - Cognitive behavioral therapy attenuates nociceptive responding in patients with-1_20261201_062734.docx):
- GRADE arithmetic still wrong: the model wrote "High - 1 (risk of bias) - 1 (indirectness) - 1 (imprecision) = Moderate".
  Model's GRADE lines (copied by script):
    > GRADE Domains Check:
    > Risk of bias: Downgrade (Some concerns)
    > Inconsistency: No downgrade (Not judged from a single study)
    > Indirectness: Downgrade (The primary outcome, NFR threshold, is an objective physiological measure used in place of how patients feel or function—a surrogate outcome).
    > Imprecision: Downgrade (Small sample size, n=32 total; wide confidence intervals are implied by the large SDs reported for NFR changes).
    > Publication bias: No downgrade (Not assessed/reported)
    > GRADE Steps: High - 1 (risk of bias) - 1 (indirectness) - 1 (imprecision) = Moderate.
    > Quality of evidence: Moderate.
- Expected (Dr. Chan decision, cont. 28): High - 1 (risk of bias) - 1 (indirectness) - 1 (imprecision) = Very Low.
- Three prompt-only fixes have now failed on gemma4:e4b: PR #152 (steps
  must add up), PR #154 (five domains), cont. 28 (domains before steps);
  runs 225914, 053108, 062734. GRADE lives only in the prompt
  (appraisal-guide.md section 7, scoring-criteria.md); no code in
  appraisal.py checks the arithmetic.
- Other checks from the cont. 28 list:
  - signs (+/-, -5.4): pass
  - all five GRADE domains stated: pass
  - no invented risk-of-bias details: FAIL
  - no LaTeX in the text: pass
  - no copied instruction line: FAIL

Decision: the app works out the final GRADE level from the domains; the
model's arithmetic is no longer trusted (Next work item 23; Known Issue #70).
Open: item 23; rebuild the colleague zip (D:\s53_make_zip.py with the new main).

## Session 53 (cont. 30) - 2026-12-01

Branch s53-grade-calc (PR number and merge hash: record at next session open).
Next work item 23 / Known Issue #70: the app calculates the GRADE final level.

- grade_calc.py (new, stdlib only): RCT = High, observational = Low, other
  designs (reviews, non-randomised trials) -> not calculated; downgrades only
  (an upgrade -> not calculated); final = start - downgrades, floor Very Low;
  anything unreadable -> 'GRADE not calculated: <what>'. No defaults.
- Its first version passed its own 17 tests but read nothing in the real
  report ('GRADE section not found'): the tests used a tidy fixture, not the
  model's output. Lesson again: verify the artifact, not the summary.
- Fixes for the real layout: no GRADE heading -> the section holding the
  domain lines ('## 7. Overall Judgement'); design from the first
  'Study design:' line (section 1); decision B (Dr. Chan, 2026-12-01): a plain
  'Downgrade' takes its size from the report's own GRADE Steps line; no size
  there, or the domain line and the Steps line disagree -> unreadable.
- Wiring: appraisal.py imports apply_grade_check; run_appraisal calls it
  right after _strip_fences, so the .md, .docx and process log get the app
  line; console prints '[GRADE] ...'. The model's own text is kept.
- Result on the real 062734 report: 'GRADE level calculated by the app:
  Very Low (High - 1 (risk of bias) - 1 (indirectness) - 1 (imprecision) =
  Very Low). Model wrote Moderate; the steps give Very Low.'
- Guide section 7: each domain 'no downgrade', 'downgrade 1' (serious) or
  'downgrade 2' (very serious), matching scoring-criteria.md ('two for very
  serious'); the old example downgraded for inconsistency, which
  scoring-criteria.md forbids for a single study; new example
  High - 1 (risk of bias) - 2 (imprecision) = Very Low.
  test_s53_appraisal_honesty.py: the 'write "downgrade" or "no downgrade"'
  assertion now checks the new wording (same test).
- Tests +34: test_grade_calc.py 17, test_grade_real_report.py 10,
  test_grade_wiring.py 4, test_grade_guide_wording.py 3. Fixture
  tests/fixtures/appraisal_ang_20261201_062734.md = unedited run output.
  Suite 2750 passed, 10 deselected.
- Found in passing: input/sr/study_overrides.yaml was missing from the
  working folder (restored with git restore; cause not found; first suspect:
  cont. 28 'clearing old results'). Watch for it after the next run.
Open: item 23 e-g.

## Session 53 (cont. 31) - 2026-12-01

Branch s53-ocr-rate-prompt. OCR Finance rate wording made clear for users
(user request): the one-run prompt now reads 'To override default rate for
this run only; key in currency and new rate (e.g. USD 7.79) after the ":"
at end of line and press enter. Enter with empty line will use the default
rate:'. Same wording in the 'Not understood' message, the ask_rates
docstring and readme_ocr_pipeline.txt step 4; 'CODE RATE' no longer appears
in finance.py or the readme. test_s50_ocr_finance2.py readme phrase updated
(same test). Tests +3 tests/test_ocr_rate_prompt.py; 2753 passed. No logic change.

## Session 53 (cont. 32) - 2026-12-01

Branch s53-finish-ocr-appraisal (PR number: record at next session open).
- OCR Finance: PR #158 merged (clearer rate prompt). Second prompt, after a
  rate is accepted, is now short: 'Another currency and new rate, or press
  Enter to continue:'; after 'Not understood' the full prompt shows again
  (finance.py RATE_PROMPT / ANOTHER_PROMPT). User saw the full prompt twice.
- Appraisal: live run 20261201_125445 (gemma4:e4b, new guide) PASSED item 23 e: app
  line first under '## 7. Overall Judgement', Very Low, model's Moderate
  (High - 4 = Moderate) flagged. Model now writes 'Downgrade 1/2'.
- g) on a mismatch the app adds 'Note from the app: the GRADE level is X, not
  Y as written below (see section 7).' under the Evidence Quality Statement.
- h) guide: 'a surrogate outcome alone is "downgrade 1" (serious)'.
- Known Issue 70 closed (rows removed from HANDOFF Open Issues and README
  Known Issues). Limitations kept: upgrades not calculated; invented small
  risk-of-bias details on gemma4:e4b (reviewer checks against the PDF).
- input/sr/study_overrides.yaml still present after the run.
- Tests +7 (test_s53_finish.py 5, failed first 4 of 5; test_grade_live_125445.py
  2, pins the live report); fixture appraisal_ang_20261201_125445.md. 2760 passed.

## Session 53 (cont. 33) - 2026-12-01

Branch s53-da-coding.
- Branch row -> PR #159 / 1aec82e.
- data_analysis: data coding intake (pipelines/data_analysis/coding.py). A .docx/.md/.txt
  codebook in input/data_analysis/ is read with the data file; entries '(var; 1=F,0=M)'
  (half/full-width brackets); a wk0_ entry applies to wk16_/wk26_/wk52_. Text cells
  'label (n)' (e.g. '有 (1)') become numbers with or without a codebook. Values not in the
  codebook are counted per column, never printed. Hook in cli.py after read_table; any
  failure prints [CODING] and the run continues. Tests +6. 2766 passed.
- PR script re-runs itself with .venv python and works in ROOT (venv + working-folder guard).
- Not done: merging several data files by Case_id; using codebook labels in the report.

## Session 53 (cont. 34) - 2026-12-01

Branch s53-da-mixed.
- Branch row -> PR #160 / 3a488ef (data coding intake, merged after a false CI STOP:
  the script checked before GitHub registered the check).
- Live check on the Ankle study (114 rows, 527 columns): codebook .docx read, 16 coded
  variables, 54 columns covered, 44 'label (n)' columns -> numbers. 13 wk16 columns stayed
  text: they mix 'label (n)' text with plain numbers. Fixed: mixed columns are converted;
  any other text leaves the column unchanged. Tests +3. 2769 passed.
- PR scripts: CI wait now sleeps and retries; 'no checks reported' counts as pending.
- Open: 'Skipped' list names the codebook as skipped (cli.py wording); codebook item
  wk0_UHS1 vs column wk0_UHS; derived scores (CAIT total, SEBT means) not in the data -
  formulas to be agreed before coding.

## Session 53 (cont. 35) - 2026-12-01

Branch s53-da-safe-codes.
- Branch row -> PR #161 / fddb91c.
- Bug in PR #161 found on the Ankle study (user checked the text cells locally): the
  'label (n)' regex took the last bracket of any cell, so 'A (1)／B (1)／C (1)' -> 1,
  '中藥 （120）／針灸 （120）／跌打（300）' -> 300, '大腸 (1750) 耳鼻喉 (30)' -> 30
  (wk26_SOPC3, wk26_TCM4, wk26_PSOPC4). No report had been written from them.
  Fix: a code needs a digit-free label and one bracket; other text leaves the column
  unchanged. Bare labels ('有', '沒有') take the label's unique code from the whole file
  (wk16 yes/no columns). Numbers outside a column's label codes (>= 2 codes) are flagged
  (wk52_UHS '95.0'). Tests +6. 2775 passed.
- Data cells for the user to fix in a copy: wk26_SOPC3/TCM4/PSOPC4 totals, wk26_FAAMScoreLiving
  '30-40', wk16_FAAM27 '毫不困難' (= 4), wk52_UHS 95.0.
- Lesson: a code parser must refuse what it cannot read uniquely; 'last number in brackets'
  is a silent wrong answer.

## Session 53 (cont. 36) - 2026-12-01

Branch s53-da-clean.
- Branch row -> PR #162 / 5dd5a96. Live check after PR #162: 61 columns coded, only wk52_UHS (1)
  outside its codes, no 'values not in the codebook'.
- User asked the app to normalize the odd cells instead of fixing them by hand. New
  pipelines/data_analysis/clean.py, run in the coding hook before the codebook:
  FAAM answer words -> score (不適用 -> missing); in mostly-number columns several bracketed
  amounts -> sum, a range ('30-40') -> missing; numbers outside a column's label codes ->
  missing; number-text columns -> numeric. Every change goes to
  reports/data_analysis/cleaning/<time>_cleaning_log.csv (column, Case_id, old, new, rule);
  cleaned copy to output/data_analysis/cleaned/; the source file is never written. Screen
  shows counts only. Tests +8. 2783 passed.
- Open: [CODING]/[CLEAN] lines are printed, not in run.log (cli.py logger not known here);
  summing per-visit costs of different treatments may not be the wanted total - reviewer
  checks the change list.

## Session 53 (cont. 37) - 2026-12-01

Branch s53-da-scores.
- Branch row -> PR #163 / 4fc88ff. Live Ankle run after PR #163: 15 cells cleaned (sum 9, range 4,
  FAAM word 1, out-of-code 1), 8 columns number text -> numeric; user checked the change list: OK.
- Derived scores (pipelines/data_analysis/scores.py, run in the coding hook after to_numbers):
  wkN_CAIT_total (all 9 items, maxima 5,4,3,3,2,3,4,3,3), wkN_FAAM_ADL_pct / _Sport_pct
  (>= 19 / 6 answered; thresholds are an assistant choice), wkN_SEBT_<dir>_pctLL and composite for
  the affected leg (wk0_CAIT0 1 = left, 0 = right, per codebook; mean of available trials).
  Columns appended; saved in the cleaned copy. BW/BH note (codebook: BW = height, BH = weight). Tests +5. 2788 passed.
- Decisions: statsmodels allowed (user, for the mixed model). Reference scoring files not received;
  standard scoring used. Group coding not confirmed: labels stay 'Group 1 / Group 0'.
- Next: trial tables (Table 1 with SMD, Table 2 ANCOVA / change / raw, Table 3 significant, unadjusted),
  then the mixed model (Table 4, statsmodels pinned).

## Session 53 (cont. 38) - 2026-12-01

Branch s53-da-trial.
- Branch row -> PR #164 / 85d7e16. Live Ankle run after PR #164: 28 score columns, all continuous;
  missing counts match the item columns (wk0 CAIT 2, wk26 SEBT 11, FAAM Sport 16-18).
- Analysis menu 5 = Trial tables (pipelines/data_analysis/trial.py): Table 1 (mean (SD), median [IQR],
  n (%), SMD, no p), Table 2 per outcome x follow-up (group means, change, Welch raw and change
  differences, ANCOVA follow-up ~ group + baseline by numpy OLS, Cohen's d), Table 3 ANCOVA p < 0.05
  marked NOT adjusted for multiplicity. trial_tables.xlsx/.md in output/data_analysis/<run_id>/.
- Group coding (user decision, assumed): Group_random_wk52 1 = dextrose prolotherapy, 0 = control;
  labels 'Group 1 (Prolotherapy, assumed)' via trial.KNOWN_ARMS, with a sign-flip note. Other group
  columns show codes only.
- [CODING]/[CLEAN]/[SCORE] lines now in run.log (hook gets say=show). First apply stopped:
  test_menu_invalid_choice used '5' as the invalid choice; now '9'. Tests +7. 2795 passed.
- Open: per-protocol run (Withdraw), binary outcomes (RD/RR/OR), mixed model (Table 4, statsmodels
  approved), live comparison with the external reference tables.

## Session 53 (cont. 39) - 2026-12-01
- PR #166 (branch s53-da-study): data_analysis study settings. New study.py: <data>.study.json next to the data
  (group, arm labels, arms_confirmed, baseline/follow-up prefixes, outcomes, baseline variables); built from
  examples/study_ankle_prolo.json or detected from column names, saved, reused; unreadable file never overwritten.
  trial.py now generic (settings-driven). Column prompts accept names; Enter at group prompt = saved group.
- Readme/readme_data_analysis_pipeline.txt: Session 53 section (codebook, cleaning, scores, Trial tables vs
  Comparison, study settings, new data set steps).
- Tests: 2801 passed. Group_random_wk52 labels still ASSUMED (1 = prolotherapy, 0 = control).
- Next: mixed model (statsmodels), binary outcomes, per-protocol.

## Session 53 (cont. 40) - 2026-12-01
- PR #167 (branch s53-da-mixed): data_analysis mixed model. New mixed.py: Trial tables Table 4, one MixedLM per outcome
  (follow-up ~ visit x group + baseline, random intercept per patient, REML, z-based CI): per-visit difference,
  average over visits, group x visit p; patients with missing visits kept. Sheet Table4_mixed_model, .md section,
  result key table4. statsmodels 0.15.0 (requirements updated); missing statsmodels -> "not run".
- study.py: group prompts show [Enter = #N name]; clean_names removes hidden characters from column names on load.
- Branch row format fixed (". Before it:"). Readme section cont. 40 added.
- Tests: 2808 passed. Group_random_wk52 labels still ASSUMED (1 = prolotherapy, 0 = control).
- Next: per-protocol (Withdraw; meaning of 1 to confirm), binary outcomes (RD/RR/OR).

## Session 53 (cont. 41) - 2026-12-01
- PR #168 (branch s53-da-flow): new flow.py - Trial tables add participant flow (CONSORT: randomised, withdrew,
  seen per visit, withdrew with follow-up), blinding check (own-arm guesses, Bang index, approx 95% CI) and an
  off-by-default per-protocol sensitivity (per_protocol.enabled). Sheets Flow / Blinding; result keys flow,
  blinding, per_protocol.
- study.py: extras() detects withdraw / blinding_guess / per_protocol (confirmed false); _add_extras adds them
  to an existing .study.json without changing existing entries.
- Ankle (counts only): Withdraw = 1 for 6 (4 grp1, 2 grp0), 5 of 6 without follow-up; Group_Participants_wk52
  agrees with the randomised arm 63/109 (58%) -> likely patient's guess (to confirm). Arm labels still ASSUMED.
- table.py: 2 padding spec(s) now use _wpad (wide characters count 2).
- Tests: 2814 passed. Next: binary outcomes (RD/RR/OR).

## Session 53 (cont. 42) - 2026-12-01

- PR #169 (branch s53-da-pairs): data file + description file pairs. New SOURCE_CODE/pipelines/data_analysis/pairs.py (find_pairs, parse_names, read_pair, prepare_folder); hook in SOURCE_CODE/pipelines/data_analysis/cli.py list_inputs() before the file list is made; writes <stem>_with_names.csv in input/data_analysis; originals unchanged; [PAIR] screen lines.
- Example: UCI WDBC (wdbc.data + wdbc.names): 569 rows, diagnosis Malignant/Benign, id_number left out, 30 features <feature>_mean/_se/_worst. Readme section added (also: .study.json is made automatically by option 5).
- +tests tests/test_s53_data_analysis_pairs.py.

## Session 53 (cont. 43) - 2026-12-01

- PR #170 (branch s53-da-prompts): new SOURCE_CODE/pipelines/data_analysis/column_prompts.py (wrap, kind, resolve); hook at top of cli.analysis_menu wraps input_fn. Comparison/Effect size only: outcome hint (example measurement), group [Enter = #n name] when one group column, category typed as outcome -> offer to use it as group, measurement typed as group -> asked again. Inactive under pytest unless column_prompts.FORCE.
- .study.json only saved when a group column or visit columns are found: not made (see PR notes).
- Readme: PR #169 sentence corrected (settings file made when the data file is loaded); PR #170 section.
- +tests tests/test_s53_data_analysis_prompts.py.

## Session 53 (cont. 44) - 2026-12-01

- PR #171 (branch s53-da-study-save): study.py saves .study.json only when a group column or visit columns were found (or settings came from an example): flag _pr171_save after 'how = ...', _pr171_worth_saving(cfg); message 'no settings file saved' instead of 'settings detected from column names, saved'.
- Guards: line 352 (_add_extras): only when the file exists or something was found; line 248 (setup): only when something was found or from an example.
- PR #170 note: its study.json part was skipped (message built from pieces); done here. Test count 2814 -> 2828 at PR #169: only tests/test_s53_data_analysis_pairs.py (7) changed; other 7 unexplained.
- +tests tests/test_s53_data_analysis_study_save.py.

## Session 53 (cont. 45) - 2026-12-01

- PR #172 (branch s53-da-wording): file/sheet prompts show the range, e.g. 'File number (1-2; Enter = 1, 0 = stop)'; 'Also in the folder (used automatically)' list; 'Skipped' only for files really not read; non-trial data: only the 'no settings file saved' [STUDY] line.
- New SOURCE_CODE/pipelines/data_analysis/folder_notes.py (describe); cli.py 'if skipped:' block replaced.
- study.py: module flag _PR172['quiet'] (reset at top of setup, set from _pr171_save).
- PR #171 confirmed on WDBC: no wdbc_with_names.study.json written. +tests tests/test_s53_data_analysis_wording.py.

## Session 53 (cont. 46) - 2026-12-01

- PR #173 (branch s53-da-cluster): new SOURCE_CODE/pipelines/data_analysis/menu_extra.py. Menu option 6 = Clustering (k-means on z-scores, k scan 2-8 with silhouette, cluster profiles, session column cluster_k<k>), 7 = Plausible ranges (<data stem>.ranges.json, made by the app, applied on every load via wrapper around coding.apply_folder_codebooks).
- Hook block at end of cli.py wraps analysis_menu (prompt gets '6 = Clustering, 7 = Plausible ranges'; inactive under pytest unless menu_extra.FORCE); results appended to the report blocks. folder_notes.py lists .ranges.json. Example data: snsData.csv (teen SNS, 30,000 rows).
- +tests tests/test_s53_data_analysis_cluster.py.

## Session 53 (cont. 47) - 2026-12-02

- PR #174 (branch s53-da-polish): new SOURCE_CODE/pipelines/data_analysis/coding_quiet.py (quiet wrapper around coding.apply_folder_codebooks, hooked after the PR #173 block in cli.py): codebook covering 0 columns -> one [CODING] line.
- menu_extra.py: cap question before k-means (_limits/_cap, 99th/99.9th percentile, rare columns next value past median); warning for clusters < 1% of rows; clusters < 3 rows missing in cluster_k<k>; option 7 accepts 'column, low, high'.
- PR #173 confirmed on snsData.csv: age 13-20 range (437 set to missing) saved and re-applied on load; k = 5 gave a 1-row cluster (C5), the reason for capping.
- +tests tests/test_s53_data_analysis_pr174.py; tests/test_s53_data_analysis_cluster.py answers updated for the cap question.

## Session 53 (cont. 48) - 2026-12-02

- PR #175 (branch s53-da-groups): menu_extra.run_ranges refuses lowest > highest (was swapped: 'age,23,20' saved 20-23 and removed 24,477 ages); > 50% set to missing needs y (LARGE_SHARE).
- column_prompts.py rewritten: lists rebuilt at every prompt (SESSION_COLUMNS = True); cluster_k<k> offered as Enter default; cluster, then text, then count columns suggested; Enter with no default asks again.
- PR #174 confirmed on snsData.csv: capping gave 5 real clusters (65/24/4.3/4.1/2.7%), silhouette 0.22.
- +tests tests/test_s53_data_analysis_pr175.py.

## Session 53 (cont. 49) - 2026-12-02

- PR #176 (branch s53-da-counts): new SOURCE_CODE/pipelines/data_analysis/counts.py - tables of counts (first column labels, other cells whole-number counts, <= 30 x 30, mean >= 5, Total row/column left out) expanded to <stem>_long.csv via wrapper around pairs.prepare_folder; [COUNTS] REMINDER when the counts table itself is loaded (wrapper around coding.apply_folder_codebooks). Example: UmbrellaHandles.xlsx (Minitab) -> 408 rows, chi-square 11.79, df 4, p 0.019.
- column_prompts._clean / menu_extra._resolve accept '#2'. Minitab hint for .mwx/.mtw: made. '0 = cancel' message: made.
- Readme: Minitab reminder (only one-row-per-observation sheets or simple tables of counts are handled).
- +tests tests/test_s53_data_analysis_counts.py.

## Session 53 cont. - PR #177: counts table -> _long.csv switch
- New SOURCE_CODE/pipelines/data_analysis/counts_switch.py; cli.choose_file wrapped at the end of cli.py.
- A counts table is recognised from the list: X.xlsx/X.csv together with X_long.csv (written by PR #176).
- [COUNTS] line under the file list names the _long.csv number; choosing the counts table asks
  Enter = use _long.csv (no restart); n = reminder: stop (0), run the app again, choose that number.
- Fallbacks (printed as NOTE:): ASK = False (reminder only) / NOTES = False if older tests need it.
- +9 tests/test_s53_data_analysis_counts_switch.py; readme section added.

## Session 53 cont. - PR #178: ;-separated CSV + handoff summary (data_analysis)
- New SOURCE_CODE/pipelines/data_analysis/csv_sniff.py; table.py: pd = csv_sniff.proxy(pd).
  pd.read_csv gets sep=';'/tab/'|' when the header line uses it more than commas; spaces around
  column names stripped. Optional parts (NOTE: lines): menu accepts '#1'; single [COUNTS] line;
  help page Data analysis guide (marker PR178-data-analysis-help). Readme quick guide added.
- Data analysis state: menu 1 Comparison, 2 Effect size, 3 Correlation, 4 Random forest,
  5 Trial tables (ANCOVA, mixed model, flow, blinding), 6 Clustering, 7 Plausible ranges.
  Automatic files: .study.json, .docx codebook, .data+.names, .ranges.json, counts -> _long.csv.
- Open items: Ankle arm labels still assumed (1 = dextrose prolotherapy, 0 = control,
  arms_confirmed false); PR #175 check on snsData (reversed range refused, >50% warning,
  [Enter = #41 cluster_k5]); Random forest has no way to leave out ID-like columns (PR #179
  idea); [CODING]/[CLEAN] lines are on screen only, not in run.log; matplotlib pyparsing warnings.

## Session 53 cont. - PR #179: menu 8 = Possible causes
- New SOURCE_CODE/pipelines/data_analysis/causes.py; cli.analysis_menu wrapped at the end of
  cli.py (input proxy: '8' at the menu runs causes.run, results appended to the report list).
- Leaves out ID / date-time / code / one-value columns (Enter = OK); yes/no outcome: only days
  with both answers; repeated code (e.g. LCID): GroupKFold, also shows the random-split score.
- Top 3 by permutation importance on held-out rows, direction higher/lower, plain verdict
  (ROC AUC 0.8/0.7/0.6; R squared 0.5/0.25/0.1). Wording: "possible causes", not "KPI".
- Help page: Data analysis card guide added (marker PR179-data-analysis-guide) if NOTE: made.
- Complaints data (TrainingData_(finding cause of complaints).csv): no complaint rows 13-19 Nov;
  complaint times not on the hour (leak via hour_id); option 4 with random rows gave AUC 0.993.
- Open: Ankle arm labels assumed; PR #175 SNS check; adjusted model (load-adjusted) not built.

<!-- s53-launchers-py311 -->
## Launchers and user guides (Session 53)
- Launchers (.bat/.sh) accept ONLY Python 3.11; other versions ignored and never changed. No 3.11 -> STOPPED message naming the other version, browser downloads python-3.11.9 installer, nothing installed. .venv built with another version is rebuilt (old kept as .venv.old until it works).
- Setup_Instructions_for_Users.txt: Steps 1-6 (1 Python 3.11 only, 2 get app, 3 .env, 4 start, 5 AI, 6 icons). Launcher .env note points to Steps 3 and 5.
- readme_data_analysis_pipeline.txt rewritten for users; technical notes at end.
- readme_data_analysis_pipeline.txt: user guide on top; original technical reference kept unchanged at the end (report.py reads section 4; code cites 3.7-3.11).
- START_HERE.txt is at the repo root (not Readme/).
- User zip: D:\AI_kcMedicalResearch_share\make_user_zip.py (outside repo; git archive of GitHub main; .gitattributes export-ignore keeps developer files out).

<!-- s53-sr-overrides-example -->
## input/sr: blank study_overrides.yaml + worked example (Session 53)
- input/sr/study_overrides.yaml (blank, comments only) and input/sr/study_overrides_example.yaml (copy of reference/sr_cbt_fibromyalgia/study_overrides.yaml) are force-added (git add -f) although input/ is in .gitignore. They ship in the GitHub Download ZIP and the user zip; the rest of input/, output/, reports/ stays ignored.
- Never commit real review corrections in study_overrides.yaml. Optional on the dev PC: git update-index --skip-worktree input/sr/study_overrides.yaml
- User zip: D:\AI_kcMedicalResearch_share\make_user_zip.py (outside the repo, saves next to itself; checks that study_overrides.yaml is blank).

## Session 54 - 2027-01-01

- OCR menu 8 option 4 Medication (PR #182, merged ec0b9c7, CI #836 green):
  all files -> one drug list (reviewer may leave drugs out, "2 5" or "2,5");
  drug information per drug, max 5 bullets per item (cut in code, CHECK
  note); interaction check covers EVERY pair in calls of max 4 drugs
  (interaction_groups; 10 drugs = 10 calls), merged (most severe shown,
  disagreement flagged), pairs with no answer listed as NOT checked;
  unreadable reply -> "Interaction check NOT done". Duplicate therapy asked.
  The OCR menu is now asked for 1 file too (Enter = record + SUMMARY).
- Live run, qwen3-vl:30b-a3b-instruct, 10 drugs: 43 of 45 pairs answered;
  broken JSON brackets in 2 of 10 calls repaired (repair_json, CHECK note);
  warfarin + clopidogrel major and atorvastatin + rosuvastatin duplicate
  found. The first single-call version found 4 interactions and missed both.
- Lessons: (1) a missing import (NameError at menu 8 -> 4) passed 6 tests
  because no test ran cli.run to option 4; a test now does. (2) An
  unreadable AI reply was written as "no interactions" - a silent wrong
  answer; now NOT done / NOT checked.
- Qwen links: .env.example pointed to the obsolete dashscope.aliyuncs.com
  portal; keys now come from modelstudio.console.alibabacloud.com (region-
  bound, shown once). dashscope-intl base URL still valid (Singapore); the
  DashScope domain gets no new features after 2026-09-30 (Alibaba docs);
  workspace host noted as an option. Setup guide gained Qwen key steps.
  tests/test_s54_qwen_links.py (3) also keeps the 4 code defaults equal.
- Rename to kcClinicSolution v1.0 tried and dropped (user decision,
  2027-01-01); name stays AI kcMedical Research v3.0.0. Nothing of it
  was committed.
- Open: a clinician should spot-check Medication drug information and
  interactions against a formulary before colleagues rely on it.
