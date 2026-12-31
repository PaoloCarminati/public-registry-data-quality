"""Turn the original files into the dataset used by the analysis, without names or codes.

The original files stay in data/raw and are not published. Every check that needs an
identifying value (name, code, email, website, municipality) is done here, and only
its true/false answer is saved. No row of the output identifies an entity or a person.
"""
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data"
RAW = DATA / "raw"

SNAPSHOT_DATE = pd.Timestamp("2026-12-30")  # the day the data was downloaded

EMAIL_PATTERN = r"[a-z0-9._%+'-]+@([a-z0-9-]+\.)+[a-z]{2,}"
WEBSITE_PATTERN = r"(https?://)?([a-z0-9_-]+\.)+[a-z]{2,}(:[0-9]+)?([/?#].*)?"

# Only the largest categories are named, so that small groups cannot be recognised
CATEGORY_GROUPS = {
    "L33": "State schools",
    "L6": "Municipalities",
    "C14": "Professional associations",
    "L37": "Public service operators",
    "SA": "Contracting authorities",
    "L18": "Unions of municipalities",
}

AGE_LIMITS = [  # label, maximum age in months
    ("Up to 6 months", 6),
    ("6 to 12 months", 12),
    ("1 to 2 years", 24),
    ("2 to 5 years", 60),
]


def read_excel(name):
    """Read every column as text, so that codes keep their leading zeros."""
    return pd.read_excel(RAW / name, dtype=str, keep_default_na=False, na_values=[""])


def tax_code_is_valid(code):
    """Check the last digit of an 11-digit Italian tax code, calculated from the first ten."""
    if not isinstance(code, str) or len(code) != 11 or not code.isdigit():
        return False
    total = 0
    for position, digit in enumerate(map(int, code[:10])):
        if position % 2 == 1:  # every second digit is doubled
            digit = digit * 2
            if digit > 9:
                digit = digit - 9
        total = total + digit
    return (10 - total % 10) % 10 == int(code[10])


def matches(column, pattern):
    """True where the text has the expected form."""
    return column.str.strip().str.lower().str.fullmatch(pattern).fillna(False).astype(bool)


def age_band(last_update):
    band = pd.Series("Over 5 years", index=last_update.index)
    for label, months in reversed(AGE_LIMITS):
        band[last_update >= SNAPSHOT_DATE - pd.DateOffset(months=months)] = label
    return band


def main():
    raw = read_excel("enti.xlsx")
    categories = read_excel("categorie-enti.xlsx")
    istat_current = read_excel("istat_2026-02.xlsx")
    istat_old = pd.read_csv(RAW / "istat_2024-01.csv", sep=";", encoding="latin1",
                            dtype=str, keep_default_na=False)

    email = raw["Mail1"].str.strip().str.lower()
    official_types = categories.set_index("Codice_categoria")["Tipologia_categoria"]
    municipality = raw["Codice_comune_ISTAT"]
    current_codes = istat_current.set_index("Codice Comune formato alfanumerico")

    entities = pd.DataFrame({
        "category_group": raw["Codice_Categoria"].map(CATEGORY_GROUPS).fillna("All other categories"),
        "record_age": age_band(pd.to_datetime(raw["Data_aggiornamento"])),
        "has_tax_code": raw["Codice_fiscale_ente"].notna(),
        "tax_code_valid": raw["Codice_fiscale_ente"].map(tax_code_is_valid),
        "has_website": raw["Sito_istituzionale"].notna(),
        "website_valid": matches(raw["Sito_istituzionale"], WEBSITE_PATTERN),
        "has_school_code": raw["Codice_MIUR"].notna(),
        "ipa_code_unique": ~raw["Codice_IPA"].duplicated(keep=False),
        "email_valid": matches(raw["Mail1"], EMAIL_PATTERN),
        "email_certified": raw["Tipo_Mail1"] == "Pec",
        "email_shared": email.notna() & email.duplicated(keep=False),
        "category_matches_list": raw["Codice_Categoria"].map(official_types) == raw["Tipologia"],
        "municipality_matches_list": (
            municipality.map(current_codes["Codice Catastale del Comune"]) == raw["Codice_catastale_comune"]
        ),
        "municipality_in_2024_list": municipality.isin(istat_old["Codice Comune formato alfanumerico"]),
    })

    # Sorting by content removes the original order, which could reveal who is who
    entities = entities.sort_values(list(entities.columns)).reset_index(drop=True)
    entities.to_csv(DATA / "entities_anonymous.csv", index=False)
    print(f"{len(entities):,} entities prepared")

    # Totals by region for the entities missing from the older municipality list
    region = municipality.map(current_codes["Denominazione Regione"])
    missing = region[~municipality.isin(istat_old["Codice Comune formato alfanumerico"])]
    in_sardinia = (missing == "Sardegna").sum()
    pd.DataFrame({"region": ["Sardinia", "Rest of Italy"],
                  "entities": [in_sardinia, len(missing) - in_sardinia]}
                 ).to_csv(DATA / "missing_from_2024_list.csv", index=False)


if __name__ == "__main__":
    main()
