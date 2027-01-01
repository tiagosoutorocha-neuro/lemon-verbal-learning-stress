"""Paths, variable lists and model helpers used by the analysis scripts."""
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats
from statsmodels.stats.multitest import multipletests

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
DERIVED = ROOT / "data" / "derived"
TABLES = ROOT / "results" / "tables"
FIGURES = ROOT / "results" / "figures"

LEARNING = "CVLT_6"
STRESS = "PSQ_OverallScore"
COGNITIVE = ["RWT_8", "RWT_20", "TMT_5", "TAP_WM_6"]
PSYCHOSOCIAL = ["LOT_Optimism", "MSPSS_total", "COPE_positiveReframing", "CERQ_Rumination"]
STRESS_SCALES = ["PSQ_Worries", "PSQ_Tension", "PSQ_Joy", "PSQ_Demands"]
BLOCKS = {"cognitive": COGNITIVE, "psychosocial": PSYCHOSOCIAL}

# Each outcome has a target block (same domain) and a cross block.
TARGET = {LEARNING: "cognitive", STRESS: "psychosocial"}
CROSS = {LEARNING: "psychosocial", STRESS: "cognitive"}

COVARIATES = ["female", "education", "age_within"]
COVARIATE_TERMS = ["female", "C(education)", "age_within"]
LIFESTYLE = ["smoking", "AUDIT", "drug_positive"]
LIFESTYLE_TERMS = ["C(smoking)", "AUDIT", "drug_positive"]

LABELS = {
    "CVLT_6": "Verbal learning (CVLT trials 1-5)",
    "PSQ_OverallScore": "Perceived stress (PSQ)",
    "PSQ_Worries": "Worries (PSQ)",
    "PSQ_Tension": "Tension (PSQ)",
    "PSQ_Joy": "Joy (PSQ)",
    "PSQ_Demands": "Demands (PSQ)",
    "RWT_8": "Phonemic fluency",
    "RWT_20": "Semantic fluency",
    "TMT_5": "Trail Making B (time)",
    "TAP_WM_6": "Working memory",
    "LOT_Optimism": "Optimism",
    "MSPSS_total": "Social support",
    "COPE_positiveReframing": "Positive reframing",
    "CERQ_Rumination": "Rumination",
    "LPS_1": "Logical reasoning (LPS)",
    "TMT_1": "Trail Making A (time)",
    "TAP_A_6": "Simple reaction time (TAP)",
    "WST_1": "Vocabulary (WST)",
}


def load_analysis_data():
    path = DERIVED / "analysis_data.csv"
    if not path.exists():
        raise SystemExit("data/derived/analysis_data.csv not found. Run scripts/01_prepare_data.py first.")
    return pd.read_csv(path, float_precision="round_trip")


def common_sample(data):
    """Participants with both outcomes, all eight predictors and the covariates."""
    needed = [LEARNING, STRESS] + COGNITIVE + PSYCHOSOCIAL + COVARIATES
    return data.dropna(subset=needed).copy()


def zscore(x):
    return (x - x.mean()) / x.std(ddof=1)


def add_zscores(data, columns, by=None):
    """Add z_<column> for each column, over the whole frame or within groups."""
    out = data.copy()
    for c in columns:
        out["z_" + c] = zscore(out[c]) if by is None else out.groupby(by)[c].transform(zscore)
    return out


def ols(outcome, terms, data):
    """OLS with HC3 standard errors."""
    return smf.ols(f"{outcome} ~ " + " + ".join(terms), data).fit(cov_type="HC3")


def coefficient(model, term):
    low, high = model.conf_int().loc[term]
    return {
        "estimate": model.params[term],
        "ci_low": low,
        "ci_high": high,
        "p": model.pvalues[term],
    }


def joint_test(model, terms):
    """Wald test that all listed coefficients are zero.

    p uses the chi-square reference distribution, as reported in the manuscript.
    p_F uses F(k, residual df), which is more conservative in small samples.
    """
    names = list(model.params.index)
    restriction = np.zeros((len(terms), len(names)))
    for row, term in enumerate(terms):
        restriction[row, names.index(term)] = 1
    wald = float(model.wald_test(restriction, scalar=True).statistic)
    k = len(terms)
    return {
        "wald": wald,
        "df": k,
        "p": stats.chi2.sf(wald, k),
        "p_F": stats.f.sf(wald / k, k, model.df_resid),
    }


def add_fdr(table, by, p="p"):
    """Benjamini-Hochberg q values, computed separately for each family."""
    table = table.copy()
    table["q"] = table.groupby(by, sort=False)[p].transform(lambda s: multipletests(s, method="fdr_bh")[1])
    return table


def save_table(table, name):
    TABLES.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(table).to_csv(TABLES / f"{name}.csv", index=False, lineterminator="\n")
