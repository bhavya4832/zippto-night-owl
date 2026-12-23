# Zippto Night Owl

## Goal
Decide with data whether midnight to 4 AM delivery is worth it (CFO: "nights burn cash"; Growth: "nights build a habit").
The full brief and scoring are in `project_brief.txt`. Deadline: Sunday 27 December 2026, 11:59 PM IST.

## How to work with me
- Explain in simple English. I must be able to explain every line in an AI walkthrough.
- Simple code, plain variable names. Explain each important change.
- Continue from the existing notebooks. Do not restart. Never change the raw data.
- Run code and show the real output before calling anything done.
- Add a short entry to `AI_LOG.md` for each task: what AI did, how it was checked, any mistake found (needed for M7).
- Commit after each finished step. Ask before pushing.

## Project layout
- `notebooks/` the three notebooks. `reports/` written reports. `data/raw/` original CSVs (read only, never edit). `data/processed/` cleaned files written by notebook 02.
- `data/` and `venv/` are in `.gitignore`. Other folders (`src`, `sql`, `dashboard`, `database`, `tests`) are for later steps.
- Packages: one `requirements.txt` in the root (pinned). Check the setup with `venv\Scripts\python.exe tests\test_environment.py`.

## Run order
`01_data_exploration` -> `02_data_cleaning` -> `03_business_questions`, run from the `notebooks/` folder (paths are `../data/raw` and `../data/processed`).
`02` writes the cleaned files to `data/processed/`.
Use the venv, not the system Python. Command, from the project root:
`cd notebooks` then `..\venv\Scripts\python.exe -m nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=zippto-venv 01_data_exploration.ipynb` (same for 02 and 03).
Use `python -m nbconvert`, not `python -m jupyter`, because `jupyter` can start the system Python. The `zippto-venv` kernel lives inside `venv/`. In VS Code or Jupyter, pick "Python (zippto venv)".

## Rebuild everything
`venv\Scripts\python.exe run_pipeline.py` starts from `data/raw/`, runs notebooks 02 to 05, runs `sql/q01.sql` to `q12.sql` and saves `reports/answers.csv`. Q10 and Q11 count from the raw file, the other queries read the cleaned files.

## Done
- Data cleaning and validation. Report: `reports/data_quality_report.md` (notebook 02 also writes a copy to `data/processed/`).
- Raw 340,249 rows; canonical 336,547; business 335,647; delivered 316,981.
- First answers to the 12 questions (notebook 03).
- M2 unit economics: `notebooks/04_unit_economics.ipynb` (prints "M2 PASSED"), report `reports/unit_economics.md`, chart `reports/unit_economics_margin.png`.
- M4 experiment readout: `notebooks/05_experiment.ipynb` (prints "M4 PASSED"), report `reports/experiment.md`, chart `reports/experiment_weekly.png`.

## Rules already decided
- Night = 00:00 to 04:00 IST. Since launch = 2026-09-28 onwards.
- `legacy_pos` timestamps are UTC, `app` timestamps are IST (an assumption; duplicates match after conversion).
- A refund row (`<order_id>-R`, stamped 6 hours later) belongs to its original order.
- Margin = 22% x (gmv - discount) + delivery fee - rider cost by hour - 7 packaging - night store cost.
- Night store cost = 2,300 per night-enabled store per night, spread over that city's night orders.
- No day store cost is given. Refunds are not subtracted from margin (show as a sensitivity).

## Current results (check against notebooks 03, 04, 05)
- Night margin per order -21.52 (about +48.71 before store cost); day 97.17.
- Night orders per assigned user: free delivery 0.747, control 0.650, lift +14.85% (95% CI +10.1% to +19.9%, p<0.001).
- Night margin per assigned user (before store cost): free 27.82, control 40.30, difference -12.48 (CI -14.17 to -10.83). Total margin per user -7.47 (CI -13.77 to -1.20).
- Novelty: weekly lift falls from +37% (week 1) to about 0% (week 8). Conversion barely moved (+0.35 points, not significant).
- Randomisation: sizes fine, but share who ordered before launch (p 0.003) and signup age (p 0.013) are uneven. Adjusting for them does not change the result.
- The experiment changed only the night fee: control paid 25, free group 0. Day fee was 15 for both.

## To do, in order
1. Check the "Dataset" button for v1.1: DONE on 2026-12-23. The data files are byte-identical to `data/raw/`; v1.1 only adds `questions.md` and a README (copy in `data/v1.1_check/`, not committed). No rerun needed.
2. Margin by hour band and city (M2): DONE, see notebook 04.
3. Experiment (M4): DONE, see notebook 05 and `reports/experiment.md`.
4. NEXT: Dashboard (M5): Streamlit is one option. It must read a small committed data file, and filter by city, hour band, week and group with drill-down.
5. Report with the 12 answers, 1-page CFO memo and AI-use note. Public README.
