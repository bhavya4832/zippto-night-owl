# AI log: Zippto Night Owl

## What I did myself
- Loaded and explored the data, and investigated duplicate order IDs, city names and test orders.
- Wrote the timestamp conversion, the canonical dataset, refund handling, validation checks and exports.
- Wrote SQL queries 1 to 7.
- Wrote rough drafts of SQL queries 8 to 12.
- Gave a rough outline of what notebooks 04 (unit economics) and 05 (experiment) should do.
- Chose the Rs 25 night fee and drafted the first CFO memo.
- Chose the dashboard design, asked for changes and deployed it on Streamlit.

## Where AI helped
| Tool | Work |
|---|---|
| Claude (chat) | Reviewed my cleaning work, edited the CFO memo, suggested the Rs 25 scenario method, explained the pipeline, fixed the formatting of the reworded reports |
| Claude Code | Wrote notebook 04 (unit economics): margin per order for night and day, by hour band and city, including night store cost, with its report and chart |
| Claude Code | Wrote notebook 05 (experiment): free delivery vs Rs 25 night fee, order lift with confidence interval, margin per user, weekly novelty effect and group balance check, with its report and chart |
| Claude Code | Checked my rough drafts of SQL queries 8 to 12 and wrote the final versions |
| Claude Code | Wrote the rebuild pipeline, the Rs 25 scenario script and the day-order bonus analysis |
| Claude Code | Built the first version of the Streamlit dashboard, then the later changes and redesign |

## How it was checked
### My checks
- Night margin: Rs 48.71 - Rs 70.23 = -Rs 21.52, on a calculator.
- Experiment: night margin per user Rs 27.82 - Rs 40.30 = -Rs 12.48.
- Dashboard: filtered Hyderabad night orders and got -Rs 52.14, matching notebook 04.
- Ran a review notebook from Claude: 27 of 27 checks passed. It did not test the SQL files or the pipeline script.

### Checks run by AI
- Notebook checks and order counts: 340,249 raw, 316,981 delivered.
- All 12 SQL answers matched the notebook answers.
- Dashboard tests passed (8) after the redesign.
- v1.1 data compared with mine: all values match; only the formatting of orders.csv differs.
- Reworded reports compared with the earlier ones: no figures dropped, and the experiment test passed.

## Where AI was wrong
- The first experiment report said every extra order costs more than it earns. In fact an extra free order still earns about Rs 37 before store cost; the loss comes from the fee given up on orders that would have happened anyway.
- AI reported all v1.1 data files as byte-identical. orders.csv is not: its date and number formats differ.
- The first Rs 25 scenario script used a separate ratio for each city, giving Rs 69,344 instead of Rs 63,505.
- The first run of the notebooks used the system Python instead of the project environment, so two notebooks failed.
- The reworded reports had broken tables, missing charts, outdated v1.1 lines and changed week labels that would have failed a test.
- When I asked how to replace the reports on GitHub, Claude built new PDFs I had not asked for. I had them removed.

## Limits
- SQL queries 8 to 12 and notebooks 04 and 05 were finished or written by AI using the same rules. Matching answers show that they agree, not that the rules are right.
