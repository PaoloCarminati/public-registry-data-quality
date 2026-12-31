# Data quality assessment of Italy's public administration registry

## Context and questions

[IndicePA](https://indicepa.gov.it) is the official register of Italian public bodies and public service operators. Citizens, companies and other administrations use it to find the right office and its official digital address, so reliable data matters.

This project applies a small **data governance** process to its 23,782 entities:

1. Is the data complete, valid, unique, consistent and up to date?
2. What should be fixed first, and by whom?

## Key findings

**The structure is solid, and more frequent updates are the main opportunity.** Codes and formats are almost perfect, while 74% of the records were last updated or verified more than six months ago.

- **Well structured:** 6 rules out of 12 meet their target, and 5 of them find no problem at all.
- **Room to improve on updates:** 17,579 records are older than six months, and 40% are more than two years old.
- **Few but important:** 54 entities have a primary address that is not a certified email (PEC), the channel for legal communications.

![Data quality scorecard](images/scorecard.png)

![Age of the records](images/record_age.png)

## What to fix first

| Priority | Problem | Severity | Records | Proposed owner |
|---|---|---|---|---|
| 1 | Not updated or verified in the last 6 months | High | 17,579 | Entity |
| 2 | Primary email shared with another entity | High | 62 | Registry manager |
| 3 | Primary email is not a certified address | High | 54 | Entity |
| 4 | Missing tax code | High | 1 | Entity |
| 5 | Missing website | Medium | 837 | Entity |
| 6 | State school without a school code | Medium | 131 | Registry manager |

Some shared addresses may be intended, so they need a check rather than an automatic correction.

## How the rules work

The 12 rules are in [`rules/rule_catalogue.csv`](rules/rule_catalogue.csv), separate from the code. Each one has a quality dimension, a severity, a proposed owner, a proposed action and the SQL condition that finds the problem. People who do not program can read and discuss them.

| Dimension | Rules | What they check |
|---|---|---|
| Completeness | C1, C2, C3 | Required information is present |
| Validity | V1, V2, V3 | Values have the correct form |
| Uniqueness | U1, U2 | No unexpected duplicates |
| Consistency | K1, K2, K3 | Values agree with each other and with official lists |
| Timeliness | T1 | The record is recent |

The six-month limit comes from the Italian Digital Administration Code (art. 6-ter, paragraph 3). Targets, owners and actions are my proposals.

## Decisions on the data

| Situation | Decision | Reason |
|---|---|---|
| Names, codes, emails, websites, municipalities and exact dates | Used for the checks, then removed | Privacy by design: the analysis only needs the answers |
| Two versions of the ISTAT municipality list | Used the most recent one | The older list would have created 935 false errors |
| School code missing for entities that are not schools | Not counted as an error | The rule applies to state schools only |

**A lesson on reference data:** 935 entities first seemed to have a non-existent municipality code. Almost all were in Sardinia, where codes changed in January 2026. The registry was right: the reference list was old.

## Data

- **Registry:** [IndicePA, "Enti"](https://indicepa.gov.it/ipa-dati/dataset/enti), by AgID, CC BY 4.0, downloaded on 30 December 2026
- **Municipalities:** [ISTAT](https://www.istat.it/classificazione/codici-dei-comuni-delle-province-e-delle-regioni/), CC BY 4.0
- **Changes made:** names, codes and addresses were removed. The data contains no personal information
- **Details:** [data dictionary](docs/data_dictionary.md)

## Limits

- The rules check form and consistency, not truth: a well-formed address may still be wrong.
- An old record is not necessarily incorrect. It means that nobody has recently confirmed it.
- This is one snapshot, so it shows a state and not a trend.

## How to run it

Tested with Python 3.12. On Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python -m jupyterlab
```

Open [`notebooks/registry_quality.ipynb`](notebooks/registry_quality.ipynb) and choose **Run → Run All Cells**. The prepared data is included. `scripts/prepare_data.py` shows how it was created; the original files are public but not included here.

## Repository structure

```text
├── data/            prepared data, without names or codes
├── docs/            data dictionary
├── images/          charts
├── notebooks/       commented analysis (Python and SQL)
├── results/         scorecard and priorities
├── rules/           rule catalogue
└── scripts/         data preparation
```

## In breve (italiano)

Valutazione della qualità dei dati di IndicePA, l'elenco ufficiale degli enti pubblici italiani: 23.782 enti e 12 regole. Codici e formati sono quasi perfetti, mentre il 74% dei record è stato aggiornato o verificato più di sei mesi fa: è qui il principale margine di miglioramento. Il progetto propone priorità, responsabili e azioni. I dati pubblicati non contengono nomi, codici, indirizzi né informazioni personali.
