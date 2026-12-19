from data import data
# get all unique sports across all years and print them, so we can find possible doubblings
sports = set()

for df in data.values():
    sports.update(df[2].dropna().str.strip())

for sport in sorted(sports):
    print(sport)