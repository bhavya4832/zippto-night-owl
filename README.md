# Zippto Night Owl

Is midnight to 4 AM delivery worth it? This project answers that with order data from Bengaluru, Mumbai, Gurugram and Hyderabad.

- **Live dashboard:** https://bhavya4832-zippto-night-owl-dashboardapp-begdbf.streamlit.app/
- **CFO memo:** [reports/cfo_memo.md](reports/cfo_memo.md)

## Recommendation

Charge Rs 25 for night delivery. Keep nights in Bengaluru and Mumbai as monitored pilots, and pause them in Gurugram and Hyderabad. The Rs 25 plan is an estimate, not a tested result.

## Key findings

- A night order loses Rs 21.52. A day order earns Rs 97.17.
- Before night store cost, a night order earns Rs 48.71.
- Free delivery raised night orders per user by 14.85% (95% interval 10.1% to 19.9%).
- It lowered night margin per user by Rs 12.48, before store cost.
- The weekly lift faded from 37% in week 1 to about zero in week 8.

## Reports

- [Data quality](reports/data_quality_report.md)
- [12 business questions](reports/answer_table.md)
- [Unit economics](reports/unit_economics.md)
- [Experiment](reports/experiment.md)
- [Rs 25 scenario](reports/scenario_25.md)
- [Bonus: day orders of night users](reports/bonus_day_orders.md)
- [AI use log](AI_LOG.md)

## Folders

- `notebooks/`: exploration, cleaning, business questions, unit economics, experiment
- `sql/`: the 12 queries
- `dashboard/`: the Streamlit app and its data file
- `reports/`: written reports and charts
- `tests/`: environment check

## How to run

Dashboard:

```
pip install -r dashboard/requirements.txt
streamlit run dashboard/app.py
```

Full rebuild (needs the original CSV files in `data/raw/`, which are not in this repo):

```
pip install -r requirements.txt
python run_pipeline.py
```

Note: a rebuild rewrites some files in `reports/`.

## Main assumptions

- Night means 00:00 to 04:00 IST. "Since launch" means from 28 September 2026.
- Margin = 22% of (GMV - discount) + delivery fee - rider cost - Rs 7 packaging - night store cost.
- Night store cost is Rs 2,300 per night-enabled store per night.
- `legacy_pos` timestamps are treated as UTC, and `app` timestamps as IST.
- Refunds are not subtracted from the main margin figures.
