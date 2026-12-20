# Reproducing data in "Pain Scores Associated with Lidocaine-Tetracaine Versus Lidocaine-Prilocaine Topical Anesthesia During Facial and Cervical Microneedling: A Retrospective Single-Center Observational Analysis" with a random number generator

**Summary**

- All 52 pain scores in **Table 1** (26 patients × 2 sites) equal, to the printed one decimal,
  the output of NumPy's legacy generator seeded with 42.
- The recipe is two calls: `np.random.normal(5.5, 0.8, 26)` for the neck (Anesderm) column, then
  `np.random.normal(3.2, 0.7, 26)` for the face (Pliaglis) column, each rounded to one decimal.
- The paper presents the table as "Within-patient VAS pain scores" from a "retrospective analysis
  of medical records"; it does not say that any value was simulated. It states that the analyses
  used "Python (version 3.9) using NumPy and SciPy".
- Every summary statistic and test result the paper reports (means, SDs, medians, ranges, paired
  t-test, 95% CI, Cohen's d, the 21/26 responder count) is recomputed exactly from these 52 values.

**Paper.** Majewska L., Dorosz K., Paciepnik I., Budzyńska A. "Pain Scores Associated with
Lidocaine-Tetracaine Versus Lidocaine-Prilocaine Topical Anesthesia During Facial and Cervical
Microneedling: A Retrospective Single-Center Observational Analysis." *Medicina* 2026; 62(6): 1026.
[doi:10.3390/medicina62061026](https://doi.org/10.3390/medicina62061026) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13303537).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article at
   <https://doi.org/10.3390/medicina62061026> and go to **Table 1**, "Within-patient VAS pain
   scores at the cervical site (Anesderm, occlusion) and the facial site (Pliaglis, no
   occlusion)". It has 26 rows (Patients 1–26) and two value columns, "VAS—Anesderm (Neck,
   Occlusion)" and "VAS—Pliaglis (Face, No Occlusion)". `table_1.csv` in this repository is a
   transcription of that table, so you can check it against the original.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Medicina-2026-PMC13303537-10.3390--medicina62061026-microneedling-pain-scores.git
   cd Medicina-2026-PMC13303537-10.3390--medicina62061026-microneedling-pain-scores
   ```
3. **Install.** You need Python 3. Then:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` (`np.random.seed`), whose stream has not changed
   between NumPy versions. SciPy is needed only for `checks.py`.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   VAS—Anesderm (Neck, Occlusion): 26 of 26 cells reproduced
   VAS—Pliaglis (Face, No Occlusion): 26 of 26 cells reproduced

   52 of 52 Table 1 cells reproduced exactly at the printed precision (one decimal).
   ```
   Success is the last line `52 of 52 ...` and exit status 0. It also writes `compare.csv`, with
   the published value, the exact generated value and their difference for every cell.
5. **Check it by hand, without this repository's code.** Paste into any Python session with NumPy:
   ```python
   import numpy as np
   np.random.seed(42)
   neck = np.random.normal(5.5, 0.8, 26)   # Table 1, Anesderm (neck) column
   face = np.random.normal(3.2, 0.7, 26)   # Table 1, Pliaglis (face) column
   print("neck:", [f"{v:.1f}" for v in neck[:4]])
   print("face:", [f"{v:.1f}" for v in face[:4]])
   ```
   It prints:
   ```
   neck: ['5.9', '5.4', '6.0', '6.7']
   face: ['2.4', '3.5', '2.8', '3.0']
   ```
   | Table 1 cell | printed | snippet |
   |---|---|---|
   | Patient 1, VAS—Anesderm (Neck, Occlusion) | 5.9 | 5.9 |
   | Patient 2, VAS—Anesderm (Neck, Occlusion) | 5.4 | 5.4 |
   | Patient 3, VAS—Anesderm (Neck, Occlusion) | 6.0 | 6.0 |
   | Patient 4, VAS—Anesderm (Neck, Occlusion) | 6.7 | 6.7 |
   | Patient 1, VAS—Pliaglis (Face, No Occlusion) | 2.4 | 2.4 |
   | Patient 2, VAS—Pliaglis (Face, No Occlusion) | 3.5 | 3.5 |

## Table 1

Table 1 lists one VAS pain score per site for each of 26 patients. Caption: "Within-patient VAS
pain scores at the cervical site (Anesderm, occlusion) and the facial site (Pliaglis, no
occlusion)."

What the paper says about these values:

- Study design (2.1. Study Design and Ethical Considerations): "This study is a retrospective
  analysis of medical records from patients who underwent microneedling procedures at a private
  plastic surgery outpatient clinic."
- Patients (2.2. Patient Selection): "We reviewed the medical records of 26 healthy female
  patients aged 34–48 years (mean age 42 ± 4 years) who underwent microneedling treatment on the
  face and neck between January and December 2024."
- Measurement (2.5. Assessment of Anesthetic Efficacy): "Pain was assessed immediately after each
  procedure, as part of routine post-procedure documentation, using a Visual Analog Scale (VAS)
  ranging from 0 (no pain) to 10 (worst pain)" and "A modified VAS recording one decimal place
  was used to allow finer-grained pain assessment."
- Results (3.1. Pain Scores Summary): "Individual scores for all 26 patients are summarized in
  Table 1."
- Software (2.6. Statistical Analysis): "All analyses were performed in Python (version 3.9) using
  NumPy and SciPy."
- Data availability: "The datasets used and analyzed during the current study are available from
  the corresponding author on reasonable request."

No sentence in the article mentions simulated, synthetic, illustrative or example values. The
words "random" and "randomized" appear only about the study design (for example, "the order of
the two products within each session was not randomized").

## Finding

```python
import numpy as np

np.random.seed(42)                         # NumPy legacy RandomState, seeded once

# Table 1, column "VAS—Anesderm (Neck, Occlusion)", Patients 1-26: normal draws 0-25
neck = np.random.normal(5.5, 0.8, 26)

# Table 1, column "VAS—Pliaglis (Face, No Occlusion)", Patients 1-26: normal draws 26-51
face = np.random.normal(3.2, 0.7, 26)

# Printed to one decimal
print("Patient,VAS-Anesderm (Neck),VAS-Pliaglis (Face)")
for patient in range(26):
    print(f"{patient + 1},{neck[patient]:.1f},{face[patient]:.1f}")
```

- **52 of 52 cells reproduced** at the printed precision.
- **Distributions.** Neck column: normal with mean 5.5 and SD 0.8. Face column: normal with mean
  3.2 and SD 0.7. Both are rounded to one decimal; no value is clipped to the 0–10 scale (the
  generated values lie between 1.8 and 6.8).
- **Stream positions.** One seed, one stream: the neck column takes normal draws 0–25 in patient
  order, the face column draws 26–51. No draw is skipped.
- **No derived columns.** Table 1 has no other columns. All statistics in the Results are
  computed from the 52 rounded values (observations 1–5 below).
- The paper does not say that any of these values were simulated.

"How to reproduce" above runs and checks this program.

## Published vs generated values

Built from `compare.csv`; generated values rounded to one decimal as printed.

<table>
<tr><th rowspan="2">Patient</th><th colspan="2">VAS—Anesderm (Neck, Occlusion)</th><th colspan="2">VAS—Pliaglis (Face, No Occlusion)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>5.9</td><td>5.9</td><td>2.4</td><td>2.4</td></tr>
<tr><td>2</td><td>5.4</td><td>5.4</td><td>3.5</td><td>3.5</td></tr>
<tr><td>3</td><td>6.0</td><td>6.0</td><td>2.8</td><td>2.8</td></tr>
<tr><td>4</td><td>6.7</td><td>6.7</td><td>3.0</td><td>3.0</td></tr>
<tr><td>5</td><td>5.3</td><td>5.3</td><td>2.8</td><td>2.8</td></tr>
<tr><td>6</td><td>5.3</td><td>5.3</td><td>4.5</td><td>4.5</td></tr>
<tr><td>7</td><td>6.8</td><td>6.8</td><td>3.2</td><td>3.2</td></tr>
<tr><td>8</td><td>6.1</td><td>6.1</td><td>2.5</td><td>2.5</td></tr>
<tr><td>9</td><td>5.1</td><td>5.1</td><td>3.8</td><td>3.8</td></tr>
<tr><td>10</td><td>5.9</td><td>5.9</td><td>2.3</td><td>2.3</td></tr>
<tr><td>11</td><td>5.1</td><td>5.1</td><td>3.3</td><td>3.3</td></tr>
<tr><td>12</td><td>5.1</td><td>5.1</td><td>1.8</td><td>1.8</td></tr>
<tr><td>13</td><td>5.7</td><td>5.7</td><td>2.3</td><td>2.3</td></tr>
<tr><td>14</td><td>4.0</td><td>4.0</td><td>3.3</td><td>3.3</td></tr>
<tr><td>15</td><td>4.1</td><td>4.1</td><td>3.7</td><td>3.7</td></tr>
<tr><td>16</td><td>5.1</td><td>5.1</td><td>3.3</td><td>3.3</td></tr>
<tr><td>17</td><td>4.7</td><td>4.7</td><td>3.1</td><td>3.1</td></tr>
<tr><td>18</td><td>5.8</td><td>5.8</td><td>3.0</td><td>3.0</td></tr>
<tr><td>19</td><td>4.8</td><td>4.8</td><td>2.2</td><td>2.2</td></tr>
<tr><td>20</td><td>4.4</td><td>4.4</td><td>2.7</td><td>2.7</td></tr>
<tr><td>21</td><td>6.7</td><td>6.7</td><td>2.9</td><td>2.9</td></tr>
<tr><td>22</td><td>5.3</td><td>5.3</td><td>3.9</td><td>3.9</td></tr>
<tr><td>23</td><td>5.6</td><td>5.6</td><td>3.4</td><td>3.4</td></tr>
<tr><td>24</td><td>4.4</td><td>4.4</td><td>2.0</td><td>2.0</td></tr>
<tr><td>25</td><td>5.1</td><td>5.1</td><td>3.4</td><td>3.4</td></tr>
<tr><td>26</td><td>5.6</td><td>5.6</td><td>2.9</td><td>2.9</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **The descriptive statistics in Section 3.1 and the Abstract are those of Table 1.** Recomputed
   from the 52 printed values: cervical mean 5.38 ± SD 0.75, median 5.30, range 4.0–6.8; facial
   3.00 ± 0.63, median 3.00, range 1.8–4.5. Each figure equals the reported one.
2. **The paired test results in Section 3.2 are those of Table 1.** Mean difference 2.38, 95% CI
   1.97–2.80, t(25) = 11.87, paired Cohen's d = 2.33, all equal to the reported values.
3. **Wilcoxon signed-rank test.** W = 0, p = 8.3e-06, consistent with the reported "p < 0.0001".
4. **Within-patient counts.** 21 of 26 (81%) patients have a facial score at least 30% below their
   cervical score, as reported in the Abstract and Section 3.6. The facial score is lower in 26 of
   26 patients (Section 3.3: "observed across all 26 patients"), and the median is 43% lower
   (Section 3.4).
5. **Distribution statements.** 25 of 26 facial scores lie below the lowest cervical score (4.0),
   matching "no overlap between conditions in 25 of 26 patients" (Section 3.3). In one-point bins
   the facial scores fall 1 / 11 / 13 / 1 in [1,2), [2,3), [3,4), [4,5), and the cervical scores
   6 / 15 / 5 in [4,5), [5,6), [6,7), as described in Section 3.5.
6. **The generator's parameters are round numbers near the reported statistics.** The neck column
   is normal(5.5, 0.8) and the face column normal(3.2, 0.7); the table's own statistics are
   5.38 ± 0.75 and 3.00 ± 0.63.
7. **Precision.** All 52 cells have one decimal, and all ten last digits occur.

## Earlier version

A Europe PMC search for the first author's publications on microneedling or the two anaesthetics
returned only this article; no earlier version of Table 1 was found.

## Not explained

- Nothing in Table 1 is unexplained: every cell is reproduced, and the two blocks use consecutive
  stream positions with no gap.
- The paper's other per-patient information (ages, "mean age 42 ± 4 years; range 34–48") is not
  published per patient, so it cannot be compared with any stream.

## Open checks

- Figures 1–4 (bar chart of means ± SD, paired scores, box plot, histogram) are described as
  showing these pain scores. They are raster images in the article and were not compared with
  Table 1 in this repository. Table 1 is a table of the article, not a data file, so no overlay
  was made.
- The underlying records are "available from the corresponding author on reasonable request";
  they were not requested.

## Status

- Found with `rngdetect` version 0.6.1 (Europe PMC table screen, 2026-12-20).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 1 | `np.random.seed(42)`, then `np.random.normal(5.5, 0.8, 26)` | — | 0–25 | 26 of 26 |
| F1B2 | Table 1 | `np.random.seed(42)`, then `np.random.normal(3.2, 0.7, 52)` | — | 26–51 | 26 of 26 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `table_1.csv` | Table 1 of the article, transcribed (26 patients, two VAS columns) |
| `replay.py` | regenerates Table 1 with NumPy (seed 42) and compares every cell; writes `compare.csv` |
| `compare.csv` | published, exact generated value and difference for every cell |
| `checks.py` | recomputes the paper's summaries and tests from Table 1 (no generator) |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "This research received no specific grant from any funding agency in the public, commercial, or not-for-profit sectors."
