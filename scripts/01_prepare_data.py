"""Merge the raw LEMON tables and define cohorts and covariates.

Output: data/derived/analysis_data.csv (one row per participant),
data/derived/band_35_40.csv (the record outside both cohorts, used in a sensitivity
analysis) and results/tables/sample_flow.csv.
"""
import numpy as np
import pandas as pd

from common import (COGNITIVE, COVARIATES, DERIVED, LEARNING, LIFESTYLE, PSYCHOSOCIAL, RAW, STRESS,
                    STRESS_SCALES, common_sample, save_table)

META = "demographics/META_File_IDs_Age_Gender_Education_Drug_Smoke_SKID_LEMON.csv"
SCORES = {
    "cognitive/CVLT/CVLT.csv": ["CVLT_6"],
    "cognitive/RWT/RWT.csv": ["RWT_8", "RWT_20"],
    "cognitive/TMT/TMT.csv": ["TMT_1", "TMT_5"],
    "cognitive/TAP_Working_Memory/TAP-Working Memory.csv": ["TAP_WM_6"],
    "cognitive/TAP_Alertness/TAP-Alertness.csv": ["TAP_A_6"],
    "cognitive/LPS/LPS.csv": ["LPS_1"],
    "cognitive/WST/WST.csv": ["WST_1"],
    "emotion_personality/PSQ.csv": ["PSQ_OverallScore"] + STRESS_SCALES,
    "emotion_personality/LOT-R.csv": ["LOT_Optimism"],
    "emotion_personality/MSPSS.csv": ["MSPSS_total"],
    "emotion_personality/COPE.csv": ["COPE_positiveReframing"],
    "emotion_personality/CERQ.csv": ["CERQ_Rumination"],
}

YOUNG = ["20-25", "25-30", "30-35"]
OLDER = ["55-60", "60-65", "65-70", "70-75", "75-80"]

EDUCATION = {
    "Gymnasium": "Gymnasium",
    "Gymansium": "Gymnasium",
    "Realschule": "Lower",
    "Hauptschule": "Lower",
    "none (Hauptschule not finished)": "Lower",
}
EDUCATION_3 = {
    "Gymnasium": "Gymnasium",
    "Gymansium": "Gymnasium",
    "Realschule": "Realschule",
    "Hauptschule": "Hauptschule",
    "none (Hauptschule not finished)": "Hauptschule",
}
SMOKING = {
    "non-smoker": "non-smoker",
    "occasional smoker": "occasional smoker",
    "smoker": "smoker",
    "smoker?": "smoker",
}


def to_number(column):
    """Convert to float. Some files mix decimal commas and points, and use blanks for missing."""
    text = column.astype("string").str.strip().str.replace(",", ".", regex=False)
    text = text.mask(text == "")
    number = pd.to_numeric(text, errors="coerce")
    unreadable = text[number.isna() & text.notna()]
    if len(unreadable):
        raise ValueError(f"{column.name}: cannot read {sorted(unreadable.unique())} as numbers")
    return number.astype(float)


def main():
    meta = pd.read_csv(RAW / META)
    data = pd.DataFrame({"ID": meta["ID"], "age_band": meta["Age"]})

    sex = meta["Gender_ 1=female_2=male"]
    if not sex.isin([1, 2]).all():
        raise ValueError("unexpected sex code in the demographic file")
    data["female"] = (sex == 1).astype(int)
    data["education"] = meta["Education"].map(EDUCATION)
    data["education_3"] = meta["Education"].map(EDUCATION_3)
    data["smoking"] = meta["Smoking"].map(SMOKING)
    data["AUDIT"] = to_number(meta["AUDIT"])
    data["drug_positive"] = to_number(meta["DRUG_0=negative_1=Positive"])
    data["log_alcohol"] = np.log1p(to_number(meta["Standard_Alcoholunits_Last_28days"]))

    for file, columns in SCORES.items():
        scores = pd.read_csv(RAW / file, usecols=["ID"] + columns)
        for c in columns:
            scores[c] = to_number(scores[c])
        data = data.merge(scores, on="ID", how="left", validate="one_to_one")

    flow = [("Records in the demographic file", len(data))]

    data["cohort"] = np.select([data["age_band"].isin(YOUNG), data["age_band"].isin(OLDER)],
                               ["young", "older"], default="")
    between = data[data["age_band"] == "35-40"].copy()
    data = data[data["cohort"] != ""].copy()
    data["older"] = (data["cohort"] == "older").astype(int)
    flow.append(("In one of the two cohorts", data))

    # Only five-year bands are released, so age is approximated by the band midpoint
    # and centred within cohort (before any further exclusion).
    midpoint = data["age_band"].str.split("-").str[0].astype(int) + 2.5
    data["age_within"] = midpoint - midpoint.groupby(data["cohort"]).transform("mean")
    between["age_within"] = 37.5 - midpoint[data["cohort"] == "young"].mean()

    # One record has an appointment note typed in the education field.
    data = data[data["education"].notna()].copy()
    flow.append(("With classifiable education", data))

    needs = {
        "Verbal learning": [LEARNING],
        "Perceived stress": [STRESS],
        "Verbal learning and cognitive block": [LEARNING] + COGNITIVE,
        "Perceived stress and psychosocial block": [STRESS] + PSYCHOSOCIAL,
    }
    for label, columns in needs.items():
        flow.append((label, data.dropna(subset=columns + COVARIATES)))
    common = common_sample(data)
    flow.append(("Common sample (both outcomes, both blocks)", common))
    flow.append(("Common sample with lifestyle covariates", common.dropna(subset=LIFESTYLE)))

    rows = []
    for label, sample in flow:
        if isinstance(sample, int):
            rows.append({"sample": label, "n": sample})
        else:
            rows.append({"sample": label, "n": len(sample),
                         "n_young": int((sample["older"] == 0).sum()),
                         "n_older": int((sample["older"] == 1).sum())})
    flow = pd.DataFrame(rows).astype({"n_young": "Int64", "n_older": "Int64"})
    save_table(flow, "sample_flow")

    DERIVED.mkdir(parents=True, exist_ok=True)
    data.to_csv(DERIVED / "analysis_data.csv", index=False, lineterminator="\n")
    between.to_csv(DERIVED / "band_35_40.csv", index=False, lineterminator="\n")
    print(flow.to_string(index=False, na_rep="-"))


if __name__ == "__main__":
    main()
