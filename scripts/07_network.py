"""Partial correlations among the eight predictors and the two outcomes (RQ6).

Each pair of variables is correlated after removing, by linear regression, the other
eight variables, sex, education and age within cohort. Cohorts are analysed separately
in the common sample. q values cover the 45 pairs of a cohort.

For nine pairs (each outcome with its own block, and the two outcomes with each other)
the difference between cohorts has a percentile interval from 2,000 bootstrap samples
drawn within each cohort. These are associations and carry no direction.

The smallest correlation that the sample could detect with 80% power (two-sided test at
.05, no correction, Fisher approximation) is given for each cohort.

Output: network_edges.csv, network_cohort_differences.csv, network_detectable.csv
"""
from itertools import combinations

import numpy as np
import pandas as pd
from scipy import stats

from common import (COGNITIVE, COVARIATES, LABELS, LEARNING, PSYCHOSOCIAL, STRESS, add_fdr,
                    common_sample, load_analysis_data, save_table)

SEED = 20261224
REPLICATES = 2000
NODES = COGNITIVE + PSYCHOSOCIAL + [LEARNING, STRESS]
KEY_PAIRS = ([(x, LEARNING) for x in COGNITIVE] + [(x, STRESS) for x in PSYCHOSOCIAL]
             + [(LEARNING, STRESS)])


def partial_correlations(nodes, covariates):
    """Matrix of correlations between each pair of nodes given all other columns."""
    x = np.column_stack([np.ones(len(covariates)), covariates])
    residuals = nodes - x @ np.linalg.lstsq(x, nodes, rcond=None)[0]
    precision = np.linalg.inv(np.corrcoef(residuals, rowvar=False))
    scale = np.sqrt(np.diag(precision))
    return -precision / np.outer(scale, scale)


def main():
    sample = common_sample(load_analysis_data())
    sample["education"] = (sample["education"] == "Lower").astype(float)
    data = {c: (g[NODES].to_numpy(float), g[COVARIATES].to_numpy(float))
            for c, g in sample.groupby("cohort")}

    observed, rows, detectable = {}, [], []
    for cohort in ["young", "older"]:
        nodes, covariates = data[cohort]
        observed[cohort] = partial_correlations(nodes, covariates)
        df = len(nodes) - (len(NODES) - 2) - len(COVARIATES) - 2
        z = stats.norm.ppf(0.975) + stats.norm.ppf(0.80)
        detectable.append({"cohort": cohort, "n": len(nodes), "power": 0.80,
                           "detectable_r": np.tanh(z / np.sqrt(df - 1))})
        for i, j in combinations(range(len(NODES)), 2):
            r = observed[cohort][i, j]
            low, high = np.tanh(np.arctanh(r) + np.array([-1, 1]) * stats.norm.ppf(0.975) / np.sqrt(df - 1))
            rows.append({"cohort": cohort, "node1": NODES[i], "node2": NODES[j],
                         "label1": LABELS[NODES[i]], "label2": LABELS[NODES[j]], "n": len(nodes),
                         "partial_r": r, "ci_low": low, "ci_high": high, "df": df,
                         "p": 2 * stats.t.sf(abs(r) * np.sqrt(df / (1 - r * r)), df)})
    edges = add_fdr(pd.DataFrame(rows), by=["cohort"])
    save_table(edges, "network_edges")
    save_table(detectable, "network_detectable")

    rng = np.random.default_rng(SEED)
    pairs = [(NODES.index(a), NODES.index(b)) for a, b in KEY_PAIRS]
    draws = {}
    for cohort in ["young", "older"]:
        nodes, covariates = data[cohort]
        draws[cohort] = np.empty((REPLICATES, len(pairs)))
        for b in range(REPLICATES):
            index = rng.integers(0, len(nodes), len(nodes))
            r = partial_correlations(nodes[index], covariates[index])
            draws[cohort][b] = [r[i, j] for i, j in pairs]
    low, high = np.quantile(draws["older"] - draws["young"], [0.025, 0.975], axis=0)
    differences = [{"node1": a, "node2": b, "young": observed["young"][i, j],
                    "older": observed["older"][i, j],
                    "older_minus_young": observed["older"][i, j] - observed["young"][i, j],
                    "ci_low": low[k], "ci_high": high[k]}
                   for k, ((a, b), (i, j)) in enumerate(zip(KEY_PAIRS, pairs))]
    save_table(differences, "network_cohort_differences")

    for cohort, group in edges.groupby("cohort", sort=False):
        print(f"{cohort}: {(group['q'] < 0.05).sum()} of {len(group)} pairs with q < .05, "
              f"{(group['p'] < 0.05).sum()} with p < .05")
        link = group[(group["node1"] == LEARNING) & (group["node2"] == STRESS)].iloc[0]
        print(f"  learning with stress: r = {link['partial_r']:.3f} "
              f"[{link['ci_low']:.3f}, {link['ci_high']:.3f}], p = {link['p']:.3f}, q = {link['q']:.3f}")
    for d in detectable:
        print(f"smallest correlation detectable with 80% power, {d['cohort']}: {d['detectable_r']:.2f}")


if __name__ == "__main__":
    main()
