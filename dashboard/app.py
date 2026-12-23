"""Zippto Night Owl — Unit Economics & Experiment Dashboard."""

import plotly.express as px
import streamlit as st

from metrics import compute_kpis, filter_orders, load_orders, summarize_by

st.set_page_config(
    page_title="Zippto Night Owl Dashboard",
    page_icon="🦉",
    layout="wide",
)


@st.cache_data
def get_data():
    return load_orders()


df = get_data()

st.title("Zippto Night Owl — Operations & Unit Economics")
st.caption(
    "Delivered, non-test orders only. Default view shows orders since launch (28 September 2026 onwards)."
)

# ---------------------------------------------------------------------------
# Sidebar filters
# ---------------------------------------------------------------------------
with st.sidebar:
    st.header("Filters")

    since_launch_only = st.checkbox(
        "Since launch only (2026-09-28+)",
        value=True,
        help="Uncheck to include all 16 weeks (pre-launch + post-launch).",
    )

    available_df = df[df["since_launch"].astype(bool)] if since_launch_only else df

    all_cities = sorted(df["city"].cat.categories.tolist())
    selected_cities = st.multiselect("City", options=all_cities, default=all_cities)

    night_day_choice = st.radio(
        "Night / Day",
        options=["All", "night", "day"],
        index=0,
        horizontal=True,
    )
    selected_hour_bands = None if night_day_choice == "All" else [night_day_choice]

    slot_order = [
        "Night (00-03)",
        "Morning (04-11)",
        "Afternoon (12-17)",
        "Evening (18-23)",
    ]
    available_slots = [s for s in slot_order if s in df["time_slot"].cat.categories]
    selected_slots = st.multiselect(
        "Hour band", options=available_slots, default=available_slots
    )

    available_weeks = sorted(available_df["week_start"].unique().tolist())
    selected_weeks = st.multiselect(
        "Week (start date)", options=available_weeks, default=available_weeks
    )

    all_groups = sorted(df["experiment_group"].cat.categories.tolist())
    selected_groups = st.multiselect(
        "Experiment group", options=all_groups, default=all_groups
    )

filtered = filter_orders(
    df,
    since_launch_only=since_launch_only,
    cities=selected_cities,
    hour_bands=selected_hour_bands,
    time_slots=selected_slots,
    weeks=selected_weeks,
    experiment_groups=selected_groups,
)

# ---------------------------------------------------------------------------
# Top KPI cards
# ---------------------------------------------------------------------------
kpis = compute_kpis(filtered)

c1, c2, c3, c4, c5, c6, c7 = st.columns(7)
c1.metric("Orders", f"{kpis['orders']:,}")
c2.metric("GMV", f"₹{kpis['gmv']:,.0f}")
c3.metric("Net GMV", f"₹{kpis['net_gmv']:,.0f}")
c4.metric("AOV", f"₹{kpis['aov']:,.2f}")
c5.metric("Margin / Order", f"₹{kpis['margin_per_order']:,.2f}")
c6.metric("Repeat Rate", f"{kpis['repeat_rate_pct']:.2f}%")
c7.metric("On-Time %", f"{kpis['on_time_pct']:.2f}%")

if filtered.empty:
    st.warning("No orders match the current filter selection.")
    st.stop()

# ---------------------------------------------------------------------------
# Method note (matching notebooks/04_unit_economics.ipynb)
# ---------------------------------------------------------------------------
with st.expander("How margin, net GMV, and night store cost are calculated", expanded=False):
    st.markdown(
        """
- **Scope:** Delivered, non-test orders only (`status == "DELIVERED"` and `is_test == False`).
- **Net GMV:** `GMV − refund_amount` (refunds belong to their original order).
- **Contribution margin per order** (same method as `notebooks/04_unit_economics.ipynb`):
  `22% × (GMV − discount) + delivery_fee − rider_cost (by hour) − ₹7 packaging − night_store_cost`
- **Night store cost:** ₹2,300 per night-enabled store per night since launch (16 night stores × 56 nights = ₹20,60,800 total), split evenly across that city's night orders since launch. Day orders have ₹0 store cost allocated (no day store cost is given).
- **Refunds & margin:** Refunds are not subtracted from contribution margin, matching `notebooks/04_unit_economics.ipynb`.
        """
    )

# ---------------------------------------------------------------------------
# Charts by Week
# ---------------------------------------------------------------------------
st.subheader("Weekly Trends (Night vs Day)")

weekly = summarize_by(filtered, ["week_start", "hour_band"]).sort_values("week_start")

col_w1, col_w2 = st.columns(2)
with col_w1:
    fig_w_orders = px.bar(
        weekly,
        x="week_start",
        y="orders",
        color="hour_band",
        barmode="group",
        title="Delivered Orders by Week",
        labels={"week_start": "Week", "orders": "Orders", "hour_band": "Period"},
        color_discrete_map={"night": "#1f4e79", "day": "#7fb3d5"},
    )
    st.plotly_chart(fig_w_orders, use_container_width=True)

with col_w2:
    fig_w_margin = px.line(
        weekly,
        x="week_start",
        y="margin_per_order",
        color="hour_band",
        markers=True,
        title="Contribution Margin per Order (₹) by Week",
        labels={
            "week_start": "Week",
            "margin_per_order": "Margin / Order (₹)",
            "hour_band": "Period",
        },
        color_discrete_map={"night": "#c0392b", "day": "#27ae60"},
    )
    fig_w_margin.add_hline(y=0, line_dash="dash", line_color="gray")
    st.plotly_chart(fig_w_margin, use_container_width=True)

# ---------------------------------------------------------------------------
# City overview + Drill-down: City -> Store -> Hour
# ---------------------------------------------------------------------------
st.subheader("City Performance & Drill-Down (City → Store → Hour)")

city_summary = summarize_by(filtered, ["city"]).sort_values("orders", ascending=False)

col_c1, col_c2 = st.columns(2)
with col_c1:
    fig_city_orders = px.bar(
        city_summary,
        x="city",
        y="orders",
        color="margin_per_order",
        color_continuous_scale="RdYlGn",
        title="Orders & Margin per Order by City",
        labels={"city": "City", "orders": "Orders", "margin_per_order": "Margin / Order (₹)"},
    )
    st.plotly_chart(fig_city_orders, use_container_width=True)

with col_c2:
    st.dataframe(
        city_summary.style.format(
            {
                "orders": "{:,}",
                "gmv": "₹{:,.0f}",
                "net_gmv": "₹{:,.0f}",
                "aov": "₹{:,.2f}",
                "margin_per_order": "₹{:,.2f}",
                "on_time_pct": "{:.2f}%",
                "repeat_rate_pct": "{:.2f}%",
            }
        ),
        use_container_width=True,
        hide_index=True,
    )

# Level 2: City -> Store
city_options = city_summary["city"].astype(str).tolist()
drill_city = st.selectbox("Drill down into City (to see Stores)", options=city_options)

city_df = filtered[filtered["city"].astype(str) == drill_city]
store_summary = summarize_by(city_df, ["store_id"]).sort_values("orders", ascending=False)

col_s1, col_s2 = st.columns(2)
with col_s1:
    fig_store = px.bar(
        store_summary,
        x="store_id",
        y="margin_per_order",
        color="on_time_pct",
        title=f"Stores in {drill_city}: Margin per Order (₹)",
        labels={
            "store_id": "Store",
            "margin_per_order": "Margin / Order (₹)",
            "on_time_pct": "On-Time %",
        },
        color_continuous_scale="Blues",
    )
    fig_store.add_hline(y=0, line_dash="dash", line_color="gray")
    st.plotly_chart(fig_store, use_container_width=True)

with col_s2:
    st.dataframe(
        store_summary.style.format(
            {
                "orders": "{:,}",
                "gmv": "₹{:,.0f}",
                "net_gmv": "₹{:,.0f}",
                "aov": "₹{:,.2f}",
                "margin_per_order": "₹{:,.2f}",
                "on_time_pct": "{:.2f}%",
                "repeat_rate_pct": "{:.2f}%",
            }
        ),
        use_container_width=True,
        hide_index=True,
    )

# Level 3: Store -> Hour
store_options = store_summary["store_id"].astype(str).tolist()
drill_store = st.selectbox(
    f"Drill down into Store in {drill_city} (to see Hours 00–23)", options=store_options
)

store_df = city_df[city_df["store_id"].astype(str) == drill_store]
hour_summary = summarize_by(store_df, ["hour"]).sort_values("hour")

col_h1, col_h2 = st.columns(2)
with col_h1:
    fig_hour = px.bar(
        hour_summary,
        x="hour",
        y="orders",
        color="margin_per_order",
        color_continuous_scale="RdYlGn",
        title=f"Hourly Orders & Margin for Store {drill_store}",
        labels={"hour": "Hour of Day (IST)", "orders": "Orders", "margin_per_order": "Margin / Order (₹)"},
    )
    fig_hour.update_xaxes(dtick=1)
    st.plotly_chart(fig_hour, use_container_width=True)

with col_h2:
    st.dataframe(
        hour_summary.style.format(
            {
                "orders": "{:,}",
                "gmv": "₹{:,.0f}",
                "net_gmv": "₹{:,.0f}",
                "aov": "₹{:,.2f}",
                "margin_per_order": "₹{:,.2f}",
                "on_time_pct": "{:.2f}%",
                "repeat_rate_pct": "{:.2f}%",
            }
        ),
        use_container_width=True,
        hide_index=True,
    )
