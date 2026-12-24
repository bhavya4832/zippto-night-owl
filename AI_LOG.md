# AI log

## Earlier work (date not recorded): Data loading, cleaning and validation (notebooks 01 and 02)
- **What I did:** I loaded and profiled the datasets in Google Colab. I investigated the duplicate order IDs, standardised the city names, identified the test orders, and checked the customer, store and rider references. I wrote the timestamp conversion and created the first canonical dataset myself.
- **What Claude did (review only):** I shared my finished work with Claude. Claude reviewed the Phase 1 and Phase 2 work, checked my implementation, and suggested improvements. Phase 1 had a notebook PASS check, while Phase 2 was reviewed manually because it had no built-in PASS check. Claude did not implement this work.
- **What I did after the review (implementation):** I personally implemented the timestamp fixes, the final canonical dataset, refund handling, the validation checks and the final exports.
- **How it was checked:** Phase 1 (notebook 01) and Phases 3 to 7 (notebook 02) have notebook PASS checks. Phase 2 was reviewed by Claude and has no built-in PASS check. On 2026-12-23 Claude reran notebooks 01 and 02 at my request, and the counts matched: raw rows 340,249, canonical rows 336,547, business rows 335,647.

## Fit the starter files into the project structure
- **What AI did:** moved CLAUDE.md, project_brief.txt and .gitignore to the root, the 3 notebooks to `notebooks/`, the data quality report to `reports/`. Changed notebook paths to `../data/raw` and `../data/processed`. Removed the zip steps (2 cells in notebook 01, 1 cell in notebook 02). Added `venv/` and `data/` to `.gitignore`. Merged the two requirements files (the root file already had every package, so nothing was installed). Updated CLAUDE.md.
- **How it was checked:** ran notebooks 01, 02 and 03 in order with the project venv. All built-in checks passed (Phase 1, 3, 4, 5, 6, 7, 8). Counts and results match CLAUDE.md: 340,249 / 336,547 / 335,647 / 316,981 rows; night margin -21.52 (+48.71 before store cost), day 97.17; night orders per user 0.747 vs 0.650 (+14.85%). The report written by notebook 02 is identical to `reports/data_quality_report.md`.
- **Mistake found:** the first run used the system Python 3.12 (`python -m jupyter` started the wrong `jupyter`), which has no duckdb. Notebooks 01 and 03 failed and notebook 02 ran on the wrong Python. Fixed by adding a `zippto-venv` kernel inside `venv/` and using `python -m nbconvert`. All three notebooks were then rerun and the outputs overwritten.

## Unit economics (M2)
- **What AI did:** Claude wrote `notebooks/04_unit_economics.ipynb`, which creates `reports/unit_economics.md` and the margin chart. Claude also installed matplotlib 3.11.2 in the venv and added it, with its five dependencies, to `requirements.txt`.
- **How it was checked by AI:** the notebook matches notebook 03 (night -21.52, day 97.17, four city figures), 173,726 orders, and a total night store cost of 2,060,800. After the install, notebook 04 was rerun with the venv and printed "M2 PASSED".
- **My check:** I checked the night contribution margin calculation using a calculator. Night margin before store cost was ₹48.71, and the allocated night store cost was ₹70.23 per order. ₹48.71 − ₹70.23 = −₹21.52, matching the report.

## Experiment readout (M4)
- **What AI did:** Claude wrote `notebooks/05_experiment.ipynb`, which creates `reports/experiment.md` and `reports/experiment_weekly.png`. It uses all 42,000 assigned users (zeros included) and delivered orders only. Confidence intervals come from resampling users (bootstrap, 2,000 times), p-values from shuffling group labels across users (2,000 times), seed 42. It covers the randomisation checks, conversion, night orders per user, AOV, margin per user (without the fixed night store cost), day and total effects, the weekly lift, and a regression that adjusts for pre-launch differences.
- **How it was checked:** the notebook asserts that night orders per user are 0.747 vs 0.650 (+14.85%), that margin before store cost matches M2 (night 48.71, day 97.17), that the order total is 173,726, that the control night fee is 25 and the free group fee is 0, and that every order is counted once per user. A normal Welch t-test gives the same answer as the permutation test. The notebook prints "M4 PASSED".
- **Mistake found:** the first draft of the report said "every extra order costs more than it earns" and "the whole lift is frequency". Both were wrong: an extra free order still earns about Rs 37 before store cost (the loss comes from the Rs 25 fee given up on orders that would have come anyway), and the conversion interval still allows a small rise. Both sentences were corrected. The first run of the report also failed because `to_markdown` needs the `tabulate` package; this was replaced with plain code instead of adding a package. The pre-launch check also showed two uneven checks (share who ordered before launch, p 0.003; signup age, p 0.013), so the regression check was added. The report lists this as a risk.
- **My check:** I checked the night margin per user for both groups in Claude's review notebook. Free delivery was ₹27.82 and control was ₹40.30. ₹27.82 − ₹40.30 = −₹12.48, matching the report.

## 2026-12-23: v1.1 check, 12 SQL queries and the rebuild pipeline
- **What AI did:** downloaded the v1.1 zip into `data/v1.1_check/` and compared every file with `data/raw/` (row counts, columns, contents, sha256). Compared the definitions in v1.1 `questions.md` with notebooks 03 to 05. Wrote `sql/q01.sql` to `sql/q12.sql` (DuckDB, one per question; Q10 and Q11 read the raw `orders.csv`, the others read the cleaned files; cost numbers are read from `cost_sheet.json`, `cost_rider_by_hour.csv` and `stores.csv`). Wrote `run_pipeline.py`, which runs notebooks 02 to 05 with the venv, runs the 12 queries and saves `reports/answers.csv`. Marked the v1.1 check as done in `CLAUDE.md`.
- **How it was checked:** the 7 data files are byte-identical to `data/raw/`; v1.1 only adds `questions.md` and a README. To prove the rebuild works, `data/processed/` was renamed to `data/processed_old/` (kept, not deleted) and the pipeline was run: all 4 notebooks ran, all 7 rebuilt files in `data/processed/` are byte-identical to the old ones. Each SQL answer was put side by side with the notebook 03 answer and all 12 match (Q6 and Q12 also match notebooks 04 and 05): delivered 316,981; night margin -21.52 and day 97.17; Hyderabad worst at -52.14; 3,702 duplicate rows; 102,224 UTC rows; 0.7467 vs 0.6501, lift 14.85%.
- **Mistake found / limit of the check:** no answer differed. But the SQL and the notebook answers were written by the same AI with the same rules, so the match shows that the SQL and the pandas/DuckDB code agree, not that the rules are right. `reports/answers.csv` is ignored by git because `.gitignore` has `*.csv`. The pipeline also rewrites the saved outputs of notebooks 02 to 05, so git shows them as changed (execution metadata only).
- **My check:** I ran Claude's review notebook, and 27 out of 27 checks passed. It recalculates the main results from the raw data. It did not test the repository's SQL files or pipeline script.

## Dashboard (M5)

-**What I did**: I selected the dashboard design from a reference, provided Claude Code with written instructions based on my design, reviewed the screens, suggested improvements, and requested the "Today vs ₹25 plan" section.

-**What AI did**: Claude Code built the initial Streamlit dashboard based on my design requirements. It then redesigned the dashboard based on my suggestions, implemented the updated layout, added a recommendation card, corrected layout issues, and built the "Today vs ₹25 plan" section.

-**Mistake found**: AI identified presentation issues that numerical checks had missed: a wrapped KPI, "-0" for day store cost, and incorrectly formatted axis labels. Claude Code corrected them.

**-How it was checked**: Claude Code independently recalculated the main figures without using the dashboard calculation code and ran the dashboard tests.

-**My check**: I filtered for Hyderabad and night orders. The contribution margin per order was -₹52.14, matching notebook 04.

## CFO memo
-**CFO memo(M6)**: I personally analyzed the data, interpreted the findings, chose the ₹25 fee based on the analysis, and drafted the memo. AI assisted with editing and cross-checking the calculations.

## 2026-12-24: ₹25 night fee scenario
- **What AI did:** the method and the expected figures came from Claude in chat. Claude Code wrote the script, `scenario_25.py`, which creates `reports/scenario_25.md`. It did not change the dashboard, the memo, the existing business logic or `data/raw/`.
- **How it was checked:** the script reproduces the expected margins per order (all -13.49, Bengaluru +7.64, Mumbai -1.11, Gurugram -46.43, Hyderabad -43.29) and the Bengaluru + Mumbai total of ₹63,505. It asserts that the control group's margin before store cost matches `dashboard/metrics.py`.
- **Mistake found:** Claude Code's first version used each city's own "all users / control users" ratio, so the city figures did not match (total ₹69,344). It stopped and reported this. I chose one overall ratio (42,000 / 20,902), and the city-ratio results are shown in the report as a sensitivity check. Both lead to the same decision.
- **My check:** 

## 2026-12-24: Dashboard readability pass
- **What AI did:** Claude Code changed only how `dashboard/app.py` looks: the recommendation card stands out, the margin build-up uses sideways bars with straight labels, night/day figures use normal text with a colour square, money columns are right-aligned, and the weekly margin chart has a zero line. No calculation, filter or data changed.
- **How it was checked:** dashboard tests (6 passed), the app run with All / night / day without errors, and a look in the browser in light mode, dark mode and at phone width.
- **Mistake found:** Claude Code first added a ₹ sign to the weekly margin axis, which made the week labels slant on desktop. It saw this in the browser and removed the sign.

## 2026-12-24: Dashboard redesign, "Night departures"
- **What I decided:** the dashboard is for the CFO and Growth lead. I rejected the first set of looks as too plain, picked the airport board, and asked for it to be less ordinary.
- **What AI did:** Claude Code rebuilt the dashboard as a custom Streamlit component. Python (`payload.py`, using `metrics.py`) does the maths; `ui/board.js` draws it. Figures for the experiment are typed into `experiment.json` from `reports/experiment.md`.
- **How it was checked:** 8 dashboard tests passed, including two new ones (every `experiment.json` weekly figure against the report, and the drill-down down to hours). Filters, drill-down, plan switch and night view were tried in the browser, plus phone width.
- **Mistake found:** Claude Code's first test assumed Mumbai has 4 stores; it has 7 (4 open at night). The browser check also showed the headline breaking inside a word on phones and figures overlapping. All were fixed.

## 2026-12-24: Calmer colours, owl and icons
- **What I decided:** the board was too blue; I asked for an owl that wakes in night view, and icons.
- **What AI did:** Claude Code changed the board to charcoal, drew an original owl (asleep by day, awake and watching the pointer at night) and added Lucide-style icons drawn inline. No calculation changed.
- **How it was checked:** 8 dashboard tests passed, the design checker reported nothing, and the pages were viewed in day view, night view and at phone width.
- **Mistake found:** the first version wrapped "Goods margin" onto two lines. It was seen in the browser and fixed.

## 2026-12-24: Owl in the top bar, plum colours
- **What I decided:** the separate "Night view" button was not needed and the black did not work; the owl should be the switch, in the yellow bar.
- **What AI did:** Claude Code moved the owl into the bar, removed the button, and replaced the charcoal surfaces with white and lilac by day and deep plum at night. No calculation changed.
- **How it was checked:** 8 dashboard tests passed, the design checker reported nothing, day, night and phone views were looked at, and the switch was confirmed by reading the page state.

## 2026-12-24: Softer night view, owl hint, draggable plane
- **What I decided:** day view was right, night view was too dark; people need a hint that the owl switches views; the plane itself should be moved, not a slider under it.
- **What AI did:** Claude Code changed night view to a lighter lavender, added a written message beside the owl, removed the slider and made the plane draggable (arrow keys also work).
- **How it was checked:** 8 dashboard tests passed, the design checker reported nothing, and the plane was dragged in the browser from week 1 to week 5 (figure changed from +37% to +10%).
- **Mistake found:** the first edit script stopped half way, so it was checked and finished by hand. On phones the plane was too small to grab and the chart title was cut off; both were fixed.

## 2026-12-24: New night view colours
- **What I decided:** the night view still looked dark and purple, and was not attractive.
- **What AI did:** Claude Code replaced it with a sea-green evening sky with stars, cream panels and yellow headline tiles. Day view is unchanged. No calculation changed.
- **How it was checked:** 8 dashboard tests passed, the design checker reported nothing, and all four tabs were looked at in night view.
- **Mistake found:** two earlier tries only made the dark surfaces lighter. The problem was the large dark panels, not the shade.

## 2026-12-24: Day/night transition and a livelier Money page
- **What I decided:** switching views should be animated, and the Money page was dull.
- **What AI did:** Claude Code made the new view spread out from the owl while a moon or sun crosses the page. On Money it added a 24-hour clock that can be played, and a break-even lab with sliders for night fee, rider cost and store cost.
- **How it was checked:** the lab shows the known night margin (−₹21.52 all cities, −₹1.77 and −₹17,816 for Bengaluru) before any slider is moved; "break-even fee" gives ₹0.00 margin; 8 dashboard tests passed; day, night and phone views were looked at.
- **Limit to remember:** the lab is arithmetic only and assumes the same number of orders. The sliders' sums are done in `board.js`, unlike the other figures, which come from Python.

## 2026-12-24: City themes and a background sky
- **What I decided:** remove the flying sun and moon, put the hour's sky in the page background, and give each city its own look.
- **What AI did:** Claude Code removed the flying icon (the colour spread stays), moved the Money page's sun or moon into the background, and added colours and an original landmark drawing for each city. No calculation changed.
- **How it was checked:** 8 dashboard tests passed, the design checker reported nothing, and the city looks were viewed in the browser, including one in night view and one at phone width.
