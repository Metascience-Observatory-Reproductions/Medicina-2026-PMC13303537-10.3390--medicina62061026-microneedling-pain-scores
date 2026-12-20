"""Consistency checks on Table 1 of PMC13303537 that need no random-number generator.

Recomputes every summary the paper reports (Abstract, Sections 3.1-3.6) from the 52 printed
Table 1 values in table_1.csv, and compares the reported statistics with the parameters of the
normal draws that reproduce the table (replay.py: normal(5.5, 0.8) and normal(3.2, 0.7)).

Run:  python checks.py      (NumPy and SciPy)
"""

import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
NECK = "VAS—Anesderm (Neck, Occlusion)"
FACE = "VAS—Pliaglis (Face, No Occlusion)"

rows = list(csv.DictReader(open(HERE / "table_1.csv", encoding="utf-8")))
neck = np.array([float(r[NECK]) for r in rows])
face = np.array([float(r[FACE]) for r in rows])
n = len(rows)
diff = neck - face

print("1. Descriptive statistics recomputed from Table 1 (paper, Section 3.1 and Abstract:")
print("   cervical 5.38 ± 0.75, median 5.30, range 4.0–6.8; facial 3.00 ± 0.63, median 3.00, range 1.8–4.5)")
for name, v in (("cervical (Anesderm)", neck), ("facial (Pliaglis)", face)):
    print(f"   {name}: n = {len(v)}, mean {v.mean():.2f} ± SD {v.std(ddof=1):.2f}, "
          f"median {np.median(v):.2f}, range {v.min():.1f}–{v.max():.1f}")

t = stats.ttest_rel(neck, face)
se = diff.std(ddof=1) / np.sqrt(n)
lo, hi = stats.t.interval(0.95, n - 1, diff.mean(), se)
d = diff.mean() / diff.std(ddof=1)
print("\n2. Paired comparison recomputed from Table 1 (paper, Section 3.2: mean difference 2.38,")
print("   95% CI 1.97–2.80, t(25) = 11.87, p < 0.0001, Cohen's d = 2.33)")
print(f"   mean difference {diff.mean():.2f}, 95% CI {lo:.2f}–{hi:.2f}, t({n - 1}) = {t.statistic:.2f}, "
      f"p = {t.pvalue:.1e}, paired Cohen's d = {d:.2f}")

w = stats.wilcoxon(neck, face)
print("\n3. Wilcoxon signed-rank test on Table 1 (paper: p < 0.0001)")
print(f"   W = {w.statistic:.0f}, p = {w.pvalue:.1e}")

red30 = int(np.sum((neck - face) / neck >= 0.30))
lower = int(np.sum(face < neck))
med_red = 1 - np.median(face) / np.median(neck)
print("\n4. Within-patient counts (paper, Abstract and Section 3.6: 21/26 (81%) with a facial score at")
print("   least 30% lower; Section 3.3: lower facial scores in all 26; Section 3.4: 43% lower median)")
print(f"   facial score at least 30% below cervical: {red30} of {n} ({100 * red30 / n:.0f}%)")
print(f"   facial score below cervical: {lower} of {n}")
print(f"   reduction in median: {100 * med_red:.0f}%")

below = int(np.sum(face < neck.min()))
hf = np.histogram(face, bins=np.arange(0, 11))[0]
hn = np.histogram(neck, bins=np.arange(0, 11))[0]
print("\n5. Distribution statements (paper, Section 3.3: 'no overlap between conditions in 25 of 26")
print("   patients'; Section 3.5: facial mostly 2–4, cervical mostly 5–6 with groups in 4–5 and 6–7,")
print("   no facial score above five, no cervical score below four)")
print(f"   facial scores below the lowest cervical score ({neck.min():.1f}): {below} of {n}")
print("   one-point bins [0,1) ... [9,10):")
print(f"     facial  {hf.tolist()}")
print(f"     cervical {hn.tolist()}")
print(f"   highest facial score {face.max():.1f}; lowest cervical score {neck.min():.1f}")

print("\n6. Normal parameters that reproduce Table 1 (replay.py) against the reported statistics")
for name, v, mu, sd in (("cervical", neck, 5.5, 0.8), ("facial", face, 3.2, 0.7)):
    print(f"   {name}: generator mean {mu} SD {sd}; Table 1 mean {v.mean():.2f} SD {v.std(ddof=1):.2f}")

decimals = sorted({r[c].split(".")[1] for r in rows for c in (NECK, FACE)})
print("\n7. Printed precision: every Table 1 cell has one decimal "
      f"({sum(len(r[c].split('.')[1]) == 1 for r in rows for c in (NECK, FACE))} of {2 * n}); "
      f"last digits used: {', '.join(decimals)}")
