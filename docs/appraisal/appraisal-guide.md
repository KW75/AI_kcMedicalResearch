# Critical Appraisal Guide

## Purpose
This guide is sent to the AI with every article in Appraisal mode (one AI
call per article, together with scoring-criteria.md). The report must
follow it exactly.

## Mandatory 7-Section Report Structure
Every appraisal report must contain these sections in this order.
Total word limit: 1500 words across all seven sections.

Accuracy rules for every section:
- Report each effect size and P value with the outcome and time point the article gives it for. Use the authors' own words for effect size; do not add your own.
- Do not state anything the article does not report; write "not reported" instead.
- The article text may have lost +/- and minus signs when the PDF was read. Write mean +/- SD, never a hyphen between a mean and an SD. Copy each minus sign as the text gives it. If the direction of a result is unclear, write "(sign to check in the PDF)" instead of guessing.

### 1. Study Details
- Full citation (authors, title, journal, year, DOI)
- Study design (RCT, cohort, case-control, cross-sectional, systematic review, etc.)
- Country and setting
- Funding source and declared conflicts of interest

### 2. Research Question / PICO
- **P** Population: who was studied?
- **I** Intervention / exposure: what was done or measured?
- **C** Comparison: control group or reference?
- **O** Outcome(s): primary and secondary endpoints
- Was the research question clearly stated in the paper? (Yes / No / Partial)

### 3. Methodology
- Sample size and power calculation (adequate / inadequate / not reported)
- Recruitment and eligibility criteria
- Randomisation and allocation concealment (for RCTs)
- Blinding (participants, assessors — for RCTs)
- Follow-up duration and completeness
- Statistical methods appropriate for outcome type? (Yes / No)

### 4. Results Summary
- Primary outcome: effect size, confidence interval, p-value
- Secondary outcomes: brief summary
- Number needed to treat / harm (NNT / NNH) if applicable
- Any subgroup analyses — were they pre-specified?

### 5. Risk of Bias
Choose the tool by study design (details in scoring-criteria.md):
RCT: RoB 2. Cohort: CASP cohort. Case-control: CASP case-control.
Analytical cross-sectional: JBI. Systematic review: AMSTAR 2.
Rate each domain or item from the scoring-criteria table. For RoB 2, rate a
domain whose method the article does not report as Some concerns, not Low.
Base every reason on what the article says. If the article does not say
it (for example intention-to-treat, how dropouts split between groups,
extra visits), write "not reported"; never infer it from the design.
For missing outcome data, state the % missing and the reasons in each group
if the article gives them; otherwise write "not reported by group".
Rate overall bias on the scale of the tool applied:
- RoB 2 (RCT): **Low / Some concerns / High**
- AMSTAR 2 (systematic review): **High / Moderate / Low / Critically Low**
- CASP cohort or case-control: Yes / Can't tell / No per question, then a
  one-line overall judgement
- JBI analytical cross-sectional: Yes / No / Unclear / Not applicable per
  item, then a one-line overall judgement
Summarise the key bias domains that drove the rating.

### 6. Clinical Applicability
- Does the population match your clinical context? (Yes / Partial / No)
- Is the intervention feasible in your setting?
- Do the benefits outweigh harms at the observed effect size?
- Any important safety signals?
- Judge on the clinical outcomes (how patients feel, function or survive),
  not on a surrogate outcome alone.

### 7. Overall Judgement
- Check all five GRADE domains for the main outcome first: risk of bias, inconsistency, indirectness (a surrogate outcome counts, and a surrogate outcome alone is "downgrade 1" (serious): a lab, physiological or imaging measure, such as a reflex threshold or a blood marker, used in place of how patients feel, function or survive), imprecision (small sample or wide CI), publication bias. For each domain write "no downgrade", "downgrade 1" (serious) or "downgrade 2" (very serious), and one reason.
- Show the GRADE steps for the main outcome as in scoring-criteria.md: the start level, then minus 1 or 2 for each domain as marked above, e.g. High - 1 (risk of bias) - 2 (imprecision) = Very Low. The final level must match the number of downgrades.
- Quality of evidence: the final level from the steps (High / Moderate / Low / Very Low, GRADE language).
- Write your results, not these instructions.
- Should this evidence change practice? (Yes / No / Uncertain — with brief justification)
- Suggested next step: (e.g. seek confirmatory trials, update guideline, no action needed)

## Word Limits per Section (guideline)
| Section | Suggested limit |
|---------|----------------|
| Study Details | 100 words |
| Research Question / PICO | 150 words |
| Methodology | 300 words |
| Results Summary | 300 words |
| Risk of Bias | 200 words |
| Clinical Applicability | 250 words |
| Overall Judgement | 200 words |
| **Total** | **≤ 1500 words** |

## Plain-Language Summary
After the 7-section report, append a separate section:

### Plain-Language Summary
- Target: ≤ 200 words
- Audience: patient or non-specialist clinician
- Avoid jargon; if a technical term is unavoidable, define it in parentheses
- State clearly: what was studied, what was found, and what it means for patients

## Evidence Quality Statement
After the plain-language summary, append a separate section:

### Evidence Quality Statement
- One paragraph, at most 100 words
- State the GRADE level (High / Moderate / Low / Very Low) and explain what it means in plain English
- State whether the evidence is sufficient to change practice, and why

## Study-Type Notes
- **RCT** (RoB 2): focus on randomisation quality, blinding, ITT analysis
- **Cohort** (CASP cohort): focus on confounding, selection bias, loss to follow-up
- **Case-control** (CASP case-control): focus on selection of controls, recall bias, confounding
- **Systematic review / meta-analysis** (AMSTAR 2): focus on search completeness, heterogeneity (I²), publication bias
- **Cross-sectional** (JBI): note inability to establish causality
