# Codebook

Variable names of scores are the ones used in the LEMON files. Definitions follow the `_info` files
distributed with each test (also in `data/raw`).

## Outcomes

| Variable | Raw file | Meaning | Direction |
|---|---|---|---|
| `CVLT_6` | `cognitive/CVLT/CVLT.csv` | California Verbal Learning Test, correct recalls summed over learning trials 1 to 5 (16 words, maximum 80) | higher = better |
| `PSQ_OverallScore` | `emotion_personality/PSQ.csv` | Perceived Stress Questionnaire, 20-item version, overall score, last two years | higher = more stress |
| `PSQ_Worries`, `PSQ_Tension`, `PSQ_Demands` | same file | PSQ subscales | higher = more stress |
| `PSQ_Joy` | same file | PSQ subscale | higher = more joy |

## Cognitive block

| Variable | Raw file | Meaning | Direction |
|---|---|---|---|
| `RWT_8` | `cognitive/RWT/RWT.csv` | Phonemic fluency: valid words starting with S in two minutes | higher = better |
| `RWT_20` | `cognitive/RWT/RWT.csv` | Semantic fluency: animals in two minutes | higher = better |
| `TMT_5` | `cognitive/TMT/TMT.csv` | Trail Making Test part B, seconds | higher = slower |
| `TAP_WM_6` | `cognitive/TAP_Working_Memory/TAP-Working Memory.csv` | TAP working memory (two-back), correct matches | higher = better |

## Psychosocial block

| Variable | Raw file | Meaning |
|---|---|---|
| `LOT_Optimism` | `emotion_personality/LOT-R.csv` | Optimism, Life Orientation Test-Revised |
| `MSPSS_total` | `emotion_personality/MSPSS.csv` | Perceived social support, total score |
| `COPE_positiveReframing` | `emotion_personality/COPE.csv` | Positive reframing, Brief COPE |
| `CERQ_Rumination` | `emotion_personality/CERQ.csv` | Rumination, Cognitive Emotion Regulation Questionnaire |

## Other tests (cohort comparison only)

`LPS_1` logical reasoning, items correct. `TMT_1` Trail Making Test part A, seconds. `TAP_A_6` median
simple reaction time without warning signal, ms. `WST_1` vocabulary, words recognised.

## Cohort and covariates

All from `demographics/META_File_IDs_Age_Gender_Education_Drug_Smoke_SKID_LEMON.csv`.

| Variable | Coding |
|---|---|
| `cohort`, `older` | young (0) = bands 20-25, 25-30, 30-35; older (1) = bands 55-60 to 75-80 |
| `female` | 1 = female, 0 = male |
| `education` | `Gymnasium` or `Lower` (Realschule, Hauptschule, Hauptschule not finished) |
| `education_3` | `Gymnasium`, `Realschule`, `Hauptschule` (sensitivity analysis) |
| `age_within` | midpoint of the five-year band minus the cohort mean of the midpoints |
| `smoking` | non-smoker, occasional smoker, smoker |
| `AUDIT` | Alcohol Use Disorders Identification Test, total |
| `drug_positive` | urine drug screen, 1 = positive |
| `log_alcohol` | log(1 + standard alcohol units in the last 28 days) |

## Corrections applied to the raw values

| Field | Raw value | Treated as |
|---|---|---|
| Education | `Gymansium` (4 records) | `Gymnasium` |
| Education | `none (Hauptschule not finished)` (1) | `Hauptschule` |
| Education | an appointment note (1) | missing, record left out of adjusted models |
| Smoking | `smoker?` (1) | `smoker` |
| Numeric fields | decimal commas, e.g. one `TMT_5` value and many alcohol values | decimal points |
| `PSQ_OverallScore` | blank (7) | missing |

Any other text in a numeric field stops the script with an error.

## Columns shared by the result tables

`n` sample size. `estimate`, `ci_low`, `ci_high` coefficient and 95% confidence interval. `p` p value.
`q` Benjamini-Hochberg q value within the family. `wald`, `df` joint test of a block. `p_F` the same
joint test referred to an F distribution. `r2`, `delta_r2` R² of the model and increment over the
covariates. `partial_r` partial correlation given the other
eight variables and the covariates. `attenuation_*` percent reduction of the cohort coefficient, with bootstrap interval.
