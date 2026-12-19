from data import data
import pandas as pd

results = []
for year, df in data.items():

    # Select age and gender columns
    values = df.iloc[:, 3:17] if int(year) < 2022 else df.iloc[:, 3:24]
    values = values.apply(pd.to_numeric, errors="coerce")

    # Different cases
    A = values.eq(0).all(axis=1)                         # Only zeros
    B = values.isna().all(axis=1)                        # Only NaNs
    C = values.fillna(0).eq(0).all(axis=1) & ~A & ~B     # Zeros and NaNs
    D = values.gt(0).any(axis=1) & values.isna().any(axis=1)  # Positive values and NaNs
    E = values.gt(0).sum(axis=1) <= 18  # At most x positive entries, change to see what threshold removes how much

    # Different exclusion strategies
    strategies = {
    "B": B,
    "B+C": B | C,
    "A+B+C": A | B | C,
    "A+B+C+E": A | B | C | E,
    "A+B+C+D": A | B | C | D
    }
    memberships = df[19] if int(year) < 2022 else df[27]
    memberships = pd.to_numeric(memberships, errors="coerce")

    print(year)
    for name, mask in strategies.items():

        # Exclude a sport everywhere if it fails in one state
        excluded_sports = df.loc[mask, 1].unique()
        excluded = df[1].isin(excluded_sports)

        # Calculate percentages
        sport_pct = len(excluded_sports) / df[1].nunique() * 100
        member_pct = memberships[excluded].sum() / memberships.sum() * 100

        print(f"{name}: {sport_pct:.2f}% sports, {member_pct:.2f}% memberships")

        for state in df[0].unique():
            state_mask = df[0] == state
            pct = memberships[excluded & state_mask].sum() / memberships[state_mask].sum() * 100

            results.append([state, name, pct])

results = pd.DataFrame(results, columns=["state", "strategy", "percentage"])

print(results.groupby(["state", "strategy"]).percentage.mean().unstack().round(2))