"""Zippto Night Owl dashboard: an airport "night departures" board.

Python (this file and payload.py) works out the numbers.
ui/board.html, ui/board.css and ui/board.js draw them.
"""

from pathlib import Path

import streamlit as st

from metrics import load_orders
from payload import DEFAULT_FILTERS, explore_payload, fixed_payload

UI = Path(__file__).resolve().parent / "ui"

st.set_page_config(page_title="Zippto Night Owl", layout="wide")

# Remove Streamlit's own margins so the board can use the whole window.
st.html("""<style>
[data-testid="stHeader"], [data-testid="stSidebar"] {display: none;}
.block-container {padding: 0 !important; max-width: 100% !important;}
[data-testid="stVerticalBlock"] {gap: 0;}
</style>""")


@st.cache_data
def get_data():
    return load_orders()


@st.cache_data
def get_fixed_payload():
    return fixed_payload(get_data())


# A custom component: our own HTML, CSS and JavaScript inside Streamlit.
board = st.components.v2.component(
    "night_board",
    html=(UI / "board.html").read_text(encoding="utf-8"),
    css=(UI / "board.css").read_text(encoding="utf-8"),
    js=(UI / "board.js").read_text(encoding="utf-8"),
)

# When a filter is clicked, the page sends the new filters back and Python runs again.
saved = st.session_state.get("board") or {}
filters = {**DEFAULT_FILTERS, **(saved.get("filters") or {})}

board(
    data={**get_fixed_payload(), "filters": filters, "explore": explore_payload(get_data(), filters)},
    key="board",
    on_filters_change=lambda: None,
)
