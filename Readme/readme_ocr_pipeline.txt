OCR PIPELINE - HOW A READING IS MADE TRUSTWORTHY
================================================
Overview for readers. How to run the pipeline: Readme/flashcard-help.html.


1. What the OCR pipeline is for

The OCR pipeline turns documents into plain text that can be searched,
quoted and reused: PDFs, page images (photos, scans, screenshots), .txt
and .docx files, and .eml e-mail receipts. Each file becomes a text
record. With one file the job also writes a short SUMMARY. With several
files you choose:
  - Papers: each file is its own paper, with its own record and SUMMARY.
  - Synopsis: one record per file plus one SYNOPSIS summarising all
    papers in the input folder.
  - Finance: invoices and receipts become one finance table with
    subtotals and a total in the local currency (section 8).
  - Medication: all files become one drug list, with drug information
    and an interaction check if there are 2 or more drugs (section 9).

The aim is a faithful copy of what is printed, not an interpretation. The
main risk with AI reading is a confident error: a number, sign or word
that looks right but is not on the page. The pipeline is built so that,
where it cannot be sure, it leaves a visible gap rather than a guess.


2. The guiding rule: use the AI as little as possible

The AI reads a page only where ordinary text extraction cannot. Each page
takes the safest route that works:

  Route A - clean text layer. Most PDFs made on a computer carry their
  text. It is copied directly. No AI is involved, so nothing can be
  invented.

  Route B - broken font. Some PDFs (often journal articles) store symbols
  such as +/-, <, >, = or the minus sign in fonts that do not convert to
  text. Letters and digits come through; each lost symbol is marked [?].
  The AI sees the page image and is asked to fill only the [?] marks.

  Route C - no text layer. Scans, photos and screenshots have no text to
  copy. The AI reads the whole page from the image.

.txt and .docx files are taken as text (Route A), and so are .eml e-mail
receipts (see section 8; PDF and image attachments are read as pages).
Old .doc files are refused; save them as .docx first.


3. Checks on Route B (broken-font PDFs)

Route B has the strongest protection, because the text layer is a fixed
reference that the AI's answer can be compared with.

3.1 Fill the gaps, nothing else
  Only lines that contain [?] go to the AI, a few at a time, together
  with the page image. Every other line is kept exactly as extracted.

3.2 Letters and digits must not change
  The AI's answer is compared with the original line. If a letter or
  digit differs, or the answer belongs to another line, the fill is
  refused and the [?] stays. A dash in a [?] position is read as a
  minus sign.

3.3 Fills must fit the hidden font codes
  Each lost symbol carries a hidden font code. A fill that does not fit
  those codes (for example one code turned into two different symbols)
  is refused.

3.4 Document-wide vote
  After all pages are read, fills are counted per font code across the
  whole document. When at least two fills agree, and they make up at
  least 80% of the fills for that code, that symbol is used for every [?]
  with that code. A symbol seen only once stays where it was read but is
  not copied elsewhere. Fills that disagree with the agreed symbol go
  back to [?].

3.5 What these checks cannot catch
  They prove that no letter or digit was changed. They cannot prove that
  a filled symbol is the right one. In an earlier test a small model
  filled "+/-" as "=" ("mean = SD") again and again, and the vote
  accepted it: a consistent error looks like agreement. Agreement is not
  proof. This is the main reason the default model was changed
  (section 5).


4. Route C (scans, photos, screenshots)

There is no text layer to compare with, so the checks in section 3 do not
apply. The result is only as good as the AI's reading. Known habits of
the current model:
  - It may guess text that is covered, cut off or blurred instead of
    marking it [?]. In a test, a label partly hidden by a hand was read
    two different ways on two pages of the same run.
  - It can drop small print, such as a note printed under a number.
  - A summary may place table values under the wrong column even when
    the full text has them right.
Treat Route C text as a draft to be checked, especially numbers, signs,
table headers and anything near a fold, finger, stamp or blur.

Route C is also the only route that reads a table's layout. Routes A and
B keep the PDF's text layer, where table columns are flattened into plain
text, and the writing and appraisal pipelines read PDFs the same way. For
a table whose numbers matter, take a screenshot of it, run it through
menu 8, use the record next to the paper and check its numbers against
the PDF.


5. Which AI model reads the pages

The pipeline runs locally (Ollama) by default, so documents stay on this
computer. The default vision model is qwen3-vl:30b-a3b-instruct, the same
model the SR pipeline uses. It is large (about 20 GB) and slow on a
computer without a suitable graphics card.

Why this model: in a side-by-side test (Session 48) on a broken-font
journal article and three images (two tables and a ranked list):
  - gemma4:e4b left most [?] marks unfilled (the fills it made were
    right), lost table headers so numbers were no longer tied to their
    column, and misread values (58.2 and 58 for 58.6 and 58.4).
  - qwen3-vl filled every [?] in the article correctly (+/-, minus
    signs, a table header) and read every hand-checked value right.

If qwen3-vl is not installed, the pipeline warns and uses a smaller
vision model (normally gemma4:e4b). Its results need more checking.

Cloud models (Qwen, OpenAI) can be used instead, but only after a warning
that page images and document text will leave this computer, and only
with your consent.


6. Reading the output

  - [?] means "this symbol could not be filled safely". It is an honest
    gap, not a fault. Look it up on the original page.
  - A WARNING line means a fill was refused or a check failed; the [?]
    was kept.
  - Each record names the model that read the pages.
  - The full text is the result. The summary or synopsis is an AI-written
    overview for orientation only: never take numbers from it.
  - Route A text has no invented content. Route B text is safe for
    letters and digits; check filled symbols where they matter (+/-, <,
    >, minus). Route C text must be checked against the original wherever
    a value matters.


7. Responsibility

The OCR pipeline reduces reading errors; it does not remove them. Before
a value from an OCR record is used in a review, a report or a
calculation, check it against the original page. This matters most for
numbers, signs, units and table layout.


8. Finance (option 3, several files)

With two or more files in input/ocr/, option 3 reads invoices and receipts
into one finance table: date, particulars (the invoice header), category,
currency, amount, exchange rate, amount in the local currency, a subtotal
per category and the total. It is written as <header>_FINANCE.csv, .html,
.docx and .pdf in output/ocr/, each with an "Exchange rates used" table
that lists only the currencies the invoices use. The OCR text of each
invoice and the AI's reply are kept in reports/ocr/<header>/ (one
<file>_OCR.txt per invoice) for checking.

How to run it:
  1. Put the invoices in input/ocr/ (PDF, images, .docx, .txt or .eml
     e-mail receipts). Move other files out: every file there is read as
     an invoice.
  2. Launcher menu 8 (OCR), then 3 Finance. Type a name for the run (the
     header of the output files) and choose the vision model.
  3. Each invoice is read ([1/N], [2/N] ...).
  4. The default exchange rates of only the currencies used are listed
     with the date each was set, or "no rate". To override the default
     rate for this run only, key in the currency and new rate (e.g. USD
     7.79) after the ":" at the end of the line and press Enter; repeat
     for other currencies as needed. Pressing Enter on an empty line uses
     the default rate. A rate typed here is not saved: change the
     defaults in launcher 10 Setup -> 5 Set default exchange rate. Nothing
     is written before this step; Ctrl+C here writes no table.
  5. CHECK lines name every row that needs a look, then the total.

Exchange rates
  - Default rates come only from docs/OCR/default_exchange_rates.txt
    (kept out of git, so each user keeps their own; skipped by
    check_no_bom, as Notepad may save it with a BOM).
  - Set them in launcher 10 Setup -> 5 Set default exchange rate. The
    screen shows the local currency (the currency of the totals) and the
    rate of each major currency - USD, EUR, GBP, JPY, CNY, HKD, AUD, CAD,
    CHF and SGD, leaving out the local one - as the local currency for
    1 unit, with the date each was set. 1 asks the major currencies one
    by one (Enter keeps a rate, "-" removes it), 2 adds or changes any
    other 3-letter code, 3 changes the local currency (this clears the
    saved rates, so it asks first).
  - The file can also be edited by hand: "local,HKD" or "Local Currency:
    HKD" names the local currency; one rate per line, e.g.
    "USD,7.80,2026-11-26" (the date is optional), "USD 7.80" or
    "* 1 USD = 7.80 HKD" (an approximately-equal sign also works). Lines
    starting with # are ignored.
  - If the file is missing, the rates in the old
    reference/ocr_finance/Reference_exchange_rates.txt (or an old
    input/ocr/finance_rates.csv) are copied once; otherwise a template is
    written. The old files are not read again.
  - A rate typed at the Finance prompt is used for this run only, shown
    as "(this run only)" in the "Exchange rates used" table, and never
    saved.
  - Rates are never guessed and never looked up online. An invoice whose
    currency still has no rate is shown but kept out of the total.

Email receipts (.eml)
  - .eml receipts are read as text: the email date, sender, subject and
    body. An HTML body is turned into text (non-breaking spaces become
    plain spaces, so "HK$ 2.00" is found). PDF and image attachments
    become extra pages.
  - A .txt file that starts with email headers (e.g. receipt.eml.txt) is
    read the same way. .eml files work in Papers and Synopsis too.

Checks and totals
  - The AI returns the fields of each invoice as JSON; it does no
    arithmetic. The program converts and adds up with exact decimals,
    rounded half up to 2 places.
  - A row is shown but marked "not in total" when the amount is not found
    in the invoice text, there is no amount or currency, the currency has
    no rate, the AI reply was not JSON, or the file could not be read.
  - A date that is not a real calendar date (e.g. month 37, as in some
    Apple receipts) gets a CHECK note with the email's own date; the row
    stays in the total.
  - Categories: Travel, Accommodation, Meals, Conference/registration,
    Equipment, Software/subscriptions, Publication fees, Utilities,
    Telecommunications, Maintenance, Cleaning, Miscellaneous,
    Entertainments, Insurance, Transportation, Parking Fees, Petrol,
    Car_maintenance, Other. A category
    outside this list becomes Other, with a note.
  - The CSV has plain numbers (no thousands separators) and is UTF-8
    without a BOM; if Excel shows Chinese text wrongly, open it with
    Data > From Text/CSV and choose UTF-8.
  - Check every row against its invoice before using the totals: the AI
    can pick the wrong printed amount (for example a subtotal before tax),
    and that passes the "amount found in the text" check.


9. Medication (option 4, one or more files)

Prescriptions, drug charts, discharge letters or labels in input/ocr/ (PDF,
images, .docx, .txt, .eml; old .doc refused - save as .docx) become ONE
combined drug list. Several files are merged: a drug in two files appears
once, with both file names.

How to run it:
  1. Put the files in input/ocr/. Every file there is read.
  2. Launcher menu 8 (OCR), then 4 Medication. Type a name for the run and
     choose the vision model.
  3. Each file is read ([1/N] ...) and its drugs listed.
  4. The combined list is shown. Enter = use it; type numbers to leave
     drugs out (e.g. 2 5 or 2,5); Ctrl+C = nothing written. A CHECK note means
     the drug name was not found in the document text.
  5. For each drug: pharmaceutical (brand) name, generic name, dosage and
     indication, route of metabolism, special precautions, use in sports,
     use in pregnancy - at most 5 bullets each (longer answers are cut,
     with a CHECK note).
  6. With 2 or more drugs, EVERY pair is checked for interactions, in
     AI calls of at most 4 drugs (10 drugs = 10 calls; slow on CPU).
     Duplicate therapy (e.g. two statins) is asked for too. Pairs the
     AI did not answer are listed as NOT checked. If two calls disagree,
     the most severe answer is shown with a CHECK note.

Output: output/ocr/<header>_MEDICATION.md, .html, .docx and .pdf.
Process record: reports/ocr/<header>/ - the OCR text and AI drug list of
each file (<file>_OCR.txt), every AI reply, medication_list.json and
run_log.txt.

Limits: the drug information and interactions come from the AI's general
knowledge, not from the documents. They can be wrong or out of date (the
WADA Prohibited List changes every January). "No interactions listed" does
not mean the combination is safe. Check against the product information, a
current formulary and a pharmacist before clinical use. Medication lists are
patient data: use local Ollama unless consent for cloud is documented.
