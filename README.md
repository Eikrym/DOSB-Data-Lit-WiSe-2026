# DOSB-Data-Lit-WiSe-2026
# Does the East–West divide still show up in German club sports?

**Data Literacy · Winter semester 2026/27**  
Hannah Gotsch, Laurenz Ruoff, Nathanael Mohan and Luis Lippik  
**GitHub repository** [https://github.com/Eikrym/DOSB-Data-Lit-WiSe-2026](https://github.com/Eikrym/DOSB-Data-Lit-WiSe-2026)

## Research question

**Do the proportions of club memberships in different sports differ significantly between Eastern and Western German federal states?**

## Hypothesis · East–West association

We test the hypothesis separately for each year.

- **Null hypothesis (H₀).** East–West affiliation is unrelated to the sports profiles. 
- **Alternative hypothesis (Hₐ).** The historical East–West grouping separates the states’ sports profiles.

## Data and scope

Our sole data source is the **DOSB Bestandserhebung** table (Bestandserhebung_B-Zahlen_12-26.xlsx, which cannot be shared publicly in the repo), supplied directly by the German Olympic Sports Confederation (DOSB). The [public survey page](https://www.dosb.de/service/bestandserhebung) provides background and annual reports. The table provided by the DOSB supplies the state-by-sport breakdown needed for this comparison.

The 15 annual sheets cover 16 states from 2012 through 2026. B-Zahlen count assignments to sports federations. A person can contribute to several counts, so the results describe the composition of recorded memberships. They cannot establish individual participation rates or a causal effect of German reunification.

## Analysis plan

The five eastern states are Brandenburg, Mecklenburg-Western Pomerania, Saxony, Saxony-Anhalt and Thuringia. The ten western states form the comparison group. We exclude Berlin from the main test because of its divided history. 

1. **Pre process the data.** 
1. **Build comparable profiles.** through CLR transformation
2. **Compare relative shares.** Compare East–West sports profiles. 
3. **Test Hypothesis.** Perform permutation tests and assess significance.

