"""How much the cohort coefficient changes when predictor blocks are added (RQ5).

Attenuation (%) = 100 * (1 - adjusted coefficient / base coefficient), with
percentile intervals from 1,200 bootstrap samples drawn within each cohort.
This describes a change in a coefficient. It is not an indirect effect.

Output: attenuation.csv
"""
import numpy as np

from common import (BLOCKS, COVARIATE_TERMS, CROSS, LEARNING, STRESS, TARGET, coefficient,
                    common_sample, load_analysis_data, ols, save_table)

SEED = 20261225
REPLICATES = 1200


def older_coefficient(y, x, column):
    return np.linalg.lstsq(x, y, rcond=None)[0][column]


def main():
    sample = common_sample(load_analysis_data()).reset_index(drop=True)
    young = np.flatnonzero(sample["older"] == 0)
    older = np.flatnonzero(sample["older"] == 1)
    rng = np.random.default_rng(SEED)

    rows = []
    for outcome in [LEARNING, STRESS]:
        target, cross = BLOCKS[TARGET[outcome]], BLOCKS[CROSS[outcome]]
        added = {"none": [], "target block": target, "cross block": cross,
                 "both blocks": target + cross}
        models = {name: ols(outcome, ["older"] + COVARIATE_TERMS + predictors, sample)
                  for name, predictors in added.items()}
        y = sample[outcome].to_numpy()
        designs = {name: (m.model.exog, m.model.exog_names.index("older")) for name, m in models.items()}

        draws = {name: np.empty(REPLICATES) for name in added}
        for b in range(REPLICATES):
            index = np.concatenate([rng.choice(young, len(young)), rng.choice(older, len(older))])
            for name, (x, column) in designs.items():
                draws[name][b] = older_coefficient(y[index], x[index], column)

        base = models["none"].params["older"]
        for name, model in models.items():
            low, high = np.quantile(100 * (1 - draws[name] / draws["none"]), [0.025, 0.975])
            rows.append({"outcome": outcome, "added": name, "n": len(sample),
                         **coefficient(model, "older"), "r2": model.rsquared,
                         "attenuation_pct": 100 * (1 - model.params["older"] / base),
                         "attenuation_ci_low": low, "attenuation_ci_high": high})
    save_table(rows, "attenuation")

    for r in rows:
        if r["added"] != "none":
            print(f"{r['outcome']:16s} + {r['added']:12s}: {r['estimate']:6.2f}, attenuation "
                  f"{r['attenuation_pct']:5.1f}% [{r['attenuation_ci_low']:.1f}, {r['attenuation_ci_high']:.1f}]")


if __name__ == "__main__":
    main()
