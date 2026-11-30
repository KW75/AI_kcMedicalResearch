# Database Search Guide

This document is given to the Searcher AI only. It lists the databases to
search, Boolean conventions, and syntax rules for each platform.

---

## Standard SR databases - search all of the following

| Database | Platform | Coverage |
|---|---|---|
| PubMed / MEDLINE | pubmed.ncbi.nlm.nih.gov | Biomedical and life sciences |
| Cochrane Central Register of Controlled Trials (CENTRAL) | cochranelibrary.com | Reports of trials |
| Embase | embase.com | Pharmacological and biomedical |
| CINAHL | ebsco.com | Nursing and allied health |
| PsycINFO | apa.org/psycinfo | Psychology and mental health |
| Scopus | scopus.com | Multidisciplinary |
| Web of Science | webofscience.com | Multidisciplinary |

---

## Search strategy construction rules

### Boolean operators
- Use AND to combine PICO elements
- Use OR to combine synonyms within each PICO element
- Use NOT sparingly and only when clearly necessary

### Controlled vocabulary
- PubMed / MEDLINE: MeSH terms
- Embase: Emtree terms
- CINAHL: CINAHL Subject Headings
- PsycINFO: APA Thesaurus terms
- CENTRAL: MeSH terms
- Scopus and Web of Science have no controlled vocabulary: use free text in
  title, abstract and keyword fields
- Pair each controlled term with free-text synonyms to maximise recall

### Truncation
- Use * for truncation on all seven platforms (e.g. random* finds
  randomised, randomized, randomisation, randomization)

### RCT filter
- PubMed / MEDLINE: Cochrane Highly Sensitive Search Strategy for
  identifying randomized trials (sensitivity-maximizing version)
- Embase: a published, validated RCT filter; name the filter used
- CENTRAL: no filter; it already holds reports of trials
- CINAHL and PsycINFO: published filters exist but are less well
  validated; name the filter used, or write "no validated filter"
- Scopus and Web of Science: no standard validated RCT filter; write "no
  validated filter" and name any simple design terms added

### Limits
- Study design: RCTs, through the filters above (CENTRAL by its content)
- Language: no restriction. Cochrane guidance advises against language
  limits; add one only if the user asks, and state it
- Date range: no restriction unless the user asks; state any limit

---

## Search strategy output format

Present each database as a block with the exact search string as it should
be entered in that platform, the RCT filter used (or none, with the reason)
and any limit.
