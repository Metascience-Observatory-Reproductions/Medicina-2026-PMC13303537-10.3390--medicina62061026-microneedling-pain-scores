"""Regenerate Table 1 of PMC13303537 from np.random.seed(42) and compare it cell by cell.

Paper: "Pain Scores Associated with Lidocaine-Tetracaine Versus Lidocaine-Prilocaine Topical
Anesthesia During Facial and Cervical Microneedling: A Retrospective Single-Center Observational
Analysis", Medicina 2026, 62(6), 1026. https://doi.org/10.3390/medicina62061026

Table 1 (transcribed in table_1.csv) lists two VAS pain scores, printed to one decimal, for each of
26 patients. One seeded NumPy stream produces both columns, in this order:
  1. normal draws 0-25:  "VAS—Anesderm (Neck, Occlusion)"    = normal(5.5, 0.8), rounded to 0.1
  2. normal draws 26-51: "VAS—Pliaglis (Face, No Occlusion)" = normal(3.2, 0.7), rounded to 0.1

Run:  python replay.py      (NumPy only; writes compare.csv; exits non-zero on any mismatch)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
NECK = "VAS—Anesderm (Neck, Occlusion)"
FACE = "VAS—Pliaglis (Face, No Occlusion)"

# ============================ the generating recipe ============================
np.random.seed(42)                         # NumPy legacy RandomState, seeded once
neck = np.random.normal(5.5, 0.8, 26)      # draws 0-25
face = np.random.normal(3.2, 0.7, 26)      # draws 26-51
generated = {NECK: neck, FACE: face}

# ====================== compare with the published table ======================
published = list(csv.DictReader(open(HERE / "table_1.csv", encoding="utf-8")))
assert len(published) == 26

out = []
tally = {NECK: 0, FACE: 0}
for i, row in enumerate(published):
    line = {"Patient": row["Patient"]}
    for col, values in generated.items():
        g = float(values[i])
        ok = f"{g:.1f}" == row[col]         # the printed cell, one decimal
        tally[col] += ok
        d = float(row[col]) - g
        line[f"{col}_published"] = row[col]
        line[f"{col}_generated"] = repr(g)
        line[f"{col}_diff"] = "0" if d == 0 else f"{d:.2e}"
    out.append(line)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for col, k in tally.items():
    print(f"{col}: {k} of 26 cells reproduced")
ok = sum(tally.values())
print(f"\n{ok} of 52 Table 1 cells reproduced exactly at the printed precision (one decimal).")
sys.exit(0 if ok == 52 else 1)
