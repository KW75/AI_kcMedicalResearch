============================================================
   AI kcMedical Research - Data Analysis (menu 7)
   User guide
============================================================

WHAT IT DOES
------------
Data Analysis runs statistics on your own table of data
(a spreadsheet or CSV file) and explains the results in
plain words.

  - It uses NO AI. No provider, model, API key or time
    limit is asked.
  - Everything runs on your computer. Your data NEVER
    leaves it, so it is safe for confidential and patient
    data.
  - You do not need to know statistics. The app chooses
    the right test, prints the reason, and tells you what
    the result means.
  - Your own files are never changed.


------------------------------------------------------------
 QUICK START
------------------------------------------------------------

1. Put your data file in the folder
      input\data_analysis
   (or click the "AI_kcMedicalResearch input" Desktop icon
   and open data_analysis).

2. Start the app, type  7  and press Enter.

3. Choose your file from the list. The app shows every
   column with its type and how many values are missing.
   Look at the Missing column: a column that is almost
   all missing will cause problems (see IF SOMETHING GOES
   WRONG).

4. Choose what you want to do (1-8, see below).

5. Answer the questions:
     - Column: type its number (3), #number (#3) or its
       name (age).
     - Several columns: separate them with commas, or give
       a range such as 5-40.
     - Enter: takes the default shown in [brackets].
     - 0: cancels.

6. Read the result. The menu comes back so you can run
   another option. Press Enter or 0 to finish.

7. Your results are saved in a new folder for each run:
     output\data_analysis\<run_id>\
        report.html   opens in your browser (easiest)
        report.docx   Word
        report.md     plain text
     reports\data_analysis\<run_id>\
        run.log       every step of the run


------------------------------------------------------------
 YOUR DATA FILE
------------------------------------------------------------

The app reads:
  .xlsx   Excel
  .csv    text table, separated by commas, semicolons (;),
          tabs or bars (|). The app works out which one.

Best layout: one row per person (or item, or
measurement), one column per measure, and column names in
the first row.

Special cases the app handles for you:

  - Minitab files (.mwx / .mtw): open them in Minitab and
    save as .xlsx first.

  - Two files called X.data and X.names (common in public
    datasets): the app joins them into  X_with_names.csv
    and uses that.

  - A table of counts (for example rows = groups,
    columns = answers, cells = how many): the app turns it
    into one row per count, saves it as  X_long.csv , and
    offers to switch to it. Choose the _long file for a
    chi-square test (option 1).

  - A codebook in Word (.docx) in the same folder: the app
    reads it to get column meanings and code labels (for
    example 1 = male, 2 = female). If it does not match
    the table you chose, the app says so and ignores it.

Files the app makes next to your data and reuses
automatically:

  <data>.study.json   Settings for Trial tables (option 5).
                      Made only when the app finds group or
                      visit columns, as in a clinical trial.
                      Check it once (see option 5).
  <data>.ranges.json  Your plausible ranges (option 7).
                      Applied every time you load the file.


------------------------------------------------------------
 THE 8 OPTIONS - WHICH ONE DO I NEED?
------------------------------------------------------------

  Are my groups different?               -> 1 Comparison
  How BIG is the difference?             -> 2 Effect size
  Do two measurements move together?     -> 3 Correlation
  Which columns best predict an outcome? -> 4 Random forest
  I ran a randomised trial with visits   -> 5 Trial tables
  Are there groups of similar rows?      -> 6 Clustering
  Some values are impossible             -> 7 Plausible
                                            ranges
  Something went wrong in some rows.
  What goes with it?                     -> 8 Possible
                                            causes


 1  COMPARISON
 -------------
 Compares one measurement (or category) across the groups
 of a category column, for example treatment vs control.
 The app chooses the test and prints why.

 What you get: the average (or count) for each group and a
 p-value.
   p below 0.05 = the difference is unlikely to be chance.
   p above 0.05 = no clear difference found.
 Example: umbrella use vs weather type gave p = 0.019, so
 there is a real link.


 2  EFFECT SIZE
 --------------
 A p-value says whether there is a difference. Effect size
 says how BIG it is: small, medium or large. Use it next
 to option 1. With a lot of data, even a tiny, unimportant
 difference can have a small p-value.


 3  CORRELATION
 --------------
 Checks if two measurements move together. The result r
 goes from -1 to +1:
   near +1  one goes up, the other goes up
   near  0  no link
   near -1  one goes up, the other goes down
 Moving together does NOT prove that one causes the other.


 4  RANDOM FOREST
 ----------------
 You choose one outcome column. The app ranks the other
 columns by how much they help predict it. Useful to find
 which measures matter most.


 5  TRIAL TABLES
 ---------------
 For randomised trials with groups (arms) and visit
 columns (wk0, wk16 ...). Makes the usual report tables:
   - baseline table (groups at the start)
   - results at each visit, adjusted for the starting value
   - results over all visits together
   - CONSORT flow (how many people at each stage)
   - blinding check
 The app uses <data>.study.json to know which column is
 the group and which are the visits.
 IMPORTANT: open the .study.json once and check that the
 group names are right (which number is treatment, which
 is control). If they are swapped, every result is the
 wrong way round.


 6  CLUSTERING
 -------------
 Finds groups of similar rows. The app asks:

   1. Columns to use. Enter = all number columns, or type
      a list or range such as 4-40.
   2. Cap extreme values? Enter = yes. A few very large
      values then cannot form a group of their own. Your
      file is not changed.
   3. Number of groups (k). Enter = the app tries 2 to 8
      and suggests one. A number of groups you can
      describe is often more useful than the suggestion.

 What you get: the size of each group and what stands out
 in it (which columns are well above or below average),
 with a score from -1 to 1 for how clear the groups are.

 IMPORTANT - check the line "Rows used". A row with a
 missing value in ANY chosen column is left out. If only a
 small part of your rows is used, leave out the columns
 with many missing values (see the Missing column in the
 table) and run it again.

 Then: the app adds a column such as cluster_k2 for this
 session (your file is not changed). It offers to describe
 the groups by another column straight away, for example
 gender. You can also choose it as the group in another
 option, such as 1 Comparison, to see how the groups
 differ.


 7  PLAUSIBLE RANGES
 -------------------
 Set the lowest and highest believable value for a column
 (for example age 18 to 100). Values outside the range are
 set to missing for the analysis. Your file itself is not
 changed. The ranges are saved in <data>.ranges.json and
 applied every time you load the file. You see a line like
    [RANGE] age: 120 value(s) outside 18 to 100 set to
    missing
   - A range where low is above high is refused.
   - If more than half the values fall outside, the app
     warns you. The range or the units are probably wrong.
   - To change a range, run option 7 again. To remove all
     ranges, delete <data>.ranges.json.


 8  POSSIBLE CAUSES   (new)
 --------------------------
 Use this when some rows have a problem (a complaint, a
 dropped call, a diagnosis) and others do not.

   1. Choose the outcome column you want to explain.
   2. The app leaves out ID, time and code columns.
   3. It lists the top 3 columns that go with the outcome,
      and whether they are higher or lower when it happens.
   4. It gives a plain score for how well these columns
      tell problem rows from normal rows:
      good / fair / weak / no better than guessing.

 How to read it:
   - These are POSSIBLE causes to check, not proven ones.
     A column can change because of the problem, not the
     other way round.
   - A score that looks too good to be true usually is.
     Check how the data was collected: for example, were
     problem rows recorded at different times, or worked
     out differently from normal rows? If so, ask the
     person who supplied the data.


------------------------------------------------------------
 PRIVACY
------------------------------------------------------------

  - Reports show summaries only, never single rows.
  - Groups with fewer than 3 values show only their size.
  - Nothing is sent over the internet.


------------------------------------------------------------
 RECENT UPDATES
------------------------------------------------------------

  - NEW option 8 Possible causes: finds the top 3 columns
    that go with a problem, with a plain score.
  - CSV files separated by semicolons (;), as saved by
    Excel in many European countries, now open correctly.
  - In the menu you can type  #1  as well as  1.
  - Tables of counts are turned into one row per count
    (X_long.csv), and the app offers to switch to it.
  - Clustering (option 6) and Plausible ranges (option 7)
    added, with checks against wrong ranges. The cluster
    column can be used in other options in the same
    session.
  - X.data + X.names files are joined automatically.
  - .study.json is only made for trial-style data.
  - Trial tables: all-visits table, CONSORT flow and
    blinding check added.
  - Word codebooks are read automatically.
  - Questions accept number, #number or name; Enter takes
    the default; 0 cancels.


------------------------------------------------------------
 IF SOMETHING GOES WRONG
------------------------------------------------------------

  - My file is not listed: check it is in
    input\data_analysis and is .csv or .xlsx.
  - All my data is in one column: the separator was not
    recognised. Save the file as .xlsx and try again.
  - A Minitab file is not listed: save it as .xlsx in
    Minitab first.
  - A column is almost all missing, but my file is full:
    look for a [RANGE] line when the file loads. A saved
    range is probably wrong. Fix it with option 7, or
    delete <data>.ranges.json.
  - Clustering used only a few rows ("Rows used"): leave
    out columns with many missing values and run it again.
  - Group names in the trial tables look swapped: correct
    them in <data>.study.json.
  - Still stuck: send a screenshot and the run.log from
    reports\data_analysis\<run_id>\ to your team lead.
    run.log contains no single rows of data.


============================================================
 TECHNICAL NOTES (for developers / support)
============================================================

Version: up to PR #179, main = c0c6a74, 2899 tests pass.

Change log:
  #160 codebook intake 3a488ef   #161 mixed fddb91c
  #162 safe codes 5dd5a96        #163 clean 4fc88ff
  #164 scores 85d7e16            #165 trial tables ccff185
  #166 study.json 1153c37        #167 Table 4 mixed model
                                      417c7f4
  #168 flow + blinding 0834d65   #169 .data+.names 46f9500
  #170 prompts 217fd8f           #171 no study.json for
                                      non-trial data ed15cb7
  #172 wording cb3b91a           #173 clustering + ranges
                                      abdf40b
  #174 polish 9a2cc25            #175 groups/range guards
                                      828bb2c
  #176 counts tables 0491a70     #177 counts -> _long.csv
                                      switch 0a49550
  #178 ;-separated CSV,          #179 8 = Possible causes
       menu #1 48c3bec                c0c6a74

Methods (user text above avoids these terms):
  Trial tables: ANCOVA per visit (Table 3), mixed model
  over visits (Table 4). Clustering: k-means, 10 random
  starts, fixed seed, z-scores, listwise deletion,
  optional 99th-percentile capping, k chosen by
  silhouette. Possible causes: ranked by group difference;
  score from ROC AUC.

Verified on real data:
  - Ankle trial: Table 3 matches reference (SEBT
    posterolateral wk26 +6.56, p 0.004).
  - WDBC: Comparison, Effect size.
  - SNS data: clustering + ranges. Cluster column
    confirmed: "#41 cluster_k2 added for this session",
    offered as group in Comparison.
  - Umbrella: chi-square 11.79, df 4, p 0.019.
  - Complaints data, option 8: top 3 = AGG8 blocking, AGG4
    blocking, UL PRB usage (all higher with complaints);
    ROC AUC 0.99 even with whole LCIDs held out.

Known issues / open items:
  - Saved ranges get no >50% warning at load. snsData:
    ranges.json age 20 to 23 set 24804 values to missing
    (age 99.6% missing) without a warning; clustering then
    used 110 of 30000 rows. Idea: same >50% warning at load
    as in option 7.
  - Clustering: no warning when "Rows used" is a small part
    of the table. Idea: warn below ~50% and name the column
    that removes most rows.
  - PR #175 option 7 checks still to paste (reversed range
    refused, >50% warning).
  - Correlation (option 3) not yet tested on iris.csv
    (expect petal length vs width r ~0.96).
  - Ankle trial arm labels assumed (Group_random_wk52
    1 = dextrose prolotherapy, 0 = control);
    arms_confirmed = false in .study.json.
  - Complaints AUC 0.99 suspicious: complaint rows timed to
    the minute, others on the hour; no complaint rows
    13-19 Nov. Ask supplier how complaint-row values were
    computed. D:\s53_complaints_check.py (SD by group, row
    vs whole-cell CV) not yet run.
  - Codebook .docx from another study is checked against
    every table ("matches no column - not used"); harmless
    but noisy.
  - [CODING] / [CLEAN] lines go to screen only, not to
    run.log.
  - matplotlib may print pyparsing warnings; harmless.

Ideas (not built):
  - Adjusted model (logistic/linear, odds ratios, adjust
    for load).
  - Option 8 "compare like with like" (same hours only).
  - "Screen all columns" by effect size.
  - Leave-out-columns in option 4.
============================================================

------------------------------------------------------------
 FULL TECHNICAL REFERENCE (below, unchanged)
------------------------------------------------------------
The app reads this part: section 4 "Honest limitations" is
copied into every report, and the code refers to sections
3.7 to 3.11. Do not rename or renumber these headings.

==============================================================================
 AI_kcMedicalResearch - Data analysis mode (statistics, no AI)
 How it works, and why it was built this way
==============================================================================

This file explains the logic of data analysis mode: what happens to a data
table from the moment it is chosen, which method is used at each step, and
why. It is not a user guide. To start a run: launcher menu 7, or main.py
--mode data_analysis. The code is in SOURCE_CODE/pipelines/data_analysis/
(cli.py = the steps and questions; table.py = reading the table, column
types, missing values; compare.py = the Comparison tests; effect.py = the
effect sizes; correlate.py = the correlation; forest.py = the random
forest; report.py = the report files).

Status: built (Session 53): B1 (file list), B2 (read one table, column
types, missing values), B3 (Comparison), B4 (Effect size), B5
(Correlation), B6 (Random forest) and B7 (report files).

Contents
  1. What this mode is, and what it is not
  2. Design principles
  3. The pipeline, step by step
       3.1 Choose the file
       3.2 Read the table
       3.3 Missing values
       3.4 Column types
       3.5 Notes on a column
       3.6 Run log
       3.7 Comparison
       3.8 Effect size
       3.9 Correlation
       3.10 Random forest
       3.11 Report files
  4. Honest limitations


------------------------------------------------------------------------------
1. What this mode is, and what it is not
------------------------------------------------------------------------------

Data analysis mode reads one table of data (one row per participant or
sample, one column per variable) and, step by step, will run standard
statistical tests on it. Every number is computed by Python: pandas and
scipy (scikit-learn for the random forest, B6). No AI model is called,
so the launcher asks no provider, model or time limit, and main.py runs no
cloud gate.

It is not a replacement for a statistician. It checks the data and runs the
tests chosen by fixed rules; the user decides whether a test fits the study
design.


------------------------------------------------------------------------------
2. Design principles
------------------------------------------------------------------------------

- No AI, local only. The data never leaves the machine.
- Every number from Python, never from a language model.
- The screen and run.log never show a single cell value. They show column
  names and counts; a comparison (B3) also shows group labels (only from
  columns with at most 10 groups) and summaries per group (n, mean, SD,
  median, IQR, counts and percentages). A group with fewer than 3 values
  shows only its n: "hidden (n < 3)" (B4), because the mean and SD of one
  or two values give the values away. Counts in a categorical table are
  still shown, and a median of an odd number of values is one real value,
  so check that labels and small groups do not identify anyone before
  sharing the output.
- Pinned versions: requirements.txt pins pandas, numpy, scipy, openpyxl
  and scikit-learn. CI installs exactly that file and runs every test on
  it; the development venv runs newer versions. Prebuilt
  wheels exist for Windows, macOS 11+ on Intel and macOS 12+ on Apple
  Silicon (Python 3.11), so no package is built from source.
- Show the decision: each column's type is printed with its reason.


------------------------------------------------------------------------------
3. The pipeline, step by step
------------------------------------------------------------------------------

3.1 Choose the file

list_inputs() lists the .csv and .xlsx files in input/data_analysis/. Other
files are named as skipped; an old .xls file gets the hint to save it as
.xlsx in Excel. Excel lock files (~$name.xlsx) and hidden files are ignored.
choose_file(): one data file is used without a question. With several, the
user types a number: Enter = 1, 0 = stop. A wrong number stops the job and
nothing is read.

3.2 Read the table

read_table() reads the first row as the column names.
- CSV: read as UTF-8; a byte order mark (Excel's CSV UTF-8) is accepted.
  Any other encoding stops with a message: in Excel use Save As > CSV UTF-8
  (Comma delimited). The program does not guess an encoding, because a wrong
  guess silently changes text such as Chinese labels.
- .xlsx: read with openpyxl. sheet_names() lists the sheets; with more than
  one, choose_sheet() asks for a number (Enter = 1).
- A file that cannot be read stops the job with the reason: the file name
  and the kind of error, never its content.

3.3 Missing values

A cell counts as missing when it is empty, when it holds only spaces
(clean_blanks()), or when it holds one of the words pandas treats as
missing, such as NA, N/A, NULL, NaN or #N/A. For each column the count and
the percentage are shown; rows_with_missing() counts the rows with at least
one missing cell. Missing values are reported, never filled in.

3.4 Column types

describe_column() gives each column one type, judged on the values that are
not missing:
- true/false values: categorical.
- dates: date. Dates are listed but not analysed.
- numbers, all whole, at most 10 distinct values: categorical. These are
  usually codes (0/1 for sex, 1-5 for a grade).
- other numbers: continuous.
- text: categorical.
- no values at all: empty.
The limit of 10 is CATEGORICAL_MAX_LEVELS in table.py. describe_table()
applies the rule to every column; report_lines() prints the table with each
column's type and the reason.

3.5 Notes on a column

Two notes point at likely data-entry problems, with counts only:
- A text column in which at least 80% of the values are numbers: "N of M
  values are not numbers". A lab column with entries such as <5 or n/a is
  read as text; fix those cells (or empty them) and it becomes continuous.
- A text column in which every value is different (more than 10 values): it
  may be an ID or name column, which is not analysed as a group.

3.6 Run log

After a file is chosen, everything printed is also saved in
reports/data_analysis/<run_id>/run.log (run_id = YYYYMMDD_HHMMSS). Like the
screen, it holds no single cell value.

3.7 Comparison

After the column table, the analysis menu asks: 1 = Comparison, Enter or
0 = stop. A comparison takes an outcome column and a group column, chosen
by their # in the column table; several comparisons can be run one after
another. The group column must be categorical with 2 to 10 groups, so an
ID or name column cannot be used as groups. Rows with the outcome or the
group missing are left out of that comparison, and the number left out is
printed. compare() picks the test by fixed rules.

Continuous outcome. check_normal() judges each group with the Shapiro-Wilk
test: p below 0.05 = does not look normal. A group with fewer than 3 values,
or with all values equal, counts as not normal (Shapiro-Wilk cannot judge
it). Every group needs at least 2 values.
- 2 groups, every group normal: Welch t test (no equal-variance
  assumption).
- 2 groups, any group not normal: Mann-Whitney U (two-sided).
- 3 or more groups, every group normal: one-way ANOVA.
- 3 or more groups, any group not normal: Kruskal-Wallis.
Each group's n, mean, SD, median and IQR (Q1 - Q3) are printed with its
Shapiro-Wilk result.

Categorical outcome (at most 10 values). The counts form a table of outcome
values by groups; each cell is printed as n (% of the group).
- 2 x 2 table with any expected count below 5: Fisher's exact test.
- otherwise: chi-square test; a 2 x 2 table uses the Yates continuity
  correction. If a larger table has expected counts below 5, the result
  carries a warning that the p value may not be reliable: Fisher's exact
  test for tables larger than 2 x 2 is not available in the pinned scipy
  (1.13.1).

The result gives the test, the reason it was chosen, the statistic, the
degrees of freedom where the test has them, and the p value; format_p()
prints p below 0.001 as "< 0.001".

3.8 Effect size

Menu choice 2 asks for the same two columns and runs the Comparison rules
first (effect() calls compare()), so the effect size always belongs to the
test that was picked. It prints the test, the rows used and the effect size;
the group table is not repeated. With two groups the first group in order
is the reference, and a positive value means the second group is higher.
- Welch t test: Hedges' g = difference in means / pooled SD, times the
  small-sample correction 1 - 3 / (4 (n1 + n2) - 9); 95% CI by the normal
  approximation.
- Mann-Whitney U: rank-biserial r = 1 - 2 U / (n1 n2), from -1 to 1.
- One-way ANOVA: eta-squared = between-group / total sum of squares.
- Kruskal-Wallis: epsilon-squared = H / (n - 1).
- 2 x 2 table (Fisher's exact or chi-square): the second outcome value in
  order is the outcome counted (1 for 0/1 codes). Odds ratio with the Woolf
  95% CI, and risk difference in percentage points with the Wald 95% CI. If
  any cell is 0, 0.5 is added to every cell for the odds ratio only; the
  risk difference uses the counts as they are.
- Larger table: Cramer's V, from the chi-square without continuity
  correction; 0 = no association, 1 = complete.
The formulas are written out in effect.py, not taken from scipy's
odds_ratio, which gives 0 and no upper limit when a cell is 0. They gave the
same numbers on scipy 1.17.1 and on the pinned 1.13.1 (s53_look6).

3.9 Correlation

Menu choice 3 asks for two columns by their # in the column table. Both
must be numeric: continuous, or whole-number codes (such as a 1-5 grade).
Text, true/false, date and empty columns are refused with the reason. Only
rows with both values present are used, and the number left out is printed;
at least 5 pairs are needed. A column with the same value in every pair is
refused, because there is nothing to correlate.
- Both columns continuous and both look normal (Shapiro-Wilk p >= 0.05,
  check_normal() as in 3.7): Pearson r.
- Otherwise (a column of codes, or a column that does not look normal):
  Spearman rho, which works on ranks.
The result gives the test, the reason it was chosen, the coefficient, its
95% CI and the p value. The CI uses the Fisher z transformation; for
Spearman rho the standard error is sqrt(1.06 / (n - 3)) (Fieller, Hartley
and Pearson), so that CI is approximate. When the coefficient is 1 or -1 no
CI is given. Only n and these summary numbers are shown: no scatter plot and
nothing per row. Pearson, Spearman and the CIs gave the same numbers on
scipy 1.17.1 and on the pinned 1.13.1 (s53_look7).

3.10 Random forest

Menu choice 4 asks for one outcome column; every other usable column is a
predictor. A categorical outcome (2 to 10 values, each with at least 5
rows) gets a random forest classifier; a continuous outcome gets a random
forest regressor. Both use 500 trees and the fixed random seed 0, so the
same table gives the same result.
Predictors, by column type (3.4):
- continuous: used as it is;
- whole-number codes: used as numbers (a 1-5 grade keeps its order);
- true/false: used as 0/1;
- text with at most 10 values: one 0/1 column per value ("ward = A");
- left out, with the reason printed: dates, empty columns, columns with the
  same value in every row, text with more than 10 values, and whole numbers
  that are all different (more than 10 values; likely an ID).
Rows with the outcome or any predictor missing are left out and the number
is printed; at least 30 rows must remain. Missing values are not filled in.
How good the model is: 5-fold cross-validation (stratified for a
categorical outcome). The model is trained on 4/5 of the rows and scored on
the other 1/5, five times; each score is the mean and SD over the 5 folds.
- classifier: accuracy, balanced accuracy (the mean of the accuracy within
  each outcome value), and ROC AUC when the outcome has 2 values (the
  second value in order is the one predicted). The share of the commonest
  value is printed too: a model that always guesses it gets that accuracy.
- regressor: R-squared (0 = no better than the mean) and RMSE, in the
  outcome's units.
Which predictors matter: permutation importance, measured on each fold's
held-out rows (scikit-learn permutation_importance, 10 shuffles) and
averaged over the folds: how much the score (accuracy, or R-squared) drops
when one predictor's values are shuffled. The 10 largest are printed with
their SD over the folds. A value near 0, or below 0, means the model did not
use that predictor. Permutation importance is used instead of the built-in
importance, which favours columns with many distinct values.
Only column names, scores and importances are shown: no prediction for any
row and no tree. scikit-learn 1.9.1 gave the same scores, importances and
order on the development venv (pandas 3, numpy 2, scipy 1.17) and on the CI
pins (s53_look8).

3.11 Report files

When the menu is closed (Enter or 0) and at least one analysis ran, the
run is written to output/data_analysis/<run_id>/ as report.md, report.html
and report.docx (report.py), and report.html opens in the browser (a local
file: no server, nothing is sent). The report holds the run id and time,
the file name (and sheet), the column table, every analysis of the run in
the order it ran with the same lines as the screen and run.log, and the
limitations, copied from section 4 of this readme when the report is
written. The analysis lines keep their columns: a code block in the .md,
<pre> in the .html and a fixed-width font (Consolas) in the .docx.
The same privacy rules as the screen apply: no single cell value, no row
of data, and a group with fewer than 3 values shows only its n. No folder
path is written (on Windows it shows the user name). Characters that a
Word file cannot hold (control characters in a column name) are left out
of all three files. If the .docx cannot be written, the .md and .html are
kept and the reason is printed. With no analysis run, no report is
written and the run ends with run.log only.


------------------------------------------------------------------------------
4. Honest limitations
------------------------------------------------------------------------------

- The type rule is a rule, not judgement. A 0-10 pain score has 11 distinct
  values and is treated as continuous; a numeric patient number is treated
  as continuous too. There is no manual override yet.
- Only the first row is read as column names; titles or merged cells above
  the header in Excel confuse the reading.
- One table per run. Paired tests are not in the first version.
- .xls (old Excel) and other formats are not read.
- A comparison follows the rules above, not the study design: it does not
  know about paired or repeated measurements, and it does not adjust p
  values for several comparisons.
- One-way ANOVA assumes equal variances in the groups; Welch's ANOVA is not
  offered.
- Shapiro-Wilk rarely flags small groups and flags small departures in
  large groups; the normality decision is a rule, not a judgement.
- Effect sizes come with no label such as small, medium or large; such
  cut points depend on the field. The CIs for Hedges' g and the risk
  difference are approximations and can be poor in small samples.
- A correlation measures a straight-line (Pearson) or a steadily rising or
  falling (Spearman) link only. It does not show cause, and one outlier
  can move Pearson r a lot; no scatter plot is drawn, so look at the data
  before trusting r.
- The random forest is exploratory. Cross-validation on one table is not
  external validation, importance does not show cause, and two related
  predictors share their importance (with one shuffled, the model still
  has the other). A text column gets one importance per value. The
  settings (500 trees, other scikit-learn defaults) are not tuned.
- The report repeats the screen lines: no chart and no table of the data,
  in English only. It is written only when at least one analysis ran.

==============================================================================
Session 53 (2026-12-01): codebook, cleaning, scores, Trial tables, study settings
(PRs #160-#166)
==============================================================================
What happens after a data file is read (all local, no AI, no cell value printed):
1. Codebook   [CODING]  A .docx/.md/.txt next to the data with entries like
   (Sex; 1=Female, 0=Male). A wk0_ entry also applies to wk16_/wk26_/wk52_.
   Text cells 'label (n)' such as '有 (1)' become the number n.
2. Cleaning   [CLEAN]   FAAM answer words -> score; several bracketed amounts
   -> their sum; ranges like 30-40 -> missing; numbers outside a column's codes
   -> missing; number text -> numbers. Your original file is never changed.
   Cleaned copy: output/data_analysis/cleaned/; change list (column, Case_id,
   old, new, rule): reports/data_analysis/cleaning/.
3. Scores     [SCORE]   CAIT total, FAAM ADL/Sport %, SEBT % leg length per
   visit, only when their item columns exist (added at the end of the table).
4. Study settings [STUDY] (PR #166) - see below.

Analysis menu: 1 Comparison, 2 Effect size, 3 Correlation, 4 Random forest,
5 Trial tables.

Comparison or Trial tables?
- Trial tables (5): randomised trial, 2 arms, a baseline visit. Main results:
  Table 1 baseline (SMD), Table 2 every outcome x follow-up (Welch raw and
  change, ANCOVA follow-up ~ group + baseline, 95% CI, Cohen's d), Table 3
  ANCOVA p < 0.05, NOT adjusted for multiple comparisons. Saved as
  trial_tables.xlsx / .md in output/data_analysis/<run_id>/.
- Comparison (1, then 2): any table, any categorical grouping (2+ groups),
  one outcome, no baseline adjustment. Use for side/subgroup questions,
  e.g. week-0 CAIT by sex.
Rule: groups from randomisation + reporting outcomes -> Trial tables;
anything else -> Comparison.

Study settings file (one per data file, next to it):
  input/data_analysis/<data file name>.study.json
Holds: group column, arm labels (first arm minus second arm = differences),
arms_confirmed, baseline visit prefix, follow-up prefixes, outcomes (column
name after the visit prefix + label), baseline variables.
- Missing file: built from a matching example
  (SOURCE_CODE/pipelines/data_analysis/examples/, e.g. the Ankle study) or
  detected from column names (group: 2-value column named group/arm/random/
  alloc/treat; visits: prefixes like wk0_, V1_, m6_, baseline_; outcomes:
  numeric columns present at baseline and a follow-up), then saved.
- The next run uses the file and asks nothing. Edit it in VS Code to correct
  it; a file that cannot be read is never overwritten (detected settings are
  used for that run).
- Ankle study: group Group_random_wk52, 1 = dextrose prolotherapy, 0 = control
  (ASSUMED; set "arms_confirmed": true once checked).

Column prompts accept the # or a column name / part of a name ('random' ->
#518). Enter at the group prompt picks the saved group column.

New data set, step by step:
1. Put the .xlsx/.csv (and its codebook, if any) in input/data_analysis/.
2. Run menu 7 (or --mode data_analysis); read the [STUDY] lines.
3. Open <data file>.study.json in VS Code; check group, arm labels, visits,
   outcomes; set arms_confirmed true; save.
4. Run again; choose 5 = Trial tables; Enter at the group prompt.
Not yet: mixed model across visits, binary outcomes (RD/RR/OR), per-protocol.

------------------------------------------------------------------------------
Session 53 cont. 40 (PR #167): mixed model = Table 4 of Trial tables
------------------------------------------------------------------------------
Trial tables (menu 5) now add Table 4: one mixed model per outcome using every
follow-up visit together:
  follow-up value ~ visit x group + baseline value, random intercept per patient
  (statsmodels MixedLM, REML, z-based 95% CI).
Shown per outcome: group difference at each follow-up visit, the average over
visits, and the group x visit p (does the difference change over time?).
Patients with some missing follow-up visits stay in (missing at random assumed);
ANCOVA (Table 2) uses only patients seen at that visit, so numbers differ a little.
Needs at least 2 follow-up visits; p values NOT adjusted for multiple comparisons.
Saved in trial_tables.xlsx (sheet Table4_mixed_model) and trial_tables.md.
ANCOVA or mixed model? Use the one named in the protocol / analysis plan as the
primary analysis and the other as a sensitivity analysis.
If statsmodels is missing, Table 4 says "not run"; the other tables still work.
Also in PR #167:
- Group prompts show the Enter default, e.g. [Enter = #518 Group_random_wk52].
- Hidden characters in column names (zero-width, non-breaking spaces) are removed
  when the file is read; the changed names are listed in a [STUDY] line.

------------------------------------------------------------------------------
Session 53 cont. 41 (PR #168): participant flow, blinding check, per-protocol
------------------------------------------------------------------------------
Trial tables (menu 5) now also show (and save as sheets Flow / Blinding):
- Participant flow (CONSORT): per arm randomised, withdrew, seen at each
  follow-up visit (any outcome recorded), withdrew but has some follow-up data.
- Blinding check: per arm how many guessed their own arm and the Bang blinding
  index (0 = like random guessing, 1 = all guessed their own arm), 95% CI.
- Per-protocol sensitivity: OFF by default. Set "per_protocol": {"enabled": true}
  in the .study.json file to add the ANCOVA results without the excluded patients.
Settings (added automatically to an existing .study.json; existing entries are
never changed; all marked confirmed: false until you check them):
  "withdraw": {"column", "value"}   e.g. Withdraw = 1
  "blinding_guess": {"column"}      patient's guess of their arm, coded like the group
  "per_protocol": {"enabled", "exclude_column", "exclude_value"}
Ankle study (from counts only): Withdraw = 1 for 6 patients (4 in group 1, 2 in
group 0); 5 of 6 have no follow-up data, so per-protocol changes almost nothing.
Group_Participants_wk52 agrees with Group_random_wk52 for 63 of 109 (58%): most
likely the patient's guess (blinding check), NOT the treatment received - to be
confirmed by the study team. Do not use it to exclude patients.
Column table: names with Chinese characters (e.g. 注射日期wk0_injdate) line up.

Session 53 (PR #169) - data file + description file pairs
- Some data sets come as two files: a table with no header row (for example wdbc.data)
  and a text file that describes the columns (wdbc.names, UCI style "Attribute information").
- Put both in input/data_analysis/. When the file list is made, the pipeline reads the table
  with the column names and value codes from the description (for example diagnosis
  M = Malignant, B = Benign), leaves out an ID column (a different value in every row) and
  writes <name>_with_names.csv in the same folder. Choose that file in the list.
- The two original files are never changed; the .csv is made again when either file changes.
- Accepted: <name>.data / .dat / .txt (or .data.txt) with <name>.names (or .names.txt);
  comma, tab or space separated; ? = missing. [PAIR] lines on screen say what was done.
- If the description has no column list, columns are named col1, col2, ... and a [PAIR] line says so.
- Trial tables (option 5) settings: <data file name>.study.json is made automatically when the data file is loaded (PR #170: only if a group column
  or visit columns are found). Open it in VS Code to check group column,
  arm labels (set arms_confirmed to true when confirmed), visits, outcomes and baseline variables.
  Option 5 only fits a two-arm trial: one row per patient, the same measure at each visit in
  columns with a visit prefix (wk0_..., wk16_...). WDBC is not a trial: use options 1-4.

Session 53 (PR #170) - easier column prompts; settings file only for trial-like data
- Comparison and Effect size: the outcome prompt shows an example measurement
  (e.g. "#2 radius_mean"); the group prompt offers the group column when there is only one
  ([Enter = #1 diagnosis]). Column prompts accept the # or the column name.
- If you type a category column (for example diagnosis) as the outcome, the app asks whether you
  meant it as the group (Enter = yes, then type the measurement; n = keep it as the outcome).
- A measurement typed as the group is refused at once and the prompt is asked again.
- Random forest, Correlation and Trial tables prompts are unchanged.
- Study settings file (<data file name>.study.json): made automatically by the app when a data file
  is loaded, only if a group column or visit columns (wk0_, wk16_, ...) are found in the column
  names; nothing is written for data like WDBC. You never have to create it: open it in VS Code to
  check and correct the group column, arm labels (arms_confirmed = true when confirmed), visits,
  outcomes and baseline variables. A settings file the app cannot read is never overwritten.

Session 53 (PR #171) - settings file only for trial-like data
- <data file name>.study.json is made automatically when a data file is loaded, but now only when
  a group column or visit columns (wk0_, wk16_, ...) are found in the column names, or the settings
  come from an example file. For data like WDBC the screen says "no settings file saved".
- You never have to create the file yourself; open it in VS Code to check and correct it.
- An existing settings file is still read and kept as before.

Session 53 (PR #172) - clearer folder list and prompts
- File and sheet prompts show which numbers you can type (any number in the list; Enter = 1; 0 = stop).
- Files that are not tables but are used automatically are listed under 'Also in the folder':
  <data>.study.json = settings for that data file; .docx = codebook; <name>.data + <name>.names =
  combined into <name>_with_names.csv. 'Skipped' now lists only files that are really not read
  (for example .xls: save it as .xlsx).
- Data with no group column or visit columns (like WDBC): one [STUDY] line, 'no settings file saved'.

Session 53 (PR #173) - clustering and plausible ranges (menu options 6 and 7)
- 6 = Clustering: k-means on the number columns you choose (#, names or ranges like 5-40;
  Enter = all number columns), standardised to z-scores (0 = average, +1 = one SD above).
  k: type 2-10, or Enter to try k = 2 to 8 with a silhouette score and a suggested k.
  Shows cluster sizes, what stands out in each cluster, a table of mean z-scores, and the clusters
  described by other columns (for example gender as %, age as mean/median). Each row's cluster is
  added as column cluster_k<k> for this session only: use it as the group in Comparison.
  Rows with a missing value in the chosen columns are left out. Fixed seed, so results repeat.
- 7 = Plausible ranges: type a column and its lowest / highest plausible value (for example age 13
  and 20). Values outside become missing (the app shows how many and asks first). Saved by the app
  in <data file name>.ranges.json next to the data file and applied every time that file is loaded
  ([RANGE] lines). Both limits Enter = remove the range. The data file itself is never changed.
- Results of options 6 and 7 are added to the report (after the other analyses of the run).

Session 53 (PR #174) - quieter codebook line, safer clustering, one-line ranges
- A codebook (.docx) that matches no column of the loaded table now gives one line:
  "[CODING] <file>: matches no column of this table - not used". The Ankle data is unchanged.
- Clustering asks "Cap extreme values first?" (Enter = yes): each column is limited to its 99th
  percentile (rare values: the next value above the most common one) so a few extreme rows cannot
  get a cluster of their own. The data is not changed.
- A cluster under 1% of the rows gets a warning; a cluster with fewer than 3 rows is left out of
  the cluster_k<k> column (those rows are missing there), so Comparison never gets a group of 1.
- Plausible ranges (option 7) can be typed on one line: age, 13, 20 (age, , 20 = no lower limit).

Session 53 (PR #175) - safer plausible ranges, better group prompt
- Option 7: a range typed with the lowest value higher than the highest (e.g. age, 23, 20) is refused
  (it used to be swapped). A range that would set more than half of a column's values to missing
  shows a WARNING and needs y to apply (Enter = no).
- Comparison / Effect size group prompt: the column lists are made again at every prompt, so a column
  made in the session (cluster_k<k> from Clustering) is offered as [Enter = #n cluster_k<k>].
  Suggestions list cluster columns first, then text columns, then small whole-number counts.
- Enter at the group prompt with no default asks again (0 = cancel).

Session 53 (PR #176) - Minitab files and tables of counts
- REMINDER: the app cannot read Minitab files (.mwx, .mtw). In Minitab use File > Save Worksheet As >
  Excel (*.xlsx) and put the .xlsx in input/data_analysis/. The folder list gives this hint for .mwx/.mtw files.
- An .xlsx saved from Minitab is NOT handled correctly unless one of these is true:
  a) it has one row per observation (e.g. one row per handle, columns Machine and Shift): use it directly;
  b) it is a simple table of counts (e.g. UmbrellaHandles: machines x shifts, each cell = number of
     handles). The app writes <name>_long.csv (one row per item) when the file list is made; choose that
     file. Conditions: data on the first sheet; first column = row labels, all different; at least 2 other
     columns; every cell a whole number 0 or more, no blank cells; at most 30 rows and 30 count columns;
     on average at least 5 per cell. A Total row or column is left out.
- Anything else (several label columns, percentages, blank cells, two tables on one sheet, data not on
  the first sheet) is not handled: rearrange it in Excel first.
- Choosing the counts table itself prints a [COUNTS] REMINDER that Comparison / chi-square on it is not valid.
- If a small table is wrongly taken for a table of counts, ignore its _long.csv and delete it.
- Column prompts accept '#2' as well as '2'. 0 at a column prompt = cancel (back to the menu).

== Tables of counts: choosing the _long.csv file (Session 53, PR #177) ==
A table of counts (for example a Minitab worksheet saved as .xlsx: one row per machine,
one column per shift, each cell a count) cannot be used directly for Comparison, Effect
size or chi-square. Since PR #176 the app writes <name>_long.csv (one row per observation)
next to it BEFORE the file list is shown, so both files are in the list of the same run.
PR #177:
- under the file list: "[COUNTS] 3. UmbrellaHandles.xlsx is a table of counts - for
  Comparison / Effect size / chi-square choose 4. UmbrellaHandles_long.csv"
- if you choose the counts table anyway the app asks
  "Use UmbrellaHandles_long.csv instead ...? (Enter = yes, n = keep the counts table)".
  Enter switches to the _long.csv file at once - no need to restart the app.
- if you answer n, the app reminds you: type 0 at the analysis menu to stop, run the app
  again and choose the _long.csv file (its number is shown).
Your files are never changed. Minitab .mwx/.mtw must still be saved as .xlsx in Minitab.

== Quick guide (Session 53, up to PR #178) ==
Which option for which question
  1 Comparison     one measurement (or category) across the groups of a category column;
                   the test is chosen for you (t-test / ANOVA / Mann-Whitney / Kruskal-Wallis /
                   chi-square). Example: area_worst by diagnosis (WDBC); Machine by Shift (umbrella).
  2 Effect size    how big the difference from Comparison is (Cohen's d, rank-biserial r, Cramer's V).
  3 Correlation    do two measurements move together (Pearson r / Spearman rho, 95% CI).
                   It is not cause and effect. Example: uplink vs downlink load (complaints data).
  4 Random forest  which columns predict one outcome. Every other usable column is a predictor:
                   an ID / row-number column that follows the outcome order looks like a perfect
                   predictor - if it tops the importance list, it is a leak, not a finding.
  5 Trial tables   randomised trial with visit columns (wk0, wk16 ...): baseline table, ANCOVA,
                   mixed model, participant flow, blinding. Settings in <data>.study.json.
  6 Clustering     groups of similar rows (k-means on z-scores, optional capping of extremes).
  7 Plausible ranges  impossible values set to missing; saved in <data>.ranges.json.
Files in input/data_analysis
  Tables: .csv and .xlsx. Since PR #178 a .csv may use ; or tab or | between values (the app
  prints "[CSV] values separated by ';'") and spaces around column names are removed.
  Used automatically: <data>.study.json (made by the app when group/visit columns are found),
  a .docx codebook, <name>.data + <name>.names, <data>.ranges.json, and a table of counts
  gets <name>_long.csv (choose that one). Minitab .mwx/.mtw: save as .xlsx in Minitab first.
Prompts
  Analysis menu: the number (1-7); '#1' also works. Column prompts: number, #number or name;
  Enter = the default in [brackets]; 0 = cancel. Your data files are never changed.

== 8 = Possible causes (Session 53, PR #179) ==
For users who just want the answer to "what goes with this result?".
  1. Choose the data file (the original file is fine - e.g. a ;-separated CSV).
  2. Type 8.
  3. Outcome: the result you want to explain (yes/no such as NumComplains, a category such as
     diagnosis, or a measurement such as Radio_Bearer_Drop_Ratio_AVG).
  4. Press Enter to the questions:
     - columns left out: ID, date/time, code columns (they can give the answer away) and
       columns with one value;
     - yes/no outcome with days that have only one answer (e.g. no complaints recorded
       13-19 Nov): use only days that have both answers;
     - a code that repeats (e.g. the cell LCID): keep whole codes out of training, so the score
       is honest (the model cannot just recognise the same cell).
  5. Result: "Top 3 possible causes of <outcome>", each "higher/lower when ...", and
     "How well these predict <outcome>: good / fair / weak / no better than guessing".
These go together with the outcome; they are not proven causes. Check them with someone who
knows the system. Random forest (option 4) shows the full list with importances.
