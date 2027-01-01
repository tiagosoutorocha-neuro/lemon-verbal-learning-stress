"""Sensitivity analyses.

Lifestyle: cohort differences with smoking, AUDIT, recent alcohol use and the urine
drug screen as extra covariates.

Older cohort, cognitive block: influence statistics and leave-one-out refits, because
the block test depends on which cases are included.

Increment in R2 for each target block, with bootstrap intervals.

Outputs: lifestyle_models.csv, lifestyle_attenuation.csv, older_cognitive_influence.csv,
older_cognitive_leave_one_out.csv, older_cognitive_summary.csv, delta_r2.csv
"""
import numpy as np
import pandas as pd

from common import (BLOCKS, COGNITIVE, COVARIATE_TERMS, COVARIATES, CROSS, LEARNING, LIFESTYLE,
                    LIFESTYLE_TERMS, STRESS, TARGET, add_zscores, coefficient, common_sample,
                    joint_test, load_analysis_data, ols, save_table)

SEED = 20261226
REPLICATES = 1200


def lifestyle_models(data):
    """Add lifestyle covariates one at a time, always in the same people."""
    sample = data.dropna(subset=[LEARNING, STRESS] + COVARIATES + LIFESTYLE + ["log_alcohol"])
    steps = {
        "cohort only": [],
        "main covariates": COVARIATE_TERMS,
        "+ smoking": COVARIATE_TERMS + ["C(smoking)"],
        "+ AUDIT": COVARIATE_TERMS + ["AUDIT"],
        "+ alcohol units": COVARIATE_TERMS + ["log_alcohol"],
        "+ drug screen": COVARIATE_TERMS + ["drug_positive"],
        "+ smoking, AUDIT, drug screen": COVARIATE_TERMS + LIFESTYLE_TERMS,
        "+ all four": COVARIATE_TERMS + LIFESTYLE_TERMS + ["log_alcohol"],
    }
    rows = []
    for outcome in [LEARNING, STRESS]:
        for name, terms in steps.items():
            model = ols(outcome, ["older"] + terms, sample)
            rows.append({"outcome": outcome, "model": name, "n": len(sample),
                         **coefficient(model, "older"), "r2": model.rsquared})
    return rows


def lifestyle_attenuation(data):
    """The attenuation models again, with lifestyle covariates in every model."""
    sample = common_sample(data).dropna(subset=LIFESTYLE)
    rows = []
    for outcome in [LEARNING, STRESS]:
        target, cross = BLOCKS[TARGET[outcome]], BLOCKS[CROSS[outcome]]
        base = None
        for name, predictors in [("none", []), ("target block", target), ("cross block", cross),
                                 ("both blocks", target + cross)]:
            model = ols(outcome, ["older"] + COVARIATE_TERMS + LIFESTYLE_TERMS + predictors, sample)
            base = model.params["older"] if base is None else base
            rows.append({"outcome": outcome, "added": name, "n": len(sample),
                         **coefficient(model, "older"), "r2": model.rsquared,
                         "attenuation_pct": 100 * (1 - model.params["older"] / base)})
    return rows


def older_cognitive_stability(data):
    sample = data[data["cohort"] == "older"].dropna(subset=[LEARNING] + COGNITIVE + COVARIATES)
    sample = add_zscores(sample.reset_index(drop=True), [LEARNING] + COGNITIVE)
    terms = ["z_" + p for p in COGNITIVE]

    model = ols("z_" + LEARNING, terms + COVARIATE_TERMS, sample)
    influence = model.get_influence()
    table = pd.DataFrame({
        "case": np.arange(1, len(sample) + 1),
        "cooks_distance": influence.cooks_distance[0],
        "leverage": influence.hat_matrix_diag,
        "studentized_residual": influence.resid_studentized_external,
    })
    table["cooks_distance_above_4_over_n"] = table["cooks_distance"] > 4 / len(sample)

    rows = []
    for i in sample.index:
        kept = sample.drop(index=i)
        full = ols("z_" + LEARNING, terms + COVARIATE_TERMS, kept)
        base = ols("z_" + LEARNING, COVARIATE_TERMS, kept)
        rows.append({"omitted_case": i + 1, "n": len(kept), **joint_test(full, terms),
                     "delta_r2": full.rsquared - base.rsquared})
    return table, pd.DataFrame(rows)


def r_squared(y, x):
    residual = y - x @ np.linalg.lstsq(x, y, rcond=None)[0]
    return 1 - np.sum(residual ** 2) / np.sum((y - y.mean()) ** 2)


def delta_r2(data):
    rng = np.random.default_rng(SEED)
    rows = []
    for outcome in [LEARNING, STRESS]:
        predictors = BLOCKS[TARGET[outcome]]
        designs = {}
        for cohort in ["young", "older"]:
            sample = data[data["cohort"] == cohort].dropna(subset=[outcome] + predictors + COVARIATES)
            base = ols(outcome, COVARIATE_TERMS, sample).model
            full = ols(outcome, COVARIATE_TERMS + predictors, sample).model
            designs[cohort] = (base.endog, base.exog, full.exog)

        observed = {c: r_squared(y, full) - r_squared(y, base) for c, (y, base, full) in designs.items()}
        draws = {c: np.empty(REPLICATES) for c in designs}
        for b in range(REPLICATES):
            for cohort, (y, base, full) in designs.items():
                i = rng.integers(0, len(y), len(y))
                draws[cohort][b] = r_squared(y[i], full[i]) - r_squared(y[i], base[i])
        observed["older minus young"] = observed["older"] - observed["young"]
        draws["older minus young"] = draws["older"] - draws["young"]

        for cohort, value in observed.items():
            low, high = np.quantile(draws[cohort], [0.025, 0.975])
            rows.append({"outcome": outcome, "block": TARGET[outcome], "cohort": cohort,
                         "n": len(designs[cohort][0]) if cohort in designs else pd.NA,
                         "delta_r2": value, "ci_low": low, "ci_high": high})
    return rows


def main():
    data = load_analysis_data()
    save_table(lifestyle_models(data), "lifestyle_models")
    attenuation = lifestyle_attenuation(data)
    save_table(attenuation, "lifestyle_attenuation")
    influence, leave_one_out = older_cognitive_stability(data)
    save_table(influence, "older_cognitive_influence")
    save_table(leave_one_out, "older_cognitive_leave_one_out")
    below = int((leave_one_out["p"] < 0.05).sum())
    save_table([{"refits": len(leave_one_out), "p_below_05": below,
                 "p_above_05": len(leave_one_out) - below, "p_min": leave_one_out["p"].min(),
                 "p_max": leave_one_out["p"].max()}], "older_cognitive_summary")
    save_table(delta_r2(data), "delta_r2")

    for r in attenuation:
        if r["added"] == "none":
            print(f"{r['outcome']:16s} with lifestyle covariates: {r['estimate']:.2f} "
                  f"[{r['ci_low']:.2f}, {r['ci_high']:.2f}], n = {r['n']}")
    print(f"Older cognitive block, leave-one-out: p from {leave_one_out['p'].min():.3f} to "
          f"{leave_one_out['p'].max():.3f}; below .05 in {below} refits and above it in "
          f"{len(leave_one_out) - below}")


if __name__ == "__main__":
    main()
