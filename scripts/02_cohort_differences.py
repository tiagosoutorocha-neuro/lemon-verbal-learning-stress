"""Describe the cohorts and estimate adjusted older-minus-young differences (RQ1).

Model: y ~ older + female + education + age_within, OLS with HC3 standard errors.

Outputs: sample_characteristics.csv, cohort_differences.csv,
cohort_differences_education.csv, cohort_differences_band.csv
"""
import pandas as pd

from common import (COGNITIVE, COVARIATE_TERMS, COVARIATES, DERIVED, LABELS, LEARNING, PSYCHOSOCIAL,
                    STRESS, STRESS_SCALES, add_fdr, coefficient, load_analysis_data, ols, save_table)

# Four further cognitive tests are included for context. They are part of the
# cognitive family when q values are computed.
OTHER_COGNITIVE = ["LPS_1", "TMT_1", "TAP_A_6", "WST_1"]
FAMILIES = {
    "cognitive": COGNITIVE + OTHER_COGNITIVE,
    "psychosocial": PSYCHOSOCIAL,
    "outcomes": [LEARNING, STRESS],
    "stress subscales": STRESS_SCALES,
}


def sample_characteristics(data):
    indicators = pd.DataFrame({
        "cohort": data["cohort"],
        "Women": data["female"],
        "Education below Gymnasium": (data["education"] == "Lower").astype(float),
        "Any smoking": data["smoking"].ne("non-smoker").where(data["smoking"].notna()).astype(float),
        "Positive urine drug screen": data["drug_positive"],
    })
    rows = []
    for cohort in ["young", "older"]:
        group = indicators[indicators["cohort"] == cohort]
        for name in indicators.columns[1:]:
            x = group[name].dropna()
            rows.append({"variable": name, "cohort": cohort, "n": len(x), "count": int(x.sum()),
                         "percent": 100 * x.mean()})
        for name in ["AUDIT", LEARNING, STRESS] + COGNITIVE + PSYCHOSOCIAL:
            x = data.loc[data["cohort"] == cohort, name].dropna()
            rows.append({"variable": name, "cohort": cohort, "n": len(x), "mean": x.mean(),
                         "sd": x.std(ddof=1)})
    return pd.DataFrame(rows)


def cohort_difference(data, outcome, terms, columns):
    sample = data.dropna(subset=[outcome, *columns])
    model = ols(outcome, ["older", *terms], sample)
    return {"n": len(sample), **coefficient(model, "older")}


def main():
    data = load_analysis_data()
    save_table(sample_characteristics(data), "sample_characteristics")

    rows = []
    for family, variables in FAMILIES.items():
        for v in variables:
            rows.append({"family": family, "variable": v, "label": LABELS[v],
                         **cohort_difference(data, v, COVARIATE_TERMS, COVARIATES)})
    differences = add_fdr(pd.DataFrame(rows), by="family")
    save_table(differences, "cohort_differences")

    rows = []
    three = ["female", "C(education_3)", "age_within"]
    gymnasium = data[data["education"] == "Gymnasium"]
    for outcome in [LEARNING, STRESS]:
        rows.append({"outcome": outcome, "analysis": "education in three categories",
                     **cohort_difference(data, outcome, three, ["female", "education_3", "age_within"])})
        rows.append({"outcome": outcome, "analysis": "Gymnasium only",
                     **cohort_difference(gymnasium, outcome, ["female", "age_within"],
                                         ["female", "age_within"])})
    save_table(rows, "cohort_differences_education")

    # The record in the 35-40 band belongs to neither cohort. Here it is added to the young cohort.
    extra = pd.read_csv(DERIVED / "band_35_40.csv").assign(older=0)
    widened = pd.concat([data, extra], ignore_index=True)
    save_table([{"outcome": outcome, **cohort_difference(widened, outcome, COVARIATE_TERMS, COVARIATES)}
                for outcome in [LEARNING, STRESS]], "cohort_differences_band")

    for _, r in differences[differences["family"].isin(["outcomes", "stress subscales"])].iterrows():
        print(f"{r['label']}: {r['estimate']:.2f} [{r['ci_low']:.2f}, {r['ci_high']:.2f}], n = {r['n']}")


if __name__ == "__main__":
    main()
