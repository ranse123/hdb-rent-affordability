"""
Rent Check SG: can a young renter afford to live here?

Streamlit dashboard for our datathon project. It only reads the small CSVs exported by
notebooks/03_analysis.ipynb (data/clean/dashboard/), so run the notebooks first if that folder is empty.

Run with:  streamlit run app.py
"""
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

DATA = Path(__file__).parent / "data" / "clean"
DASH = DATA / "dashboard"

BLUE, ORANGE, AQUA, GREY = "#257de0", "#f47230", "#00b894", "#9c9c9c"
FLAT_LABELS = {"1-RM": "1-room", "2-RM": "2-room", "3-RM": "3-room", "4-RM": "4-room",
               "5-RM": "5-room", "EXEC": "Executive"}
BAND_ORDER = ["< 400 m", "400-800 m", "800-1,200 m", "> 1,200 m"]

st.set_page_config(page_title="Rent Check SG", page_icon="🏠", layout="wide")


# ------------------------------------------------------------------ data
@st.cache_data
def load():
    d = {
        "wages": pd.read_csv(DATA / "mom_wages_by_age_2025.csv"),
        "town_flat": pd.read_csv(DASH / "town_flat_latest.csv"),
        "town": pd.read_csv(DASH / "town_summary.csv"),
        "monthly": pd.read_csv(DASH / "monthly_trend.csv", parse_dates=["month"]),
        "index": pd.read_csv(DASH / "rent_vs_income_index.csv"),
        "mrt": pd.read_csv(DASH / "mrt_premium.csv"),
        "exits": pd.read_csv(DATA / "mrt_exits.csv"),
        "blocks": pd.read_csv(DASH / "block_map.csv", dtype={"block": str}),
        "district": pd.read_csv(DASH / "private_district.csv"),
        "projects": pd.read_csv(DASH / "private_projects.csv"),
        "dist": pd.read_csv(DASH / "income_dist_25_29_2025.csv"),
    }
    d["young"] = d["wages"][d["wages"]["age_band"] == "25-29"].sort_values("occupation")
    return d


def share_earning_at_least(income, dist):
    """Share of 25-29 year olds earning at least `income` (uniform spread inside each SingStat band)."""
    above = 0.0
    for _, r in dist.iterrows():
        if income <= r["band_lo"]:
            above += r["employed"]
        elif income < r["band_hi"]:
            above += r["employed"] * (r["band_hi"] - income) / (r["band_hi"] - r["band_lo"])
    return above / dist["employed"].sum()


if not (DASH / "town_summary.csv").exists():
    st.error("Dashboard data not found. Please run the three notebooks in notebooks/ first (see README).")
    st.stop()

d = load()

# ------------------------------------------------------------------ sidebar
st.sidebar.title("🏠 Rent Check SG")
st.sidebar.caption("Set up the renter, then explore the tabs.")

st.sidebar.subheader("1. Income")
mode = st.sidebar.radio("Income based on", ["Median of all jobs (age 25-29)", "A specific job", "My own salary"])
young = d["young"]
if mode == "A specific job":
    default_job = "Software developer" if "Software developer" in set(young["occupation"]) else young["occupation"].iloc[0]
    job = st.sidebar.selectbox("Occupation (MOM 2025, age 25-29)", young["occupation"],
                               index=int(np.where(young["occupation"] == default_job)[0][0]))
    gross = float(young.loc[young["occupation"] == job, "gross_wage"].iloc[0])
    income_label = job
elif mode == "My own salary":
    gross = float(st.sidebar.number_input("Gross monthly salary ($)", 1000, 30000, 4000, step=100))
    income_label = "your salary"
else:
    gross = float(young["gross_wage"].median())
    income_label = "median across occupations, age 25-29"

take_home_rate = st.sidebar.slider("Take-home pay as % of gross", 70, 100, 80,
                                   help="80% = after 20% employee CPF (under 55)") / 100
rent_share = st.sidebar.slider("Max share of take-home on rent", 20, 50, 30,
                               help="The common '30% rule'") / 100

st.sidebar.subheader("2. Living arrangement")
arrangement = st.sidebar.radio("I want to...", ["Rent a room", "Rent a whole flat alone", "Share a whole flat with 1 person"])
flat_type = "3-RM"
if arrangement != "Rent a room":
    flat_type = st.sidebar.selectbox("Flat type", ["2-RM", "3-RM", "4-RM", "5-RM", "EXEC"], index=1,
                                     format_func=FLAT_LABELS.get)

take_home = gross * take_home_rate
budget = take_home * rent_share

# ------------------------------------------------------------------ town table for the chosen setup
MIN_N = 20
if arrangement == "Rent a room":
    tt = d["town"][["town", "room_rent", "rentals"]].rename(columns={"room_rent": "my_rent", "rentals": "n"})
    what = "a room (estimated: flat rent ÷ bedrooms)"
else:
    tt = d["town_flat"][d["town_flat"]["flat_type"] == flat_type][["town", "median_rent", "rentals"]]
    tt = tt[tt["rentals"] >= MIN_N].rename(columns={"median_rent": "my_rent", "rentals": "n"})
    if arrangement == "Share a whole flat with 1 person":
        tt["my_rent"] = tt["my_rent"] / 2
        what = f"half of a whole {FLAT_LABELS[flat_type]} flat"
    else:
        what = f"a whole {FLAT_LABELS[flat_type]} flat"

tt["ratio"] = tt["my_rent"] / take_home
tt["affordable"] = tt["my_rent"] <= budget
tt["gap"] = tt["my_rent"] - budget
tt["Town"] = tt["town"].str.title()
tt = tt.sort_values("ratio")

# ------------------------------------------------------------------ header + KPIs
st.title("Can a young renter afford to live here?")
st.markdown(f"Comparing HDB and private rents with what a **25-29 year old** can comfortably spend. "
            f"Income: **{income_label}**. Looking at: **{what}**. Rents are medians of the latest 12 months of HDB approvals.")

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Gross pay", f"${gross:,.0f}")
k2.metric("Take-home pay", f"${take_home:,.0f}")
k3.metric(f"Rent budget ({rent_share:.0%})", f"${budget:,.0f}")
k4.metric("Towns within budget", f"{int(tt['affordable'].sum())} / {len(tt)}")
cheapest = tt.iloc[0]
k5.metric("Cheapest town", cheapest["Town"], f"${cheapest['my_rent']:,.0f} ({cheapest['ratio']:.0%})",
          delta_color="off")

tabs = st.tabs(["📊 Towns", "🗺️ Map", "📈 Trends", "👥 Who can afford it", "🚇 MRT effect", "🏙️ Private condos", "ℹ️ Method & data"])

# ------------------------------------------------------------------ tab 1: towns
with tabs[0]:
    st.subheader("Rent as a share of take-home pay, by town")
    fig = go.Figure(go.Bar(
        x=tt["ratio"], y=tt["Town"], orientation="h",
        marker_color=[BLUE if a else ORANGE for a in tt["affordable"]],
        customdata=np.stack([tt["my_rent"], tt["n"]], axis=1),
        hovertemplate="<b>%{y}</b><br>Rent: $%{customdata[0]:,.0f}<br>Share of take-home: %{x:.0%}"
                      "<br>Based on %{customdata[1]:,} rentals<extra></extra>",
    ))
    fig.add_vline(x=rent_share, line_dash="dash", line_color="#333",
                  annotation_text=f"{rent_share:.0%} limit", annotation_position="top")
    fig.update_layout(height=max(420, 24 * len(tt)), xaxis_tickformat=".0%", yaxis_autorange="reversed",
                      margin=dict(l=10, r=10, t=30, b=10), xaxis_title="Rent ÷ take-home pay")
    st.plotly_chart(fig, width="stretch")
    st.caption("Blue = within your budget, orange = above it.")

    show = tt[["Town", "my_rent", "ratio", "gap", "n"]].rename(columns={
        "my_rent": "Your rent ($)", "ratio": "Share of take-home", "gap": "Over budget by ($)", "n": "Rentals"})
    st.dataframe(show.style.format({"Your rent ($)": "${:,.0f}", "Share of take-home": "{:.0%}",
                                    "Over budget by ($)": "${:,.0f}", "Rentals": "{:,}"}),
                 hide_index=True, width="stretch")

# ------------------------------------------------------------------ tab 2: map
# One point per MRT/LRT station (average of its exits), used as landmarks on the map
def mrt_stations(exits):
    stn = exits.groupby("station", as_index=False)[["latitude", "longitude"]].mean()
    stn["label"] = stn["station"].str.replace(" MRT", "").str.replace(" LRT", "")
    return stn


with tabs[1]:
    st.subheader("Rented HDB blocks (latest 12 months)")
    b = d["blocks"].dropna(subset=["latitude"]).copy()
    c1, c2, c3, c4 = st.columns([2, 2, 2, 1])
    towns = ["All towns"] + sorted(b["town"].str.title().unique())
    pick_town = c1.selectbox("Town", towns)
    colour_by = c2.radio("Colour blocks by", ["Estimated room rent", "Distance to MRT"], horizontal=True)
    background = c3.radio("Background", ["Simple (works offline)", "Street map (needs internet)"], horizontal=True,
                          help="The street map loads OpenStreetMap tiles. If it stays blank, your network or browser "
                               "is blocking the tiles or WebGL, so use the simple view.")
    only_ok = c4.checkbox("Only rooms within budget")
    if pick_town != "All towns":
        b = b[b["town"].str.title() == pick_town]
    if only_ok:
        b = b[b["median_room_rent"] <= budget]

    if b.empty:
        st.info("No blocks match these filters. Try another town or untick the budget filter.")
    else:
        col = "median_room_rent" if colour_by == "Estimated room rent" else "mrt_dist_m"
        col_label = "Room rent ($)" if col == "median_room_rent" else "To MRT (m)"
        b["label"] = b["block"] + " " + b["street_name"].str.title()
        hover = ("<b>%{customdata[0]}</b><br>%{customdata[1]}<br>Flat rent: $%{customdata[2]:,.0f}"
                 "<br>Room rent (est.): $%{customdata[3]:,.0f}<br>Most rented: %{customdata[4]}"
                 "<br>Nearest MRT: %{customdata[5]} (%{customdata[6]:,.0f} m)<br>Rentals: %{customdata[7]}<extra></extra>")
        custom = b[["label", "town", "median_rent", "median_room_rent", "main_flat_type",
                    "nearest_mrt", "mrt_dist_m", "rentals"]].assign(town=lambda x: x["town"].str.title()).values
        # 'Blues' starts at almost white, so skip the palest part so every block stays visible
        scale = [[0, "#9ecae1"], [0.5, "#3182bd"], [1, "#08306b"]]

        # MRT stations inside the area being shown (with a small margin)
        stn = mrt_stations(d["exits"])
        pad = 0.01
        stn = stn[stn["latitude"].between(b["latitude"].min() - pad, b["latitude"].max() + pad)
                  & stn["longitude"].between(b["longitude"].min() - pad, b["longitude"].max() + pad)]
        show_names = pick_town != "All towns"

        if background.startswith("Simple"):
            # plain SVG scatter: no map tiles and no WebGL, so it renders on any laptop / network
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=b["longitude"], y=b["latitude"], mode="markers", name="HDB block",
                marker=dict(size=8 if show_names else 5, color=b[col], colorscale=scale, opacity=0.85,
                            line=dict(width=0.5, color="white"), colorbar=dict(title=col_label)),
                customdata=custom, hovertemplate=hover,
            ))
            fig.add_trace(go.Scatter(
                x=stn["longitude"], y=stn["latitude"], mode="markers+text" if show_names else "markers",
                name="MRT / LRT station", text=stn["label"], textposition="top center",
                textfont=dict(size=11, color="#333"),
                marker=dict(symbol="diamond", size=11 if show_names else 6, color=ORANGE, line=dict(width=1, color="white")),
                hovertemplate="%{text}<extra></extra>",
            ))
            fig.update_xaxes(visible=False)
            # 1 degree of longitude ~ 1 degree of latitude this close to the equator, so lock the aspect ratio
            fig.update_yaxes(visible=False, scaleanchor="x", scaleratio=1)
            fig.update_layout(height=620, margin=dict(l=0, r=0, t=10, b=0), plot_bgcolor="#f4f6f8",
                              legend=dict(orientation="h", y=1.02, x=0), showlegend=True)
        else:
            fig = go.Figure()
            fig.add_trace(go.Scattermap(
                lat=b["latitude"], lon=b["longitude"], mode="markers", name="HDB block",
                marker=dict(size=8, color=b[col], colorscale=scale, opacity=0.85, colorbar=dict(title=col_label)),
                customdata=custom, hovertemplate=hover,
            ))
            fig.add_trace(go.Scattermap(
                lat=stn["latitude"], lon=stn["longitude"], mode="markers", name="MRT / LRT station",
                text=stn["label"], marker=dict(size=12, color=ORANGE), hovertemplate="%{text}<extra></extra>",
            ))
            fig.update_layout(
                map=dict(style="open-street-map", zoom=10.3 if pick_town == "All towns" else 13.5,
                         center=dict(lat=b["latitude"].mean(), lon=b["longitude"].mean())),
                height=620, margin=dict(l=0, r=0, t=10, b=0), legend=dict(orientation="h", y=1.02, x=0),
            )
        st.plotly_chart(fig, width="stretch")
        st.caption(f"{len(b):,} blocks shown (orange diamonds = MRT/LRT stations). Block positions come from the "
                   "NUS HDB3D dataset; new blocks are placed at the nearest block on the same street (see notebook 02).")

# ------------------------------------------------------------------ tab 3: trends
with tabs[2]:
    left, right = st.columns(2)
    with left:
        st.subheader("Median HDB rent per month")
        m = d["monthly"][d["monthly"]["flat_type"].isin(["3-RM", "4-RM", "5-RM"])].copy()
        m["Flat type"] = m["flat_type"].map(FLAT_LABELS)
        fig = px.line(m, x="month", y="median_rent", color="Flat type",
                      color_discrete_sequence=[AQUA, BLUE, ORANGE],
                      labels={"month": "", "median_rent": "Median rent ($)"})
        fig.update_layout(hovermode="x unified", yaxis_tickprefix="$", height=420, legend_title="")
        st.plotly_chart(fig, width="stretch")
    with right:
        st.subheader("Rent vs young income (2010 = 100)")
        idx = d["index"].melt(id_vars="year", var_name="series", value_name="index")
        idx["series"] = idx["series"].map({"hdb_4rm_rent": "HDB 4-room rent", "private_rent_index": "Private rent (URA)",
                                           "income_25_29": "Income, age 25-29"})
        fig = px.line(idx, x="year", y="index", color="series", markers=True,
                      color_discrete_sequence=[BLUE, ORANGE, AQUA], labels={"year": "", "index": "Index"})
        fig.add_hline(y=100, line_dash="dot", line_color=GREY)
        fig.update_layout(hovermode="x unified", height=420, legend_title="")
        st.plotly_chart(fig, width="stretch")
    last = d["index"].iloc[-1]
    st.info(f"From 2010 to 2025, HDB 4-room rents rose **{last['hdb_4rm_rent']-100:.0f}%** while the median income "
            f"of 25-29 year olds rose **{last['income_25_29']-100:.0f}%**. Almost all of the gap opened after 2021.")

# ------------------------------------------------------------------ tab 4: share who can afford
with tabs[3]:
    st.subheader("What share of 25-29 year olds could afford this?")
    st.markdown(f"For each town we work out the gross pay needed so that **{what}** is at most "
                f"{rent_share:.0%} of take-home, then check SingStat's 2025 income distribution for 25-29 year olds.")
    factor = take_home_rate * rent_share
    sh = tt[["Town", "my_rent"]].copy()
    sh["needed_gross"] = sh["my_rent"] / factor
    sh["share"] = sh["needed_gross"].apply(lambda x: share_earning_at_least(x, d["dist"]))
    sh = sh.sort_values("share", ascending=False)
    fig = px.bar(sh, x="Town", y="share", color_discrete_sequence=[BLUE],
                 hover_data={"my_rent": ":$,.0f", "needed_gross": ":$,.0f"},
                 labels={"share": "Share who can afford it", "my_rent": "Rent", "needed_gross": "Gross pay needed"})
    fig.update_layout(yaxis_tickformat=".0%", height=450, xaxis_title="")
    st.plotly_chart(fig, width="stretch")
    your_share = share_earning_at_least(gross, d["dist"])
    st.caption(f"For reference, {your_share:.0%} of 25-29 year olds earn at least ${gross:,.0f} gross a month (SingStat 2025).")

# ------------------------------------------------------------------ tab 5: MRT
with tabs[4]:
    st.subheader("How much more do you pay to live near MRT?")
    st.markdown("Regression of log(rent) on distance band, comparing flats in the **same town, flat type and quarter**. "
                "Bars show the % premium compared with blocks more than 1.2 km from an MRT/LRT exit.")
    mp = d["mrt"].set_index("band").reindex(BAND_ORDER[:-1]).reset_index()
    fig = go.Figure(go.Bar(
        x=mp["band"], y=mp["premium_vs_far"], marker_color=BLUE,
        error_y=dict(type="data", symmetric=False, array=mp["ci_high"] - mp["premium_vs_far"],
                     arrayminus=mp["premium_vs_far"] - mp["ci_low"]),
        text=[f"{v:+.1%}" for v in mp["premium_vs_far"]], textposition="outside",
        hovertemplate="%{x}: %{y:+.1%}<extra></extra>",
    ))
    fig.update_layout(yaxis_tickformat=".0%", height=400, xaxis_title="Distance to nearest exit")
    st.plotly_chart(fig, width="stretch")
    near = float(mp.loc[mp["band"] == "< 400 m", "premium_vs_far"].iloc[0])
    typical = float(tt["my_rent"].median())
    st.info(f"On a typical rent for your setup (${typical:,.0f}), living within 400 m of MRT costs roughly "
            f"**${typical*near:,.0f} more per month** than living more than 1.2 km away.")

# ------------------------------------------------------------------ tab 6: private
with tabs[5]:
    st.subheader("Private condo rents (URA, 2025 Q4)")
    c1, c2 = st.columns(2)
    sqft_1br = c1.slider("Size of a 1-bedroom unit (sq ft)", 350, 800, 500, step=25)
    sqft_3br = c2.slider("Size of a 3-bedroom unit, shared by 3 (sq ft)", 800, 1400, 1000, step=50)
    dist_tbl = d["district"].copy()
    dist_tbl["Room in 3-bed condo"] = dist_tbl["psf_median"] * sqft_3br / 3
    dist_tbl["Whole 1-bed condo"] = dist_tbl["psf_median"] * sqft_1br
    dist_tbl["District"] = "D" + dist_tbl["postal_district"].astype(str).str.zfill(2) + " " + dist_tbl["district_name"]
    dist_tbl = dist_tbl.sort_values("Room in 3-bed condo")
    long = dist_tbl.melt(id_vars=["District", "region"], value_vars=["Room in 3-bed condo", "Whole 1-bed condo"],
                         var_name="Option", value_name="Rent")
    fig = px.bar(long, y="District", x="Rent", color="Option", barmode="group", orientation="h",
                 color_discrete_sequence=[BLUE, ORANGE], hover_data={"region": True, "Rent": ":$,.0f"})
    fig.add_vline(x=budget, line_dash="dash", line_color="#333", annotation_text=f"Your budget ${budget:,.0f}")
    fig.update_layout(height=760, xaxis_tickprefix="$", yaxis_title="", legend_title="")
    st.plotly_chart(fig, width="stretch")
    n_room_ok = int((dist_tbl["Room in 3-bed condo"] <= budget).sum())
    st.caption(f"A condo room is within your budget in {n_room_ok} of {len(dist_tbl)} postal districts. "
               "Unit sizes are assumptions; URA only publishes rent per square foot.")
    with st.expander("Project-level data"):
        pj = d["projects"][["project_name", "postal_district", "region", "psf_p25", "psf_median", "psf_p75", "rental_contracts"]]
        st.dataframe(pj.sort_values("psf_median"), hide_index=True, width="stretch")

# ------------------------------------------------------------------ tab 7: method
with tabs[6]:
    st.subheader("How the numbers are made")
    st.markdown("""
- **Young renter** = aged 25-29. **Income** = MOM Occupational Wage Survey 2025, Table 3, median gross wage for age 25-29.
- **Take-home pay** = gross × 80% (employee CPF). **Affordable** = rent ≤ 30% of take-home (both adjustable in the sidebar).
- **Rents** = median of HDB rental approvals in the latest 12 months, per town and flat type (towns with < 20 rentals for a flat type are hidden).
- **Room rent** = whole-flat rent ÷ bedrooms (1/1/2/3/3/3 for 1-room to Executive). There is no official room rent data, so this is an estimate.
- **Share who can afford** uses SingStat's 2025 gross income bands for employed residents aged 25-29.
- **MRT distance** = straight-line distance from each block to the nearest MRT/LRT exit (LTA).
- **Private** = URA median $psf per project (2025 Q4) × assumed unit size.

**Limitations:** room rents are estimated; straight-line MRT distance is not commute time; HDB rental data only covers
whole-flat rentals approved by HDB; MOM medians are per occupation and not weighted by headcount; private unit sizes are assumed.

**Data:** HDB and LTA datasets via data.gov.sg (Singapore Open Data Licence), URA, MOM, SingStat, NUS Urban Analytics Lab HDB3D.
See our dataset declaration for links, access dates and licences.
""")
