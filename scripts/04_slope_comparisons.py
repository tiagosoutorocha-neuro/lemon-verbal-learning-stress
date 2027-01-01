"""Formal comparisons of slopes (RQ4.1 and RQ4.2).

Between outcomes: verbal learning and perceived stress are stacked, two rows per
person, and every term interacts with the outcome. Standard errors are clustered by
participant. Which slopes count as different depends on the direction in which stress
is scored, so the test is repeated with the stress score reversed (higher = less stress).

Between cohorts: older x predictor interactions, with variables standardised within
cohort.

Outputs: slopes_between_outcomes.csv, slopes_between_outcomes_coefficients.csv,
slopes_between_outcomes_reversed.csv, slopes_between_cohorts.csv, slopes_between_cohorts_coefficients.csv
"""
import pandas as pd
import statsmodels.formula.api as smf

from common import (BLOCKS, COGNITIVE, COVARIATE_TERMS, COVARIATES, LEARNING, PSYCHOSOCIAL, STRESS,
                    TARGET, add_zscores, coefficient, common_sample, joint_test, load_analysis_data,
                    ols, save_table)

PREDICTORS = COGNITIVE + PSYCHOSOCIAL


def between_outcomes(common, direction=1):
    tests, coefficients = [], []
    for cohort in ["young", "older"]:
        sample = add_zscores(common[common["cohort"] == cohort], [LEARNING, STRESS] + PREDICTORS)
        stacked = pd.concat([
            sample.assign(stress=0, y=sample["z_" + LEARNING]),
            sample.assign(stress=1, y=direction * sample["z_" + STRESS]),
        ], ignore_index=True)
        terms = ["z_" + p for p in PREDICTORS] + COVARIATE_TERMS
        model = smf.ols("y ~ stress * (" + " + ".join(terms) + ")", stacked).fit(
            cov_type="cluster", cov_kwds={"groups": stacked["ID"]})
        for block, predictors in BLOCKS.items():
            interactions = [f"stress:z_{p}" for p in predictors]
            test = joint_test(model, interactions)
            del test["p_F"]  # residual df count rows, not participants, in the stacked model
            tests.append({"cohort": cohort, "block": block, "n": len(sample), **test})
            for p, term in zip(predictors, interactions):
                coefficients.append({"cohort": cohort, "block": block, "predictor": p,
                                     "contrast": "stress slope minus learning slope",
                                     **coefficient(model, term)})
    return tests, coefficients


def between_cohorts(data, common):
    tests, coefficients = [], []
    for sample_name in ["common", "outcome-specific"]:
        for outcome in [LEARNING, STRESS]:
            for block, predictors in BLOCKS.items():
                if sample_name == "common":
                    sample = common
                else:
                    sample = data.dropna(subset=[outcome] + predictors + COVARIATES)
                sample = add_zscores(sample, [outcome] + predictors, by="cohort")
                terms = ["z_" + p for p in predictors]
                interactions = [f"{t}:older" for t in terms]
                model = ols("z_" + outcome, terms + ["older"] + COVARIATE_TERMS + interactions, sample)
                info = {"sample": sample_name, "outcome": outcome, "block": block,
                        "role": "target" if TARGET[outcome] == block else "cross", "n": len(sample)}
                tests.append({**info, **joint_test(model, interactions)})
                for p, term in zip(predictors, interactions):
                    coefficients.append({**info, "predictor": p,
                                         "contrast": "older slope minus young slope",
                                         **coefficient(model, term)})
    return tests, coefficients


def main():
    data = load_analysis_data()
    common = common_sample(data)

    tests, coefficients = between_outcomes(common)
    save_table(tests, "slopes_between_outcomes")
    save_table(coefficients, "slopes_between_outcomes_coefficients")
    for t in tests:
        print(f"learning vs stress, {t['cohort']:5s} {t['block']:12s}: p = {t['p']:.3g}")

    reversed_tests, _ = between_outcomes(common, direction=-1)
    save_table(reversed_tests, "slopes_between_outcomes_reversed")
    for t in reversed_tests:
        print(f"  stress reversed, {t['cohort']:5s} {t['block']:12s}: p = {t['p']:.3g}")

    tests, coefficients = between_cohorts(data, common)
    save_table(tests, "slopes_between_cohorts")
    save_table(coefficients, "slopes_between_cohorts_coefficients")
    for t in tests:
        if t["sample"] == "common":
            print(f"older vs young, {t['block']:12s} -> {t['outcome']:16s}: p = {t['p']:.3g}")


if __name__ == "__main__":
    main()
