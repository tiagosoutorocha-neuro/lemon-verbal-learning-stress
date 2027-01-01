# Age Differences in Verbal Learning and Perceived Stress: Distinct Cognitive and Psychosocial Correlates Within Each Age Group

This repository contains the full analysis code, results, figures and manuscript draft for a
cross-sectional study comparing younger and older adults on **verbal learning** and **perceived
stress**, using the publicly available [MPI-LEMON dataset](https://doi.org/10.1038/sdata.2018.308)
(Babayan et al., 2019). It covers only behavioural tests, questionnaires and demographic data —
no EEG or MRI. A companion study using the EEG data from the same dataset lives elsewhere.

Everything here — data download, statistics, figures and a final automated check against the
manuscript — runs from a single command, on a fresh machine, with no manual steps.

## What the study asks

Older adults and younger adults differ, on average, in how much they recall on a word-list
learning task and in how stressed they say they feel. That much is well known. This study asks a
more specific set of questions:

1. **Do the two age groups actually differ** in this sample, once sex and education are accounted
   for?
2. **Within each age group**, which everyday cognitive abilities (word fluency, mental flexibility,
   working memory) go together with verbal learning?
3. **Within each age group**, which personality and coping traits (optimism, social support,
   rumination) go together with perceived stress?
4. Are these patterns **specific to each outcome**, or would the same traits predict either
   outcome equally well? And are they **the same in both age groups**, or different?
5. **How much of the age difference** in each outcome can be statistically accounted for by these
   cognitive and psychosocial characteristics?

## Who was studied

The MPI-LEMON dataset recruited healthy adult volunteers in Leipzig, Germany, in two age bands:
152 participants aged 20–35 ("young") and 74 aged 55–80 ("older"). After excluding one
participant in an in-between age band and a handful of people missing key variables, the main
analyses use **216 participants** (146 young, 70 older) who have both outcomes, all eight
predictors and all covariates recorded. A full accounting of exactly how the sample narrows down,
step by step, is produced automatically in `results/tables/sample_flow.csv`.

## What was measured

| | Measure | What it captures |
|---|---|---|
| Outcome | CVLT (sum of 5 learning trials) | How many words someone can learn and recall after repeated presentation |
| Outcome | PSQ overall score | How stressed someone has felt over roughly the last two years, self-reported |
| Cognitive | Phonemic fluency (RWT) | Words starting with a given letter, generated in 2 minutes |
| Cognitive | Semantic fluency (RWT) | Animal names generated in 2 minutes |
| Cognitive | Trail Making Test B | Time to alternate between numbers and letters in order (mental flexibility) |
| Cognitive | Working memory (TAP) | Accuracy on a working-memory task |
| Psychosocial | Optimism (LOT-R) | General expectation that good things will happen |
| Psychosocial | Social support (MSPSS) | Perceived support from family, friends and others |
| Psychosocial | Positive reframing (Brief COPE) | Tendency to find something good in a difficult situation |
| Psychosocial | Rumination (CERQ) | Tendency to dwell repetitively on negative events |

Every variable, its source file and its exact coding is documented in
[`docs/codebook.md`](docs/codebook.md).

## What was found

These are the headline numbers; the manuscript in [`manuscript/manuscript.md`](manuscript/manuscript.md)
gives the full results with confidence intervals, effect sizes and every supporting statistic. Each
point below is paired with the figure that shows it — all four are produced automatically by
`scripts/07_figures.py` and land in `results/figures/`.

### 1. Older adults scored lower on both outcomes

![Figure 1](results/figures/figure_1.png)

*Small dots are individual participants; the large markers are each cohort's mean with its 95%
confidence interval.* After adjusting for sex and education, older adults recalled about 11.6
fewer words on the verbal-learning task (panel a) and reported roughly 11.5 points less stress
(panel b) than younger adults. Both differences held up when restricting the sample to people with
the same education level and when adding smoking, alcohol use and drug-screen results as
covariates. The spread of the dots also shows that the two groups overlap substantially — this is
a difference in averages, not a clean separation between groups.

### 2. Within each age group, different traits go with each outcome

![Figure 2](results/figures/figure_2.png)

*Each row is one predictor's standardised association with the outcome, adjusted for the rest of
its block, sex, education and age within cohort. Filled markers pass correction for multiple
testing (q < .05); open markers do not.* In young adults (left column of markers in each panel),
phonemic fluency stands out as the clearest correlate of verbal learning, and optimism, social
support and positive reframing all go with lower perceived stress while rumination goes with more.
In older adults, the psychosocial pattern largely repeats — optimism is again the most consistent
correlate of stress — but the cognitive predictors of verbal learning (panel a, older-adult row)
mostly fall short of the filled-marker threshold: the single exception behind that block's
significance is discussed below.

### 3. The older-adult cognitive result does not hold up to removing single participants

![Figure S1](results/figures/figure_s1.png)

*Each point is the p-value for the cognitive block's association with verbal learning in older
adults, after refitting the model with exactly one participant removed. The dashed line marks
p = .05.* On your machine, running the real LEMON data end to end, **58 of the 73 refits land
above the .05 line** — meaning the result flips from "significant" to "not significant" depending
on which single person is excluded. This is the clearest piece of evidence in the whole study that
this particular association is fragile and should not be reported as a stable finding without this
caveat attached.

### 4. The age differences are only partly explained by these characteristics

![Figure 3](results/figures/figure_3.png)

*Each panel shows the older-minus-young difference shrinking (or not) as predictor blocks are
added to the covariate-only model.* The cognitive measures statistically account for about a third
of the age difference in verbal learning (panel a) — the bar visibly shortens, but a sizeable gap
remains and stays clearly different from zero. The psychosocial measures account for a smaller and
less certain share of the age difference in perceived stress (panel b): the bar shortens only a
little, and its confidence interval includes no change at all. Neither result implies that these
characteristics *cause* the age difference — only that they move together with it.

### Summary of the comparisons between outcomes and cohorts

Formal statistical tests (not shown as a figure, see `results/tables/slopes_between_outcomes.csv`
and `slopes_between_cohorts.csv`) confirmed that the patterns in Figure 2 differ between verbal
learning and perceived stress within each age group — the two outcomes are not predicted by the
same traits in the same way. No evidence was found that the associations themselves differ in
strength between the two age groups, though the older-adult sample is small enough that this is an
imprecise conclusion, not a confirmed absence of difference.

## Repository layout

```
run_all.py                 runs every step below, in order, with one command
requirements.txt           exact package versions used to produce the results in this repository
scripts/
  common.py                 shared paths, variable lists and model-fitting helpers
  00_get_data.py             finds or downloads the raw data, verifying checksums
  01_prepare_data.py         merges and cleans the raw files into one analysis table
  02_cohort_differences.py   question 1: age-group differences
  03_within_cohort.py        questions 2-3: correlates within each age group
  04_slope_comparisons.py    question 4: are the patterns outcome- and cohort-specific
  05_attenuation.py          question 5: how much of the age difference is accounted for
  06_sensitivity.py          lifestyle covariates, influential-case checks, explained variance
  07_figures.py              draws the manuscript's figures
  08_check_results.py        compares every number above against the manuscript, see below
data/
  sources.csv                the 26 source files this study uses: path, size, checksum, official URL
  raw/                        the LEMON files themselves (not committed — see "Getting the data")
  derived/                    the merged, cleaned analysis table (rebuilt on every run)
results/
  tables/                     one CSV per analysis, written by the scripts above
  figures/                    the manuscript's figures, as PNGs
reference/
  manuscript_values.csv       every number transcribed by hand from the original manuscript draft,
                              used only to verify this code reproduces it — never generated from
                              the code itself, so the check has no way to pass by circularity
docs/
  codebook.md                 every variable: what file it comes from, what it measures, how it is coded
  analysis_notes.md           model specifications, random seeds, and known open questions
manuscript/
  manuscript.md                the full manuscript draft, in English, with figures embedded
```

## Reproducing the study

You need **Python 3.11 or newer**. Nothing else has to be installed by hand — the steps below set
up an isolated environment, fetch the data if it is not already on your computer, run every
analysis, draw every figure, and check every number against the manuscript automatically.

### Windows (PowerShell)

```powershell
git clone <repository-url>
cd lemon-verbal-learning-stress

py -3.11 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python run_all.py
```

### macOS or Linux

```bash
git clone <repository-url>
cd lemon-verbal-learning-stress

python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python run_all.py
```

The whole run takes under a minute once the environment is set up, and ends with the line:

```
142 of 142 manuscript values reproduced
```

If that line doesn't appear, the script prints exactly which numbers differ and by how much —
nothing is hidden or silently rounded.

### If you already have the raw data somewhere

The first step (`00_get_data.py`) checks `data/raw/` first, then looks in your Downloads folder
and a few other common locations, and only reaches out to the GWDG server for whatever it still
cannot find. Every file is verified against its SHA-256 checksum in `data/sources.csv` regardless
of where it came from, so the analysis always runs on exactly the same data whether it was
downloaded just now or three months ago. To point it at a specific folder or zip file:

```powershell
.venv\Scripts\python run_all.py --from "D:\path\to\your\LEMON_download_package"
```

### Running one step at a time

Each script in `scripts/` can also be run on its own, as long as the scripts before it have been
run at least once (each one reads the previous step's output from `data/derived/` or
`results/tables/`):

```powershell
.venv\Scripts\python scripts\02_cohort_differences.py
```

## How the numbers are verified

This is not a "trust me" reproducibility claim. `08_check_results.py` reads
[`reference/manuscript_values.csv`](reference/manuscript_values.csv) — 142 values copied by hand
from the original manuscript draft, independently of this code — and compares each one against
the freshly computed table to within rounding error. If a single one of the 142 doesn't match, the
script reports it by name and exits with an error instead of printing a false "all good." This
file was never generated from the analysis code, specifically so the check cannot pass just
because the same bug produced both sides of the comparison.

## Data source and terms of use

Babayan, A., Erbey, M., Kumral, D., et al. (2019). A mind-brain-body dataset of MRI, EEG,
cognition, emotion, and peripheral physiology in young and old adults. *Scientific Data, 6*,
180308. https://doi.org/10.1038/sdata.2018.308

The behavioural files are distributed by the Max Planck Institute for Human Cognitive and Brain
Sciences at
https://ftp.gwdg.de/pub/misc/MPI-Leipzig_Mind-Brain-Body-LEMON/Behavioural_Data_MPILMBB_LEMON/.
`data/raw/` and `data/derived/` hold individual-level records and are deliberately excluded from
version control (see `.gitignore`) — they are fetched by `00_get_data.py`, never committed to this
repository. The terms of use published on
[NITRC](https://www.nitrc.org/projects/mpilmbb/) ask that no attempt be made to identify or
contact participants; nothing in this repository works against that.

## Limitations, in brief

The design is cross-sectional, so none of this speaks to change over time within a person, nor to
cause and effect. The older-adult sample is small for models with several predictors at once,
which is precisely why one of the headline associations in that group (the cognitive block's link
to verbal learning) turned out to depend on a handful of borderline cases — this is documented
openly rather than smoothed over. Education differed sharply between the two age groups and cannot
be fully separated from age itself. The full discussion, including what is not yet settled about
this analysis, is in the manuscript's Limitations section and in
[`docs/analysis_notes.md`](docs/analysis_notes.md).

## Citing this work

If you use this code or reproduce this analysis, please cite the original dataset paper above, and
this repository for the analysis code itself.
