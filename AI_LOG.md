# AI log

## Earlier work (date not recorded): Data loading, cleaning and validation (notebooks 01 and 02)
- **What I did:** I loaded and profiled the datasets in Google Colab. I investigated the duplicate order IDs, standardised the city names, identified the test orders, and checked the customer, store and rider references. I wrote the timestamp conversion and created the first canonical dataset myself.
- **What Claude did (review only):** I shared my finished work with Claude. Claude reviewed the Phase 1 and Phase 2 work, checked my implementation, and suggested improvements. Phase 1 had a notebook PASS check, while Phase 2 was reviewed manually because it had no built-in PASS check. Claude did not implement this work.
- **What I did after the review (implementation):** I personally implemented the timestamp fixes, the final canonical dataset, refund handling, the validation checks and the final exports.
- **How it was checked:** Phase 1 (notebook 01) and Phases 3 to 7 (notebook 02) have notebook PASS checks. Phase 2 was reviewed by Claude and has no built-in PASS check. On 2026-12-23 Claude reran notebooks 01 and 02 at my request, and the counts matched: raw rows 340,249, canonical rows 336,547, business rows 335,647.

## 2026-12-23: Fit the starter files into the project structure
- **What AI did:** moved CLAUDE.md, project_brief.txt and .gitignore to the root, the 3 notebooks to `notebooks/`, the data quality report to `reports/`. Changed notebook paths to `../data/raw` and `../data/processed`. Removed the zip steps (2 cells in notebook 01, 1 cell in notebook 02). Added `venv/` and `data/` to `.gitignore`. Merged the two requirements files (the root file already had every package, so nothing was installed). Updated CLAUDE.md.
- **How it was checked:** ran notebooks 01, 02 and 03 in order with the project venv. All built-in checks passed (Phase 1, 3, 4, 5, 6, 7, 8). Counts and results match CLAUDE.md: 340,249 / 336,547 / 335,647 / 316,981 rows; night margin -21.52 (+48.71 before store cost), day 97.17; night orders per user 0.747 vs 0.650 (+14.85%). The report written by notebook 02 is identical to `reports/data_quality_report.md`.
- **Mistake found:** the first run used the system Python 3.12 (`python -m jupyter` started the wrong `jupyter`), which has no duckdb. Notebooks 01 and 03 failed and notebook 02 ran on the wrong Python. Fixed by adding a `zippto-venv` kernel inside `venv/` and using `python -m nbconvert`. All three notebooks were then rerun and the outputs overwritten.

## 2026-12-23: Unit economics (M2)
- **What AI did:** Claude wrote `notebooks/04_unit_economics.ipynb`, which creates `reports/unit_economics.md` and the margin chart. Claude also installed matplotlib 3.11.2 in the venv and added it, with its five dependencies, to `requirements.txt`.
- **How it was checked by AI:** the notebook matches notebook 03 (night -21.52, day 97.17, four city figures), 173,726 orders, and a total night store cost of 2,060,800. After the install, notebook 04 was rerun with the venv and printed "M2 PASSED".
- **My check:** (write what you checked yourself)
