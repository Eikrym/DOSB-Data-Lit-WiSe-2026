from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).resolve().parent / "data"
FILE_PATH = DATA_DIR / "Bestandserhebung B-Zahlen_12-26.xlsx"

#basically the same sports
sport_mapping = {
    "Tanzrn": "Tanzen",
    "Alpenverein(Bergsteigen)": "Alpenverein",
    "Rollsport/Inline": "Rollsport",
    "Kegeln/Bowling": "Kegeln",
    "Eiskunstlaufen": "Eislaufen",
    "Eiskunstlaufen (Berliner Eissport-Verband e. V.)": "Eislaufen",
    "Eiskunstlaufen (Eissport)": "Eislaufen"
}

#data frame einlesen. Ein Dictionary mit jahr und dataframe pro jahr.
data = pd.read_excel(FILE_PATH, sheet_name=None, header=None)
for year, df in data.items():
    df = df.copy()
    if year == "2022":
        df = df.iloc[:3305].copy() #there is a accidental copy of some rows of 2024 in 2022, we remove it 

    df[0] = df[0].ffill().str.strip()
    mask = df[0].str.match(r"^A(0[1-9]|1[0-6]) ", na=False) #only take the rows that are assigned to a federal state, also excludes north,south BW which did not have values and are not of interest
    mask |= df[0].isin(["Saarland", "Sachsen"]) # saarland and saxony are not recorded systematic way for some reason
    mask &= df[1].astype("string").str.strip().str.fullmatch(r"[BC](?!00)[0-9]{2}", na=False) #only take olympic and non olympic spitzensport, the rest are other associations which are not of interest, also excludes the totals
    
    df = df[mask].copy()

    df[2] = df[2].str.strip().replace(sport_mapping) #unite different spellings of same sport

    # Select age and gender columns
    values = df.iloc[:, 3:17] if int(year) < 2022 else df.iloc[:, 3:24] #from 2022 divers as gender introduced, thatwhy indexing changes
    values = values.apply(pd.to_numeric, errors="coerce") #sometimes they are strings

    # Exclude sports with at most 2 positive entries in any state
    invalid = values.gt(0).sum(axis=1) <= 2
    excluded_sports = df.loc[invalid, 2].unique()

    df["memberships"] = values.sum(axis=1, min_count=1)# Sum memberships across age and gender

    data[year] = df.loc[~df[2].isin(excluded_sports), [0, 2, "memberships"]].copy()# Keep only state, sport and memberships

    data[year].columns = ["state", "sport", "memberships"]

for year, df in data.items():
    assert df["state"].nunique() == 16, f"not 16 federal states for {year}"

for year, df in data.items():
    table = df.pivot(index="sport", columns="state", values="memberships")

    print(f"\n{year}")
    print(table.to_string())
