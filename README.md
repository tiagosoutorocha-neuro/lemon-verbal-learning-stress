# Verbal learning and perceived stress in younger and older adults: cognitive and psychosocial correlates

Code, results and manuscript draft of a cross-sectional study of 226 adults from the public
[MPI-LEMON dataset](https://doi.org/10.1038/sdata.2018.308) (Babayan et al., 2019). It uses
cognitive tests, questionnaires and demographic data. No EEG or MRI data are analysed here.

**Contents:** [Introduction](#introduction) · [Main question](#main-question) · [Short answer](#short-answer) ·
[Related work](#related-work-and-what-this-study-adds) ·
[Participants and measures](#participants-and-measures) · [Results](#results) ·
[Supplementary material](#supplementary-material) · [Limitations](#limitations) · [Conclusion](#conclusion) · [Reproduce the study](#reproduce-the-study) ·
[Files](#files) ·
[Author and citation](#author-and-citation)

## Introduction

Older adults tend to do worse on memory tests and yet to feel better. In a
[study of 116 healthy adults](https://doi.org/10.1037/pag0000710), the older group had poorer cognitive
performance and fewer symptoms of anxiety, depression and loneliness than the younger group. In a
[survey of about 1.5 million people](https://doi.org/10.1016/j.jpsychores.2017.09.016) in the United States,
about 47% of those aged 20-30 and 21% of those aged 70-80 had felt stressed on the previous day. These
age differences are therefore not new. The dataset used here is not new to the topic either: an
[earlier study](https://doi.org/10.3389/fpsyg.2020.567133) of part of the same participants found no
correlation between a general cognitive score and three stress scores in young or older adults.

What is less clear is whether memory and stress go along with the same personal characteristics, and
whether this is the same at different ages. Studies often answer by noting that one association is
significant and another is not, which does not show that the two differ. This study looks at word learning
and perceived stress in the same people and tests those differences directly, between the two outcomes and
between the two age groups. A search of PubMed and the web in January 2027 found no earlier study that did
this for these two outcomes, but it was not a systematic review. The contribution is this direct comparison,
not the discovery of the age differences.

![Graphical abstract: older adults recall fewer words and report less stress, and each outcome goes along with partly different traits](results/figures/graphical_abstract.png)

*Summary of the study. Differences between age groups are adjusted for sex, education and age within the
group. Circles (young) and squares (older) mark associations that pass correction for several tests, in
people with complete data (146 young, 70 older). A missing mark means that no association was detected, not
that there is none. A wide version for journals is in
[`graphical_abstract_wide.png`](results/figures/graphical_abstract_wide.png).*

## Main question

**Do younger and older adults differ in verbal learning and perceived stress, and are these two
outcomes associated with the same personal characteristics?**

| | Research question | Sub-questions |
|---|---|---|
| **RQ1** | Do the age groups differ in the two outcomes? | **1a** Verbal learning. **1b** Perceived stress. **1c** Which aspects of stress? |
| **RQ2** | Which cognitive abilities go along with verbal learning? | **2a** In young adults. **2b** In older adults. |
| **RQ3** | Which psychosocial characteristics go along with perceived stress? | **3a** In young adults. **3b** In older adults. |
| **RQ4** | Are the association patterns specific? | **4a** Do they differ between the two outcomes? **4b** Do they differ between age groups? **4c** Does each set of predictors add information about the other outcome? |
| **RQ5** | How much of the age-group difference shrinks when the predictors are taken into account? | **5a** Verbal learning. **5b** Perceived stress. |
| **RQ6** | How are all the measures connected to each other? | **6a** Which direct links appear within each age group? **6b** Are learning and stress directly linked? **6c** Do the main links differ between age groups? |

RQ1 to RQ4 are the main questions. RQ5 and RQ6 are complementary. This order was set after the analyses
were run, so all results should be read as exploratory.

## Short answer

| | Answer |
|---|---|
| **1a** | Yes. Older adults recalled 11.6 fewer words. |
| **1b** | Yes. Older adults reported 11.5 points less stress. |
| **1c** | Fewer demands, less tension and fewer worries. No clear difference in joy. |
| **2a** | The cognitive tests as a set, and phonemic fluency in particular. |
| **2b** | Inconclusive. The result changes with the people included. |
| **3a** | Optimism, social support and positive reframing (less stress), rumination (more stress). |
| **3b** | The psychosocial set as a whole, and optimism in particular (less stress). |
| **3a, 3b** | In both groups the link is with worries, tension and low joy. It was not detected for demands. |
| **4a** | Yes in young adults. In older adults, only the psychosocial pattern clearly differs. |
| **4b** | No difference detected, with wide uncertainty in the older group. |
| **4c** | No added information detected. |
| **5a** | By about a third (32%). |
| **5b** | By about a fifth (21%), but the interval includes zero. |
| **6a** | Three links in young adults and one in older adults pass correction. |
| **6b** | No direct link detected in either group. |
| **6c** | No difference detected in the nine links compared. |

## Related work and what this study adds

**What was already known**

| Study | Who took part | Main finding | What it leaves open |
|---|---|---|---|
| [Stone et al., 2017](https://doi.org/10.1016/j.jpsychores.2017.09.016) | About 1.5 million people in the US | Stress falls from about age 50. Employment did not explain it. | Memory was not studied |
| [Grennan et al., 2022](https://doi.org/10.1037/pag0000710) | 62 younger and 54 older adults | Older adults had poorer cognition and better mental health. The two were not detectably related. | No stress scale or word list. No test of whether the correlates of the two differ. |
| [Erbey et al., 2020](https://doi.org/10.3389/fpsyg.2020.567133) | 129 people from the dataset used here | A general cognitive score was not correlated with stress in either age group | Word learning was not examined separately. The focus was attention to emotional faces. |
| [Novotný et al., 2024](https://doi.org/10.1038/s41598-024-52756-3) | Adults aged 33 and over in Brno | Stress went with lower cognition mainly in men aged 65 and over | No young adults under 33. Cognition was measured with a short screening test. |
| [Barros et al., 2026](https://doi.org/10.3389/fpsyg.2026.1937929) | 77 younger and 69 older adults | Emotional, lifestyle and cognitive reserve factors helped to predict cognition | The authors note that differences between age groups were not formally tested |

**Where this study fits.** These studies describe how cognition and well-being change with age, or how one
relates to the other. This one asks a different question: do the characteristics that go along with word
learning also go along with stress, and is that the same in younger and older adults?

**What is new.** The associations are compared directly between the two outcomes and between the two age
groups, in the same people. The comparison between outcomes is also repeated with the stress scale reversed.
This mattered: one apparent difference in older adults (RQ4a) disappeared. No earlier study doing this for
these two outcomes was found, but the search was not systematic.

**How it can be useful**

- **In assessment.** Learning and stress were not detectably linked, so these data give no support for
  guessing one from the other. Each needs its own measure.
- **In planning interventions.** Optimism, social support, positive reframing and rumination are candidates
  to test in studies on stress. This study cannot say whether changing them would reduce stress.
- **In research.** The code can be reused with other outcomes. The results also show the limits of a sample
  of this size, which helps to plan larger studies.

The results describe groups. They are not meant for diagnosing or advising individual people.

## Participants and measures

The young group has 152 people aged 20-35 and the older group 74 people aged 55-80, all volunteers
from the Leipzig area in Germany. Most analyses use the 216 people (146 young, 70 older) with complete
data. The number of people at each step is in
[`sample_flow.csv`](results/tables/sample_flow.csv).

| Role | Measure | In plain words |
|---|---|---|
| Outcome | Verbal learning (CVLT) | Words recalled over five readings of a 16-word list (0-80) |
| Outcome | Perceived stress (PSQ) | Self-reported stress over the last two years (0-100) |
| Cognitive | Phonemic fluency | Words starting with S in two minutes |
| Cognitive | Semantic fluency | Animals named in two minutes |
| Cognitive | Trail Making Test B | Time to connect numbers and letters in alternation. Higher is slower. |
| Cognitive | Working memory (TAP) | Correct matches in a working memory task |
| Psychosocial | Optimism (LOT-R) | Expecting good things to happen |
| Psychosocial | Social support (MSPSS) | Feeling supported by family, friends and others |
| Psychosocial | Positive reframing (Brief COPE) | Looking for something good in a difficult situation |
| Psychosocial | Rumination (CERQ) | Dwelling on negative events |

All models take sex, education and age within the group into account. In the text below, *p* is the
p value of a single test and *q* is the same value corrected for having run several tests. Square
brackets hold 95% confidence intervals. Coding details are in [`docs/codebook.md`](docs/codebook.md).

## Results

Each main figure answers one or more research questions. Figure S1 is a check of one result and is
explained under [Supplementary material](#supplementary-material).

| Figure | What it shows | Answers |
|---|---|---|
| [Figure 1](#rq1-do-the-age-groups-differ) | Words recalled and stress in each age group | RQ1 |
| [Figure 2](#rq2-which-cognitive-abilities-go-along-with-verbal-learning) | Characteristics that go along with each outcome | RQ2 (panel a), RQ3 (panel b), background for RQ4 |
| [Figure 3](#rq5-how-much-of-the-age-group-difference-shrinks) | Age-group difference before and after adding the predictors | RQ5 |
| [Figure 4](#rq6-how-are-all-the-measures-connected) | Links among all ten measures | RQ6 |
| [Figure S1](#figure-s1-how-stable-is-the-cognitive-result-in-older-adults) | Stability of one result in older adults | Check of RQ2b |

### RQ1. Do the age groups differ?

![Words recalled and perceived stress in young and older adults](results/figures/figure_1.png)

**Figure 1. Word learning (a) and perceived stress (b) in young and older adults.**

**How to read it.** Each small symbol is a person. The large symbols are group averages with their
95% confidence intervals, before any adjustment. Blue circles are young adults and orange squares are older
adults.

**What it shows.** The older group is lower in both panels: fewer words recalled, which is worse, and less
stress, which is better. The points overlap a lot, so age group alone does not tell how a given person did.

- **1a. Verbal learning: yes.** Older adults recalled 11.6 fewer words [-14.2, -8.9].
- **1b. Perceived stress: yes.** Older adults scored 11.5 points lower [-16.0, -7.0].
- **1c. Aspects of stress.** The questionnaire has four parts. Older adults scored lower on demands (-15.3
  [-21.2, -9.5]), tension (-13.4 [-19.1, -7.8]) and worries (-13.2 [-18.5, -7.9]). For joy the difference
  was not clear (+4.1 [-1.6, 9.8]).

Fewer work demands after retirement could be part of the reason, but this study did not examine
employment. In a [large US survey](https://doi.org/10.1016/j.jpsychores.2017.09.016), stress also fell
from about age 50, and employment did not explain the fall.

Both main differences remained among people with the highest school education (Gymnasium) and after adding
smoking, alcohol use and a drug screen. They were practically the same when the one person in the 35-40
band, who belongs to neither group, was counted as young.

### RQ2. Which cognitive abilities go along with verbal learning?

![Associations of each predictor with verbal learning and perceived stress](results/figures/figure_2.png)

**Figure 2. Characteristics associated with word learning (a) and perceived stress (b).**

**How to read it.** Panel a answers RQ2 and panel b answers RQ3. Symbols to the right of zero mean
that higher values go with more words recalled (a) or more stress (b). Symbols to the left mean the
opposite. Filled symbols pass the correction for several tests. Blue circles are young adults and orange squares
are older adults.

**What it shows.** In panel a, only phonemic fluency in young adults is filled. In panel b, all four symbols are
filled in young adults, and only optimism is filled in older adults. The lines are longer in older adults
because the group is smaller and the estimates are less precise.

- **2a. Young adults.** The four tests together were associated with learning (p < .001). Phonemic
  fluency was the only one that passed correction (β = 0.28 [0.14, 0.42]).
- **2b. Older adults: inconclusive.** The four tests together gave p = .039 with 73 people and
  p = .232 with the 70 who had complete data. No single test passed correction.

How sensitive this result is to single participants is shown in
[Figure S1](#figure-s1-how-stable-is-the-cognitive-result-in-older-adults).

### RQ3. Which psychosocial characteristics go along with perceived stress?

The answer is in panel b of [Figure 2](#rq2-which-cognitive-abilities-go-along-with-verbal-learning).

- **3a. Young adults.** The four scales together were associated with stress (p < .001). Optimism
  (β = -0.26), social support (β = -0.20) and positive reframing (β = -0.19) went with less stress, and
  rumination (β = 0.18) with more. All four passed correction.
- **3b. Older adults.** The four scales together were associated with stress (p = .001). Optimism was
  the only one that passed correction (β = -0.36 [-0.60, -0.12]).

**Which part of stress is involved?** In both groups the four scales were associated with worries, tension
and joy (q ≤ .036), but not detectably with demands (young p = .141, older p = .248). They therefore go
along with how people feel under stress more than with how many demands they report. This also calls for
caution: questions about optimism, rumination, worries and joy are partly similar in content, which can
make the associations stronger. Table: [`stress_subscales.csv`](results/tables/stress_subscales.csv).

### RQ4. Are the patterns specific?

Figure 2 shows the associations. The tests below compare them formally and have no figure of their own.

- **4a. Between outcomes: yes in young adults, partly in older adults.** This test compares associations
  with their sign, so the answer can depend on whether a high stress score means more or less stress. It
  was therefore run in both directions, and a difference counts only if it appears in both:

  | Group | Predictors | p, high score = more stress | p, high score = less stress | Differs? |
  |---|---|---|---|---|
  | Young | Cognitive | < .001 | < .001 | Yes |
  | Young | Psychosocial | < .001 | < .001 | Yes |
  | Older | Cognitive | .010 | .640 | Not established |
  | Older | Psychosocial | .007 | .039 | Yes |

  Part of this difference may come from the type of measure. Learning and the cognitive tests are
  performance tasks, while stress and the psychosocial scales are questionnaires.
- **4b. Between age groups: no difference detected.** This holds for the cognitive tests and learning
  (p = .771) and for the psychosocial scales and stress (p = .333). Uncertainty is large in the older
  group, so this does not show that the patterns are equal. The intervals still
  allow differences of up to about 0.5 standard deviations for a single predictor.
- **4c. Across domains: nothing detected.** With both sets in the model, the psychosocial scales did
  not add to learning (young p = .197, older p = .641), nor the cognitive tests to stress (young
  p = .756, older p = .369).

Tables: [`slopes_between_outcomes.csv`](results/tables/slopes_between_outcomes.csv),
[`slopes_between_outcomes_reversed.csv`](results/tables/slopes_between_outcomes_reversed.csv),
[`slopes_between_cohorts.csv`](results/tables/slopes_between_cohorts.csv),
[`within_cohort_cross_blocks.csv`](results/tables/within_cohort_cross_blocks.csv).

### RQ5. How much of the age-group difference shrinks?

![Age-group difference before and after adding the predictors](results/figures/figure_3.png)

**Figure 3. Difference between older and young adults before and after adding the predictors.**

**How to read it.** Each row is the difference between older and young adults in one model. The closer
to zero, the smaller the difference that is left.

**What it shows.** In panel a, the difference moves towards zero when the cognitive tests are added and barely
moves with the psychosocial scales. In panel b, the changes are small compared with the width of the lines.
No line reaches zero, so a difference remains in every model.

- **5a. Verbal learning.** The difference went from -11.4 to -7.7 words when the cognitive tests were
  added, 32% less [14%, 54%]. A clear difference remained.
- **5b. Perceived stress.** It went from -11.3 to -9.0 points when the psychosocial scales were added,
  21% less [-1%, 41%]. The interval includes zero, so this is uncertain.

These percentages describe a change in a statistical model. They do not show that the predictors cause
the age-group difference, and they are not the share of aging that is explained.

### RQ6. How are all the measures connected?

![Networks of partial correlations in young and older adults](results/figures/figure_4.png)

**Figure 4. Links among the eight predictors and the two outcomes in young (a) and older adults (b).**

**How to read it.** Each line is a link between two measures that is left after taking the other eight
measures, sex, education and age into account (a partial correlation, from -1 to +1). Blue links are
positive and orange-brown links are negative. Solid lines pass correction for the 45 pairs tested in
each group and show their value. Dashed lines do not pass it and are only hints. Lines have no
direction and do not mean cause.

**What it shows.** Every solid line joins measures of the same kind: cognitive measures with each other or with
word learning, and psychosocial measures with each other or with stress. No line, solid or dashed, joins verbal learning and perceived stress.

- **6a. Direct links.** In young adults, phonemic fluency was linked to verbal learning (r = .33) and
  to semantic fluency (r = .28), and optimism to less stress (r = -.27). In older adults, only optimism
  and social support were linked (r = .43). No link between a cognitive and a psychosocial measure
  passed correction.
- **6b. Learning and stress: no direct link detected.** r = .02 [-.15, .19] in young adults and
  r = .11 [-.15, .35] in older adults. These intervals still allow weak links, and in older adults
  moderate ones.
- **6c. Between age groups: no difference detected.** All nine intervals for the difference between
  groups include zero.

The links between the predictors and the two outcomes use the same data as RQ2 and RQ3, so they are not
independent confirmation. What the network adds is the direct link between learning and stress (6b) and
the links among the predictors.

The older network has fewer lines partly because the group is half the size, so the two drawings should
not be compared by counting lines. Optimism and stress in older adults is an example: the link is of
similar size (r = -.32) but does not pass correction for 45 pairs, while it does in RQ3, where four
predictors are tested.

Tables: [`network_edges.csv`](results/tables/network_edges.csv),
[`network_cohort_differences.csv`](results/tables/network_cohort_differences.csv).

## Supplementary material

### Figure S1. How stable is the cognitive result in older adults?

![p values for older adults after leaving out one person at a time](results/figures/figure_s1.png)

**Figure S1. Test of the cognitive predictors of word learning in older adults, leaving out one person at a
time.**

**Why it is here.** The answer to RQ2b changed with the people included, so this figure checks whether it
depends on single participants.

**How to read it.** The analysis of 73 older adults was repeated 73 times, leaving out a different person
each time. Each symbol is the p value of one repetition, sorted from lowest to highest. The dashed line is
.05 and the solid line is the result with everyone included (p = .039).

**What it shows.** The p value stayed below .05 in 58 repetitions and went above it in 15, with values from
.012 to .178. Leaving out a single person can be enough to change the conclusion, so the result is treated as
inconclusive and not as a finding.

### Supplementary tables

| Table | What it checks |
|---|---|
| [`cohort_differences_education.csv`](results/tables/cohort_differences_education.csv) | RQ1 among people with Gymnasium education only |
| [`lifestyle_models.csv`](results/tables/lifestyle_models.csv) | RQ1 after adding smoking, alcohol use and a drug screen |
| [`cohort_differences_band.csv`](results/tables/cohort_differences_band.csv) | RQ1 with the person in the 35-40 band counted as young |
| [`learning_ceiling.csv`](results/tables/learning_ceiling.csv) | RQ2: nobody reached the maximum of 80 words, so the test was not too easy |
| [`stress_subscales.csv`](results/tables/stress_subscales.csv) | RQ3 for each part of the stress questionnaire |
| [`network_detectable.csv`](results/tables/network_detectable.csv) | Smallest correlation that each group could detect |

## Limitations

- **One point in time.** The study compares different people of different ages. It cannot show change
  with aging, nor cause and effect.
- **Small older group.** With 70 people, only correlations of about .36 or more are detected with 80%
  power, before correction for several tests (.24 in young adults). "Not detected" does not mean
  "absent".
- **Two types of measure.** Questionnaires tend to go together with questionnaires, and performance tasks
  with performance tasks. Part of the specific patterns may reflect this and not a real separation between
  cognition and emotion. Some questions about optimism, rumination, worries and joy are also similar in
  content.
- **Education.** 55% of the older adults had less than Gymnasium education, against 6% of the young.
  The differences remained among people with Gymnasium education only, but schooling and generation still
  cannot be fully separated from age.
- **An unstable result.** The cognitive result in older adults (2b) depends on who is included.
- **Exploratory analysis.** The study was not preregistered and runs many tests. The findings need
  confirmation in another sample.
- **Measures.** Stress is self-reported and is not a diagnosis. Age is available only in five-year
  bands, and reliability could not be checked because only total scores were used.
- **Who took part.** Relatively healthy volunteers from one German city. The results may not apply to
  clinical groups or other countries.

## Conclusion

**Younger and older adults differed in both outcomes, and the two outcomes were associated with partly
different characteristics.** Older adults recalled fewer words and reported less stress. Verbal learning
went along mainly with phonemic fluency, with clear evidence only in young adults. Perceived stress went
along with psychosocial characteristics in both groups, and optimism was associated with it in both. These
links concern worries, tension and low joy, and were not detected for demands.

The patterns differed between the two outcomes in young adults. In older adults this was clear only for
the psychosocial characteristics. Part of it may come from comparing tests with questionnaires.

No direct link between learning and stress was detected, and no difference between age groups in how the
measures relate to each other. Given the sample size, this does not show that cognition and emotion are
independent, or that the patterns are the same at all ages. The cognitive tests accounted statistically
for about a third of the age-group difference in learning. Most of it remains unexplained.

The full text is in [`manuscript/manuscript.md`](manuscript/manuscript.md).

## Reproduce the study

One command downloads the data, runs the analyses, draws the figures and checks the numbers.

### Step 1. Install Python and Git

You need [Python 3.11](https://www.python.org/downloads/) and [Git](https://git-scm.com/downloads). The
package versions in `requirements.txt` were tested with Python 3.11.

### Step 2. Download this repository

```
git clone https://github.com/tiagosoutorocha-neuro/lemon-verbal-learning-stress.git
cd lemon-verbal-learning-stress
```

Without Git, use **Code > Download ZIP** on GitHub, unzip it and open a terminal in the folder.

### Step 3. Install the packages

Windows (PowerShell):

```powershell
py -3.11 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

macOS or Linux:

```bash
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

### Step 4. Run everything

Windows:

```powershell
.venv\Scripts\python run_all.py
```

macOS or Linux:

```bash
.venv/bin/python run_all.py
```

The 26 data files (about 200 kB) are downloaded only if they are missing, and each is compared with its
checksum. To use a copy you already have, add its folder or zip:

```powershell
.venv\Scripts\python run_all.py --from "D:\data\LEMON_download_package"
```

To ignore copies on your computer and test the download itself, add `--download`.

### Step 5. Check the result

The last two lines should be:

```
142 of 142 manuscript values reproduced
66 of 66 values added later reproduced
```

The first line compares RQ1 to RQ5 with 142 numbers copied by hand from the first manuscript draft. The
second does the same with numbers added to the texts later, including RQ6. Any number that differs is
listed. Tables are in `results/tables/` and figures in `results/figures/`.

### If something goes wrong

| Message | What to do |
|---|---|
| `py` or `python3.11` not found | Install Python 3.11 and open a new terminal |
| `No module named ...` | Repeat step 3 and use the Python inside `.venv`, as in step 4 |
| A data file could not be downloaded | Check the connection, or use `--from` with an earlier download |
| A checksum does not match | The file is damaged or was changed at the source. The run stops so that other data are not analysed by mistake. |

## Files

| Script | Question | Main output in `results/` |
|---|---|---|
| `scripts/00_get_data.py` | | `data/raw/` |
| `scripts/01_prepare_data.py` | | `sample_flow` |
| `scripts/02_cohort_differences.py` | RQ1 | `cohort_differences` |
| `scripts/03_within_cohort.py` | RQ2, RQ3, RQ4c | `within_cohort_*` |
| `scripts/04_slope_comparisons.py` | RQ4a, RQ4b | `slopes_between_*` |
| `scripts/05_attenuation.py` | RQ5 | `attenuation` |
| `scripts/06_sensitivity.py` | Checks for RQ1, RQ2, RQ3, RQ5 | `lifestyle_*`, `older_cognitive_*`, `stress_subscales`, `learning_ceiling`, `delta_r2` |
| `scripts/07_network.py` | RQ6 | `network_edges`, `network_cohort_differences` |
| `scripts/08_figures.py` | | `figures/` |
| `scripts/09_check_results.py` | | printed on screen |

`scripts/common.py` holds the shared functions, `scripts/graphical_abstract.py` the drawing of the summary
image, `docs/` the codebook and the analysis notes,
`reference/` the numbers used by the check, and `manuscript/` the draft.

## Author and citation

Tiago Rocha, [ORCID 0009-0003-0287-1336](https://orcid.org/0009-0003-0287-1336). To cite this
repository, use **Cite this repository** on GitHub, which reads [`CITATION.cff`](CITATION.cff), and cite
the dataset paper below. Questions can be sent as a GitHub issue.

## Data and licence

Babayan, A., Erbey, M., Kumral, D., et al. (2019). A mind-brain-body dataset of MRI, EEG, cognition,
emotion, and peripheral physiology in young and old adults. *Scientific Data, 6*, 180308.
https://doi.org/10.1038/sdata.2018.308

The data come from the
[GWDG server](https://ftp.gwdg.de/pub/misc/MPI-Leipzig_Mind-Brain-Body-LEMON/Behavioural_Data_MPILMBB_LEMON/)
and are not included in this repository. Their terms, shown on
[NITRC](https://www.nitrc.org/projects/mpilmbb/), ask users not to try to identify or contact
participants. The licence in [`LICENSE`](LICENSE) covers the code only.
