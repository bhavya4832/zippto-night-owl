import pandas as pd
import numpy as np
import duckdb
import streamlit
import plotly
import scipy
import statsmodels

print("All libraries imported successfully!")

print("Pandas:", pd.__version__)
print("NumPy:", np.__version__)
print("DuckDB:", duckdb.__version__)
print("Streamlit:", streamlit.__version__)
print("SciPy:", scipy.__version__)
print("Statsmodels:", statsmodels.__version__)

connection = duckdb.connect(":memory:")
result = connection.execute(
    "SELECT 10 + 20 AS result"
).fetchone()

assert result[0] == 30
print("DuckDB test passed!")