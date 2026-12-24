"""Zippto Night Owl dashboard: filters in the sidebar, cards on the page."""

import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from plotly.subplots import make_subplots

from metrics import (
    compute_kpis,
    filter_orders,
    format_money,
    format_rupees,
    format_rupees_exact,
    load_orders,
    load_scenario,
    margin_buildup,
    plan_totals,
    summarize_by,
)

# Night is purple and day is coral in every chart, in light and dark mode.
# These colours can be read on both a white and a dark page.
NIGHT = "#8A6BD1"
DAY = "#F2705A"
# The experiment card compares night orders only, so it uses two purples.
CONTROL = "#BCA9E3"
FREE = NIGHT
# Margin build-up colours. All three can be read on a white and on a dark page.
EARNED = "#2E9E6B"
COST = "#D9962B"
FINAL = "#3B82C4"

st.set_page_config(page_title="Zippto Night Owl", layout="wide")

st.markdown(
    """
<style>
.block-container {padding: 2rem 2rem 3rem;}
/* Streamlit's top bar would cover the title, so it is made see-through. */
[data-testid="stHeader"] {background: transparent;}
h1 {font-size: 1.7rem !important; padding: 0 !important;}
.headline {font-size: 1.35rem; font-weight: 650; line-height: 1.35; margin: 0.25rem 0;
           max-width: 62ch; text-wrap: balance;}
.st-key-card_headline {background: rgba(138, 107, 209, 0.09); border-color: rgba(138, 107, 209, 0.55) !important;}
.kpis {font-variant-numeric: tabular-nums;}
[class*="st-key-card"] {border: 1px solid rgba(128, 128, 140, 0.3); border-radius: 12px;}
.card-title {font-size: 1.02rem; font-weight: 600;}
.card-subtitle {font-size: 0.82rem; opacity: 0.7; margin-bottom: 0.25rem;}
.legend {font-size: 0.78rem; opacity: 0.85;}
.legend span {margin-right: 0.9rem; white-space: nowrap;}
.legend i {display: inline-block; width: 9px; height: 9px; border-radius: 2px; margin-right: 5px;}
.kpis {display: grid; grid-template-columns: repeat(auto-fit, minmax(122px, 1fr)); gap: 0.9rem;
       margin: 0.5rem 0 0.75rem;}
.kpi-label {font-size: 0.8rem; opacity: 0.7;}
.kpi-value {font-size: 1.55rem; font-weight: 600; white-space: nowrap;}
.kpi-split {font-size: 0.8rem; white-space: nowrap;}
.kpi-split i {display: inline-block; width: 9px; height: 9px; border-radius: 2px; margin-right: 5px;}
</style>
""",
    unsafe_allow_html=True,
)


@st.cache_data
def get_data():
    return load_orders()


def card_header(title, subtitle, legend=()):
    """Card title, grey subtitle and a small colour legend."""
    items = "".join(f'<span><i style="background:{colour}"></i>{name}</span>' for name, colour in legend)
    st.markdown(
        f'<div class="card-title">{title}</div>'
        f'<div class="card-subtitle">{subtitle}</div>'
        f'<div class="legend">{items}</div>',
        unsafe_allow_html=True,
    )


def show_chart(fig, height=300):
    """Same plain style for every chart.

    theme="streamlit" lets Streamlit colour the text, background and gridlines
    to match light or dark mode. We only choose the bar and line colours.
    """
    fig.update_layout(height=height, margin=dict(l=10, r=10, t=25, b=10), showlegend=False)
    fig.update_xaxes(automargin=True)
    fig.update_yaxes(automargin=True)
    st.plotly_chart(fig, width="stretch", theme="streamlit", config={"displayModeBar": False})


# Light and dark switch. Python cannot change Streamlit's theme, so this button
# presses the Light or Dark choice inside Streamlit's own menu (top right).
# It also picks Light on a first visit, because Streamlit would otherwise follow
# the computer's setting. The menu names belong to Streamlit 1.69.
THEME_SWITCH = """
<button id="theme-switch" type="button" style="width:100%; padding:0.45rem; cursor:pointer;
    border:1px solid rgba(128,128,140,0.4); border-radius:8px; background:transparent;
    color:inherit; font:inherit;">Switch light / dark</button>
<script>
function chooseTheme(mode) {
  const menu = document.querySelector('[data-testid="stMainMenu"] button');
  if (!menu) return;
  const isOpen = () => document.querySelector('[data-testid^="stMainMenuItem-"]') !== null;
  // Open the menu only if it is closed, pick the theme, then close it if still open.
  if (!isOpen()) menu.click();
  setTimeout(() => {
    const choice = document.querySelector('[data-testid="stMainMenuItem-theme-' + mode + '"]');
    if (choice) choice.click();
    setTimeout(() => { if (isOpen()) menu.click(); }, 200);
  }, 200);
}

function isDark() {
  const colour = getComputedStyle(document.querySelector('.stApp')).backgroundColor;
  const [red, green, blue] = colour.match(/[0-9]+/g).map(Number);
  return red + green + blue < 384;
}

document.getElementById('theme-switch').onclick = () => chooseTheme(isDark() ? 'Light' : 'Dark');

// Our own note in the browser, so Light is forced only on the first visit.
// After that Streamlit remembers the viewer's choice.
if (!localStorage.getItem('zippto-theme-set')) {
  localStorage.setItem('zippto-theme-set', 'yes');
  setTimeout(() => chooseTheme('Light'), 500);
}
</script>
"""


df = get_data()

# ---------------------------------------------------------------------------
# Sidebar filters. An empty box means "all".
# ---------------------------------------------------------------------------
# The reset button adds 1 to this number. Every filter has the number in its key,
# so Streamlit draws them all again with their starting values.
st.session_state.setdefault("reset_count", 0)


def reset_filters():
    st.session_state["reset_count"] += 1


with st.sidebar:
    st.html(THEME_SWITCH, unsafe_allow_javascript=True)
    st.header("Filters")
    n = st.session_state["reset_count"]

    since_launch_only = st.checkbox(
        "Since launch only (28 Sep 2026 onwards)", value=True, key=f"since_{n}"
    )
    selected_cities = st.multiselect(
        "City", sorted(df["city"].cat.categories), placeholder="All cities", key=f"city_{n}"
    )
    night_day_choice = st.radio(
        "Night or day", ["All", "night", "day"], horizontal=True, key=f"period_{n}"
    )
    selected_slots = st.multiselect(
        "Hour band",
        ["Night (00-03)", "Morning (04-11)", "Afternoon (12-17)", "Evening (18-23)"],
        placeholder="All hours",
        key=f"slots_{n}",
    )

    week_source = df[df["since_launch"]] if since_launch_only else df
    all_weeks = sorted(week_source["week_start"].astype(str).unique())
    first_week, last_week = st.select_slider(
        "Week (start date)",
        options=all_weeks,
        value=(all_weeks[0], all_weeks[-1]),
        format_func=lambda week: pd.Timestamp(week).strftime("%d %b"),
        key=f"weeks_{since_launch_only}_{n}",
    )
    selected_weeks = [week for week in all_weeks if first_week <= week <= last_week]

    selected_groups = st.multiselect(
        "Experiment group",
        sorted(df["experiment_group"].cat.categories),
        placeholder="Both groups",
        key=f"group_{n}",
    )

    st.button("Reset filters", on_click=reset_filters, width="stretch")

filtered = filter_orders(
    df,
    since_launch_only=since_launch_only,
    cities=selected_cities,
    hour_bands=None if night_day_choice == "All" else [night_day_choice],
    time_slots=selected_slots,
    weeks=selected_weeks,
    experiment_groups=selected_groups,
)

st.title("Zippto Night Owl")
st.caption("Delivered, non-test orders only. Night is 00:00 to 04:00 IST.")

# The recommendation is for all cities since launch, so the filters do not change it.
launch_night = filter_orders(df, since_launch_only=True, hour_bands=["night"])
night_margin_today = format_rupees(compute_kpis(launch_night)["margin_per_order"])
with st.container(border=True, key="card_headline"):
    st.markdown(
        '<div class="card-subtitle">Recommendation (all cities, since launch)</div>'
        '<div class="headline">Charge ₹25 at night. Keep Bengaluru and Mumbai as monitored pilots. '
        'Pause Gurugram and Hyderabad.</div>'
        f'<div class="card-subtitle">Night margin today: {night_margin_today} per order. '
        'The plan relies on an estimate, not a test.</div>',
        unsafe_allow_html=True,
    )

# ---------------------------------------------------------------------------
# Today vs the Rs 25 plan. Figures come from scenario_25.json, not the filters.
# ---------------------------------------------------------------------------
scenario = load_scenario()
with st.container(border=True, key="card_plan"):
    card_header("Today vs ₹25 plan",
                "All data since launch (eight weeks). The sidebar filters do not change this section.")
    st.markdown(
        "**Estimate, not a test.** It assumes all users order like the control group, which paid "
        "₹25 at night. It ignores daytime orders that may be lost where night delivery is paused."
    )

    st.markdown("Cities that keep night delivery:")
    kept = [
        city
        for column, city in zip(st.columns(len(scenario)), scenario)
        if column.checkbox(city, value=city in ("Bengaluru", "Mumbai"), key=f"keep_{city}")
    ]

    plan_rows = []
    for city, figures in scenario.items():
        keeps = city in kept
        plan_rows.append({
            "City": city,
            "Margin per order today": format_rupees(figures["today_margin_per_order"]),
            "Margin per order at ₹25": (
                format_rupees(figures["plan_margin_per_order"]) if keeps else "Paused"
            ),
            "Night orders today": f"{figures['today_orders']:,}",
            "Night orders estimated": f"{round(figures['plan_orders']):,}" if keeps else "0",
            "Night total today": format_rupees_exact(figures["today_total"]),
            "Night total at ₹25": format_rupees_exact(figures["plan_total"] if keeps else 0),
        })
    plan_table = pd.DataFrame(plan_rows)
    right = {name: st.column_config.Column(alignment="right") for name in plan_table.columns[1:]}
    st.dataframe(plan_table, width="stretch", hide_index=True, column_config=right)

    totals = plan_totals(scenario, kept)
    change = ("+" if totals["change"] > 0 else "") + format_rupees_exact(totals["change"])
    st.markdown(
        '<div class="kpis">'
        + "".join(
            f'<div><div class="kpi-label">{label}</div><div class="kpi-value">{value}</div></div>'
            for label, value in [
                ("Total today", format_rupees_exact(totals["today"])),
                ("Total under the plan", format_rupees_exact(totals["plan"])),
                ("Change", change),
            ]
        )
        + "</div>",
        unsafe_allow_html=True,
    )

if filtered.empty:
    st.warning("No orders match the current filters. Change them or press Reset filters.")
    st.stop()

night = filtered[filtered["hour_band"] == "night"]
day = filtered[filtered["hour_band"] == "day"]

# If the filters leave one side with no orders, its legend entry and KPI line are hidden.
night_day_legend = []
if not night.empty:
    night_day_legend.append(("Night", NIGHT))
if not day.empty:
    night_day_legend.append(("Day", DAY))

# ---------------------------------------------------------------------------
# KPI card
# ---------------------------------------------------------------------------
total_kpis = compute_kpis(filtered)
night_kpis = compute_kpis(night)
day_kpis = compute_kpis(day)

kpi_list = [
    ("Orders", "orders", lambda v: f"{v:,}"),
    ("GMV", "gmv", format_money),
    ("Net GMV", "net_gmv", format_money),
    ("AOV", "aov", format_rupees),
    ("Margin per order", "margin_per_order", format_rupees),
    ("Repeat rate", "repeat_rate_pct", lambda v: f"{v:.2f}%"),
    ("On-time", "on_time_pct", lambda v: f"{v:.2f}%"),
]

# With only one side selected, the line under a figure would repeat the figure itself.
both_sides = not night.empty and not day.empty
if both_sides:
    kpi_note = "Current selection."
else:
    kpi_note = "Current selection: " + ("night" if day.empty else "day") + " orders only."

cells = ""
for label, name, show in kpi_list:
    night_line = day_line = ""
    if both_sides:
        night_line = f'<div class="kpi-split"><i style="background:{NIGHT}"></i>Night {show(night_kpis[name])}</div>'
        day_line = f'<div class="kpi-split"><i style="background:{DAY}"></i>Day {show(day_kpis[name])}</div>'
    cells += (
        f'<div><div class="kpi-label">{label}</div>'
        f'<div class="kpi-value">{show(total_kpis[name])}</div>'
        f'{night_line + day_line if both_sides else ""}</div>'
    )

with st.container(border=True, key="card_kpi"):
    card_header(
        "Key figures",
        f"{kpi_note} Repeat rate is the share of customers with 2 or more orders "
        "in that group of orders.",
        night_day_legend if both_sides else [],
    )
    st.markdown(f'<div class="kpis">{cells}</div>', unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Row 1: weekly orders, weekly margin, night margin by city
# ---------------------------------------------------------------------------
weekly = summarize_by(filtered, ["week_start", "hour_band"])
weekly["week_start"] = weekly["week_start"].astype(str)
weekly = weekly.sort_values("week_start")

col1, col2, col3 = st.columns(3)

with col1, st.container(border=True, key="card_orders", height="stretch"):
    card_header("Orders by week", "Delivered orders, by week start date", night_day_legend)
    fig = go.Figure()
    for band, colour in [("night", NIGHT), ("day", DAY)]:
        part = weekly[weekly["hour_band"] == band]
        if part.empty:
            continue
        fig.add_bar(x=pd.to_datetime(part["week_start"]).dt.strftime("%d %b"), y=part["orders"],
                    name=band, marker_color=colour)
    fig.update_xaxes(type="category", categoryorder="array",
                     categoryarray=[pd.Timestamp(w).strftime("%d %b") for w in selected_weeks])
    show_chart(fig)

with col2, st.container(border=True, key="card_margin_week", height="stretch"):
    card_header("Margin per order by week", "Contribution margin, rupees", night_day_legend)
    fig = go.Figure()
    for band, colour in [("night", NIGHT), ("day", DAY)]:
        part = weekly[weekly["hour_band"] == band]
        if part.empty:
            continue
        fig.add_scatter(x=pd.to_datetime(part["week_start"]).dt.strftime("%d %b"),
                        y=part["margin_per_order"], name=band, mode="lines+markers",
                        line=dict(color=colour, width=2))
    fig.update_xaxes(type="category", categoryorder="array",
                     categoryarray=[pd.Timestamp(w).strftime("%d %b") for w in selected_weeks])
    fig.update_yaxes(rangemode="tozero")
    fig.add_hline(y=0, line_width=1.5, line_color="rgba(128, 128, 140, 0.9)")
    show_chart(fig)
    st.caption(
        "Store cost per night order is averaged over the whole period for each city, "
        "so weekly margins are approximate."
    )

# The city chart uses every filter except City, so all four cities stay visible.
all_city_orders = filter_orders(
    df,
    since_launch_only=since_launch_only,
    hour_bands=None if night_day_choice == "All" else [night_day_choice],
    time_slots=selected_slots,
    weeks=selected_weeks,
    experiment_groups=selected_groups,
)
all_city_night = all_city_orders[all_city_orders["hour_band"] == "night"]

with col3, st.container(border=True, key="card_city", height="stretch"):
    card_header("Night margin per order by city",
                "All four cities, rupees. The City filter only highlights; other filters apply.",
                [] if all_city_night.empty else [("Night", NIGHT)])
    if all_city_night.empty:
        st.caption("No night orders with these filters.")
    else:
        margins = summarize_by(all_city_night, ["city"])
        margins = margins.set_index(margins["city"].astype(str))["margin_per_order"]
        # reindex keeps a city in the chart even if it has no night orders here.
        margins = margins.reindex(sorted(df["city"].cat.categories)).sort_values(ascending=False)
        faded = "rgba(138, 107, 209, 0.3)"
        fig = go.Figure(
            go.Bar(
                x=margins.values,
                y=margins.index,
                orientation="h",
                marker_color=[NIGHT if not selected_cities or city in selected_cities else faded
                              for city in margins.index],
                text=["no orders" if pd.isna(v) else format_rupees(v) for v in margins],
                textposition="outside",
                cliponaxis=False,
            )
        )
        # Leave room beside the bars for the value labels.
        low, high = min(margins.min(), 0), max(margins.max(), 0)
        room = (high - low) * 0.35
        fig.update_xaxes(range=[low - room if low < 0 else 0, high + room if high > 0 else 0],
                         nticks=5)
        fig.add_vline(x=0, line_width=1.5, line_color="rgba(128, 128, 140, 0.9)")
        show_chart(fig)

# ---------------------------------------------------------------------------
# Row 2: margin build-up and the experiment
# ---------------------------------------------------------------------------
col1, col2 = st.columns(2)

with col1, st.container(border=True, key="card_buildup", height="stretch"):
    card_header("Margin build-up per order",
                "Average rupees per order. Costs point left and the parts add up to margin.",
                [("Money earned", EARNED), ("Costs", COST), ("Final margin", FINAL)])
    kind_colours = {
        "Goods margin": EARNED, "Delivery fee": EARNED,
        "Rider": COST, "Packaging": COST, "Store cost": COST,
        "Margin": FINAL,
    }
    sides = [(name, part) for name, part in [("Night", night), ("Day", day)] if not part.empty]
    fig = make_subplots(rows=1, cols=len(sides), shared_yaxes=True, horizontal_spacing=0.08,
                        subplot_titles=[name for name, part in sides])
    # One scale for both panels, so night and day bars can be compared.
    all_parts = [value for name, part in sides for value in margin_buildup(part).values()]
    low, high = min(all_parts + [0]), max(all_parts + [0])
    room = (high - low) * 0.2
    for column, (name, part) in enumerate(sides, start=1):
        parts = margin_buildup(part)
        fig.add_bar(row=1, col=column, x=list(parts.values()), y=list(parts.keys()), name=name,
                    orientation="h", marker_color=[kind_colours[label] for label in parts],
                    text=[f"{round(v)}" for v in parts.values()], textposition="outside",
                    cliponaxis=False)
        fig.add_vline(x=0, row=1, col=column, line_width=1.5, line_color="rgba(128, 128, 140, 0.9)")
    # "reversed" puts the first part (Goods margin) at the top.
    fig.update_yaxes(autorange="reversed")
    fig.update_xaxes(range=[low - room, high + room], nticks=5)
    show_chart(fig, height=340)

with col2, st.container(border=True, key="card_experiment", height="stretch"):
    card_header("Control against free delivery",
                "Night orders only. Margin includes store cost. The per-user test result is in "
                "reports/experiment.md.",
                [] if night.empty else [("Control", CONTROL), ("Free delivery", FREE)])
    if night.empty:
        st.caption("No night orders in this selection.")
    else:
        groups = summarize_by(night, ["experiment_group"])
        groups["experiment_group"] = groups["experiment_group"].astype(str)
        names = groups["experiment_group"].map({"control": "Control", "free_delivery": "Free delivery"})
        colours = groups["experiment_group"].map({"control": CONTROL, "free_delivery": FREE})
        fig = make_subplots(rows=1, cols=2, subplot_titles=["Night orders", "Night margin per order"],
                            horizontal_spacing=0.14)
        fig.add_bar(row=1, col=1, x=names, y=groups["orders"], marker_color=colours,
                    text=[f"{v:,}" for v in groups["orders"]], textposition="outside", cliponaxis=False)
        fig.add_bar(row=1, col=2, x=names, y=groups["margin_per_order"], marker_color=colours,
                    text=[format_rupees(v) for v in groups["margin_per_order"]],
                    textposition="outside", cliponaxis=False)
        fig.update_annotations(font_size=12)
        show_chart(fig, height=340)

# ---------------------------------------------------------------------------
# Drill-down table: city -> store -> hour
# ---------------------------------------------------------------------------
with st.container(border=True, key="card_drill"):
    card_header("Drill-down: city, store, hour",
                "Pick a city to see its stores, then a store to see its hours. "
                "Repeat rate is counted inside each row.")

    pick1, pick2 = st.columns(2)
    city_names = sorted(filtered["city"].astype(str).unique())
    drill_city = pick1.selectbox("City", ["All cities"] + city_names, key=f"drill_city_{n}")

    level, level_label, table_rows = "city", "City", filtered
    if drill_city != "All cities":
        city_rows = filtered[filtered["city"] == drill_city]
        store_names = sorted(city_rows["store_id"].astype(str).unique())
        drill_store = pick2.selectbox("Store", ["All stores"] + store_names,
                                      key=f"drill_store_{n}_{drill_city}")
        level, level_label, table_rows = "store_id", "Store", city_rows
        if drill_store != "All stores":
            level, level_label = "hour", "Hour (IST)"
            table_rows = city_rows[city_rows["store_id"] == drill_store]

    table = summarize_by(table_rows, [level]).sort_values(level)
    table["gmv"] = table["gmv"].map(format_money)
    table["net_gmv"] = table["net_gmv"].map(format_money)
    table = table.rename(columns={
        level: level_label, "orders": "Orders", "gmv": "GMV", "net_gmv": "Net GMV", "aov": "AOV",
        "margin_per_order": "Margin per order", "on_time_pct": "On-time",
        "repeat_rate_pct": "Repeat rate",
    })
    st.dataframe(
        table.style.format({
            "Orders": "{:,}", "AOV": format_rupees, "Margin per order": format_rupees,
            "On-time": "{:.2f}%", "Repeat rate": "{:.2f}%",
        }),
        width="stretch",
        hide_index=True,
        column_config={name: st.column_config.Column(alignment="right") for name in ["GMV", "Net GMV"]},
    )

with st.expander("How margin, net GMV and night store cost are calculated"):
    st.markdown(
        """
- **Scope:** delivered, non-test orders only.
- **Net GMV:** GMV minus refunds (a refund belongs to its original order).
- **Margin per order** (same method as `notebooks/04_unit_economics.ipynb`):
  22% x (GMV - discount) + delivery fee - rider cost by hour - ₹7 packaging - night store cost.
- **Night store cost:** ₹2,300 per night-enabled store per night since launch
  (16 stores x 56 nights = ₹20,60,800), split evenly over that city's night orders since launch.
  Filters do not re-split it. No day store cost is given.
- **Refunds** are not subtracted from margin.
"""
    )
