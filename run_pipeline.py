"""Rebuild everything from data/raw/.

Steps:
1. Run notebooks 02, 03, 04, 05 in order (02 writes the cleaned files to data/processed/).
2. Run the 12 SQL queries in sql/ (q01.sql to q12.sql).
3. Save all answers to reports/answers.csv.

Run from anywhere:  python run_pipeline.py   (it always uses the venv Python)
"""
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VENV_PYTHON = ROOT / "venv" / "Scripts" / "python.exe"

# Use the venv, not the system Python: if we were started with another Python, start again with the venv one.
if Path(sys.executable).resolve() != VENV_PYTHON.resolve():
    print("Restarting with the venv Python:", VENV_PYTHON)
    sys.exit(subprocess.run([str(VENV_PYTHON), str(Path(__file__).resolve())]).returncode)

import duckdb
import pandas as pd

NOTEBOOKS = [
    "02_data_cleaning.ipynb",
    "03_business_questions.ipynb",
    "04_unit_economics.ipynb",
    "05_experiment.ipynb",
]
RAW_FILES = ["orders.csv", "customers.csv", "stores.csv", "riders.csv",
             "experiment_assignment.csv", "cost_rider_by_hour.csv", "cost_sheet.json"]

# 0. The raw data must be there. We never write to data/raw/.
for name in RAW_FILES:
    if not (ROOT / "data" / "raw" / name).exists():
        sys.exit(f"Missing raw file: data/raw/{name}")

# A new venv does not have the "zippto-venv" notebook kernel yet. Create it inside venv/.
if not (ROOT / "venv" / "share" / "jupyter" / "kernels" / "zippto-venv" / "kernel.json").exists():
    print("Creating the zippto-venv notebook kernel inside venv/ ...", flush=True)
    subprocess.run([str(VENV_PYTHON), "-m", "ipykernel", "install", "--prefix", str(ROOT / "venv"),
                    "--name", "zippto-venv", "--display-name", "Python (zippto venv)"], check=True)

# 1. Notebooks, one after the other. If one fails, the pipeline stops.
for name in NOTEBOOKS:
    start = time.time()
    print(f"Running {name} ...", flush=True)
    command = [str(VENV_PYTHON), "-m", "nbconvert", "--to", "notebook", "--execute", "--inplace",
               "--ExecutePreprocessor.kernel_name=zippto-venv", "--ExecutePreprocessor.timeout=1800", name]
    result = subprocess.run(command, cwd=ROOT / "notebooks", capture_output=True, text=True)
    if result.returncode != 0:
        print(result.stdout[-3000:])
        print(result.stderr[-3000:])
        sys.exit(f"{name} FAILED")
    print(f"  done in {time.time() - start:.0f} seconds", flush=True)

# 2. The 12 queries. They use paths like data/processed/..., so they run from the project root.
connection = duckdb.connect()
answers = []
for number in range(1, 13):
    query_file = ROOT / "sql" / f"q{number:02d}.sql"
    query_text = query_file.read_text(encoding="utf-8")
    question_text = query_text.splitlines()[0].replace("--", "").strip()   # first line of each file is the question
    result = connection.execute(query_text).df()
    for row in result.itertuples(index=False):
        answers.append({"question": f"Q{number}", "item": row.item, "value": row.value,
                        "question_text": question_text, "query_file": f"sql/{query_file.name}"})
    print(f"Q{number}:", dict(zip(result["item"], result["value"])))

# 3. Save.
answers_table = pd.DataFrame(answers)
answers_table.to_csv(ROOT / "reports" / "answers.csv", index=False)
print("Saved reports/answers.csv with", len(answers_table), "rows")
