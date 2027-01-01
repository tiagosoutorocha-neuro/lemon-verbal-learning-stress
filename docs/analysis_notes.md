# Analysis notes

Decisions behind the scripts, and points still to settle before submission. The study was not
preregistered and all analyses are exploratory.

## Sample

Age is released in five-year bands. Three bands form the young cohort (152 people) and five the older
cohort (74). One of the 227 records is in the 35-40 band, outside both
cohorts, and was left out. Counting it as young changes the two cohort differences by less than 0.02
points (`cohort_differences_band.csv`).

Missing data are not imputed. Two kinds of sample are used:

- **Common sample** (n = 216; 146 young, 70 older): both outcomes, all eight predictors and the
  covariates. Used for the main within-cohort models, slope comparisons and attenuation, so that
  results can be compared across outcomes.
- **Outcome-specific samples**: only the variables of the model in question. Used for cohort
  differences and as a sensitivity analysis of the block tests.

Sample sizes therefore change from one analysis to the next. All are in
`results/tables/sample_flow.csv`.

## Models

All models are ordinary least squares with HC3 standard errors, adjusted for sex, education
(Gymnasium or lower) and `age_within`.

- **Cohort differences.** Raw units. The coefficient of `older` is older minus young.
- **Within-cohort associations.** Outcome and predictors are standardised within the cohort and the
  analysed sample. Covariates stay in their original units.
- **Block tests.** Wald test that the four coefficients of a block are zero, referred to a chi-square
  distribution with 4 df.
- **Slopes between outcomes.** The two standardised outcomes are stacked, two rows per person, and
  all terms interact with the outcome. Both blocks are in the model. Standard errors are clustered by
  participant. The test compares signed slopes, so it depends on the direction in which stress is
  scored. It is repeated with the score reversed, and a difference is reported only if it holds in both.
- **Slopes between cohorts.** `older` x predictor interactions, variables standardised within cohort.
- **Partial correlations.** Each pair given the other eight variables and the covariates, in the common
  sample. p values from a t distribution, intervals from the Fisher transformation.
- **Attenuation.** 100 x (1 - coefficient with block / coefficient without block). It describes how a
  coefficient changes when variables are added. It does not estimate mediation.

## Multiple testing

Benjamini-Hochberg q values are computed within these families:

- cohort differences: eight cognitive tests, four psychosocial scales, two outcomes;
- within-cohort coefficients: the four predictors of a block, separately per cohort and sample;
- block tests: the four target-block tests of a sample;
- PSQ subscales: the four subscales, for the cohort differences and, per cohort, for the block tests;
- partial correlations: the 45 pairs of a cohort.

## Random numbers

| Script | Seed | Use |
|---|---|---|
| `05_attenuation.py` | 20261225 | 1,200 bootstrap samples, drawn within cohort |
| `06_sensitivity.py` | 20261226 | 1,200 bootstrap samples for the increment in R² |
| `07_network.py` | 20261224 | 2,000 bootstrap samples for differences between cohorts |
| `08_figures.py` | 1 | horizontal jitter of points in figure 1 |

## Relation to the earlier scripts

This folder replaces `graph_analysis.py`, `graph_supplement.py`, `graph_finalize.py` and
`graph_diagnostics.py`. The estimates are the same: 1,178 values from the earlier result tables were
compared and differ by less than 1e-12. What changed:

- The earlier scripts stopped with an error on pandas 3 and with Windows paths.
- Data loading was repeated in the four scripts and is now done once, in `01_prepare_data.py`.
- Files are identified by checksum, and text in numeric fields raises an error instead of silently
  becoming missing.
- The partial correlation networks (`07_network.py`) match the earlier edge tables. The pooled network
  was dropped, and the bootstrap now uses 2,000 samples and a new seed.
- In the earlier table of R² increments, the older-minus-young row showed the bootstrap mean. It now
  shows the observed difference (verbal learning -0.035, perceived stress -0.028). The intervals are
  unchanged. The manuscript does not report these values.

## Open points

1. **Cognitive block in the older cohort.** The result depends on three people without complete
   psychosocial data: p = .039 with them (n = 73) and p = .232 without them (n = 70). In the larger
   sample, leaving out one person at a time gives p values from .012 to .178, above .05 in 15 of 73
   refits. With an F instead of a chi-square reference the p value is .0496. This should not be
   presented as an established association.
2. **Chi-square or F.** With 70 to 73 people the chi-square reference is somewhat liberal. The tables
   give both (`p` and `p_F`). No other block test changes sides of .05.
3. **PSQ gap and covariates.** The cohort difference in perceived stress is less stable than the one
   in verbal learning. It goes from -11.3 to -8.8 points with smoking, AUDIT and the drug screen, and
   to -13.9 with the cognitive block.
4. **PSQ reference.** The first draft cited Levenstein et al. (1993) with the wrong journal and DOI.
   The paper is in the *Journal of Psychosomatic Research*, 37(1), 19-32. Corrected in
   `manuscript/manuscript.md`.
5. **Introduction.** First draft. References marked "(not read in full)" were checked only by abstract
   or record and need to be read before submission.
