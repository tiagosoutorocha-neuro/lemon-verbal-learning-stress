"""Associations between people within each cohort (RQ2, RQ3, RQ4.3).

Outcomes and predictors are standardised within cohort. Each target-block model is
fitted twice: in the common sample (main analysis) and in the larger sample that
only requires the variables of that model (outcome-specific, sensitivity).

Outputs: within_cohort_coefficients.csv, within_cohort_blocks.csv,
within_cohort_cross_blocks.csv
"""
import pandas as pd

from common import (BLOCKS, COGNITIVE, COVARIATE_TERMS, COVARIATES, CROSS, LABELS, LEARNING,
                    PSYCHOSOCIAL, STRESS, TARGET, add_fdr, add_zscores, coefficient, common_sample,
                    joint_test, load_analysis_data, ols, save_table)


def target_model(sample, outcome):
    predictors = BLOCKS[TARGET[outcome]]
    sample = add_zscores(sample, [outcome] + predictors)
    terms = ["z_" + p for p in predictors]
    full = ols("z_" + outcome, terms + COVARIATE_TERMS, sample)
    base = ols("z_" + outcome, COVARIATE_TERMS, sample)
    return full, base, predictors, terms


def main():
    data = load_analysis_data()
    common = common_sample(data)

    coefficients, blocks = [], []
    for sample_name in ["common", "outcome-specific"]:
        for cohort in ["young", "older"]:
            for outcome in [LEARNING, STRESS]:
                if sample_name == "common":
                    sample = common[common["cohort"] == cohort]
                else:
                    needed = [outcome] + BLOCKS[TARGET[outcome]] + COVARIATES
                    sample = data[data["cohort"] == cohort].dropna(subset=needed)
                full, base, predictors, terms = target_model(sample, outcome)
                info = {"sample": sample_name, "cohort": cohort, "outcome": outcome,
                        "block": TARGET[outcome]}
                for p, term in zip(predictors, terms):
                    coefficients.append({**info, "predictor": p, "label": LABELS[p], "n": len(sample),
                                         **coefficient(full, term)})
                blocks.append({**info, "n": len(sample), **joint_test(full, terms),
                               "r2": full.rsquared, "delta_r2": full.rsquared - base.rsquared})
    coefficients = add_fdr(pd.DataFrame(coefficients), by=["sample", "cohort", "block"])
    save_table(coefficients, "within_cohort_coefficients")
    blocks = add_fdr(pd.DataFrame(blocks), by=["sample"])
    save_table(blocks, "within_cohort_blocks")

    # Both blocks in the same model.
    rows = []
    for cohort in ["young", "older"]:
        sample = add_zscores(common[common["cohort"] == cohort],
                             [LEARNING, STRESS] + COGNITIVE + PSYCHOSOCIAL)
        for outcome in [LEARNING, STRESS]:
            model = ols("z_" + outcome,
                        ["z_" + p for p in COGNITIVE + PSYCHOSOCIAL] + COVARIATE_TERMS, sample)
            for role, block in [("target", TARGET[outcome]), ("cross", CROSS[outcome])]:
                rows.append({"cohort": cohort, "outcome": outcome, "role": role, "block": block,
                             "n": len(sample), **joint_test(model, ["z_" + p for p in BLOCKS[block]]),
                             "r2": model.rsquared})
    save_table(rows, "within_cohort_cross_blocks")

    for _, b in blocks.iterrows():
        print(f"{b['sample']:16s} {b['cohort']:5s} {b['block']:12s} -> {b['outcome']:16s} "
              f"n = {b['n']:3d}, Wald({b['df']}) = {b['wald']:.2f}, p = {b['p']:.3g}")


if __name__ == "__main__":
    main()
