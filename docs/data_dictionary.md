# Data dictionary

## `data/entities_anonymous.csv`

One row per entity: 23,782 rows. Names, codes and addresses were removed. There is no personal information.

| Column | Description |
|---|---|
| `category_group` | Broad category: the six largest ones, or "All other categories" |
| `record_age` | Time since the last update or verification, in five bands, on 30 December 2026 |
| `has_tax_code` | A tax code is present |
| `tax_code_valid` | The check digit of the tax code is correct |
| `has_website` | A website is present |
| `website_valid` | The website is a well-formed address |
| `has_school_code` | A school code is present (expected for state schools only) |
| `ipa_code_unique` | No other entity has the same registry code |
| `email_valid` | The primary email is a well-formed address |
| `email_certified` | The primary email is a certified address (PEC) |
| `email_shared` | Another entity uses the same primary email |
| `category_matches_list` | Category and entity type agree with the official list |
| `municipality_matches_list` | Municipality codes agree with the ISTAT list of February 2026 |
| `municipality_in_2024_list` | The municipality code exists in the older ISTAT list of January 2024 |

## `data/missing_from_2024_list.csv`

Number of entities whose municipality code is not in the older ISTAT list, by area.

## How names, codes and addresses were removed

| Original information | Treatment |
|---|---|
| Names, surnames and titles of people | Removed |
| Entity names, tax codes, registry codes, school codes | Removed; replaced by true/false checks |
| Email addresses, websites, postal addresses, social media links | Removed; replaced by true/false checks where needed |
| Municipality | Removed; replaced by true/false checks |
| Exact update date | Replaced by an age band |
| Detailed category | Grouped |
| Order of the rows | Changed |

## Original files

They are public, but not included here. To repeat the preparation, save them in `data/raw/` with these names:

| File name | Source |
|---|---|
| `enti.xlsx` | [IndicePA, "Enti"](https://indicepa.gov.it/ipa-dati/dataset/enti) |
| `categorie-enti.xlsx` | [IndicePA, "Categorie enti"](https://indicepa.gov.it/ipa-dati/dataset/categorie-enti) |
| `istat_2026-02.xlsx` | [ISTAT municipality list](https://www.istat.it/classificazione/codici-dei-comuni-delle-province-e-delle-regioni/), Excel version |
| `istat_2024-01.csv` | ISTAT municipality list, CSV version |

The registry changes every day, so a new download will give slightly different results.
