import streamlit as st
import pandas as pd
import numpy as np
import re
import plotly.express as px
import plotly.graph_objects as go

# =========================================================
# PAGE CONFIG
# =========================================================
st.set_page_config(
    page_title="Global Mobile Intelligence",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="expanded",
)

# =========================================================
# PREMIUM UI / UX
# =========================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root{
    --navy:#0B1730;
    --navy2:#122A4A;
    --cyan:#13B8D1;
    --cyan2:#6FE6F2;
    --ink:#14243B;
    --muted:#6B7A90;
    --line:#E4EAF2;
    --bg:#F4F7FB;
    --card:#FFFFFF;
}

html, body, [class*="css"]{
    font-family:'Inter',sans-serif;
}
.stApp{
    background:var(--bg);
}
.block-container{
    max-width:1500px;
    padding:1.4rem 2.2rem 3.5rem 2.2rem;
}
#MainMenu, footer{
    visibility:hidden;
}

/* Sidebar */
section[data-testid="stSidebar"]{
    background:linear-gradient(180deg,#09152C 0%,#0E2241 58%,#102B4D 100%);
    border-right:1px solid rgba(255,255,255,.08);
}
section[data-testid="stSidebar"] *{
    color:#EEF6FF !important;
}
section[data-testid="stSidebar"] .stCaption{
    color:#AFC2DA !important;
}
section[data-testid="stSidebar"] .stMultiSelect,
section[data-testid="stSidebar"] .stSelectbox,
section[data-testid="stSidebar"] .stSlider{
    margin-bottom:8px;
}
section[data-testid="stSidebar"] div[data-baseweb="select"] > div{
    background:rgba(255,255,255,.07);
    border:1px solid rgba(255,255,255,.13);
    border-radius:10px;
}
section[data-testid="stSidebar"] div[data-baseweb="select"] span{
    color:#F2F7FF !important;
}
section[data-testid="stSidebar"] .stSlider [data-testid="stTickBar"]{
    color:#B8C8DC;
}
.sidebar-brand{
    padding:8px 2px 20px 2px;
}
.sidebar-logo{
    width:42px;height:42px;border-radius:13px;
    display:inline-flex;align-items:center;justify-content:center;
    background:linear-gradient(135deg,#13B8D1,#6FE6F2);
    color:#07162D;font-size:21px;font-weight:900;
    box-shadow:0 8px 24px rgba(19,184,209,.25);
}
.sidebar-title{
    display:inline-block;vertical-align:top;margin:3px 0 0 10px;
}
.sidebar-title b{font-size:17px;color:#fff;}
.sidebar-title span{display:block;font-size:10px;color:#9FB4CF;letter-spacing:1.5px;text-transform:uppercase;margin-top:2px;}
.filter-label{
    font-size:11px;text-transform:uppercase;letter-spacing:1.4px;
    font-weight:800;color:#91A8C4 !important;margin:18px 0 8px;
}

/* Hero */
.hero{
    position:relative;
    overflow:hidden;
    min-height:255px;
    border-radius:26px;
    padding:34px 38px;
    color:#fff;
    background:
      radial-gradient(circle at 85% 15%,rgba(111,230,242,.20),transparent 28%),
      radial-gradient(circle at 75% 95%,rgba(19,184,209,.20),transparent 32%),
      linear-gradient(125deg,#08152E 0%,#10294A 58%,#087F9F 100%);
    box-shadow:0 22px 55px rgba(11,23,48,.20);
    border:1px solid rgba(255,255,255,.08);
}
.hero:before{
    content:"";
    position:absolute;
    width:340px;height:340px;
    right:-120px;top:-180px;
    border:1px solid rgba(111,230,242,.25);
    border-radius:50%;
}
.hero:after{
    content:"";
    position:absolute;
    width:230px;height:230px;
    right:45px;bottom:-145px;
    border:1px solid rgba(255,255,255,.10);
    border-radius:50%;
}
.hero-content{position:relative;z-index:2;max-width:940px;}
.eyebrow{
    color:#72E7F2;
    font-size:11px;
    font-weight:800;
    letter-spacing:2.2px;
    text-transform:uppercase;
    margin-bottom:10px;
}
.hero h1{
    font-size:38px;
    line-height:1.08;
    letter-spacing:-1.4px;
    margin:0 0 12px;
    font-weight:800;
}
.hero p{
    color:#D9E8F7;
    font-size:14px;
    line-height:1.75;
    max-width:820px;
    margin:0;
}
.hero-pills{display:flex;gap:9px;flex-wrap:wrap;margin-top:22px;}
.pill{
    padding:7px 11px;
    border-radius:999px;
    background:rgba(255,255,255,.08);
    border:1px solid rgba(255,255,255,.12);
    color:#E9F7FF;
    font-size:11px;
    font-weight:700;
}

/* Section */
.section{
    margin-top:27px;
}
.section-head{
    display:flex;
    justify-content:space-between;
    align-items:flex-end;
    gap:20px;
    margin-bottom:12px;
}
.section-title{
    color:var(--ink);
    font-size:20px;
    font-weight:800;
    letter-spacing:-.4px;
    margin:0;
}
.section-sub{
    color:var(--muted);
    font-size:12px;
    margin:4px 0 0;
}
.section-tag{
    font-size:10px;
    font-weight:800;
    color:#087F9F;
    background:#E8F9FC;
    border:1px solid #C9EFF5;
    border-radius:999px;
    padding:6px 10px;
    white-space:nowrap;
}

/* KPI */
.kpi{
    background:rgba(255,255,255,.94);
    border:1px solid var(--line);
    border-radius:18px;
    min-height:126px;
    padding:19px 20px;
    box-shadow:0 10px 30px rgba(20,44,77,.06);
    position:relative;
    overflow:hidden;
}
.kpi:after{
    content:"";
    position:absolute;
    right:-30px;top:-30px;
    width:90px;height:90px;
    border-radius:50%;
    background:rgba(19,184,209,.07);
}
.kpi-icon{
    width:34px;height:34px;
    display:flex;align-items:center;justify-content:center;
    border-radius:10px;
    background:#EAF9FC;
    color:#087F9F;
    font-size:16px;
    margin-bottom:10px;
}
.kpi-label{
    color:#748197;
    text-transform:uppercase;
    letter-spacing:1px;
    font-size:10px;
    font-weight:800;
}
.kpi-value{
    color:var(--ink);
    font-size:25px;
    font-weight:800;
    letter-spacing:-.7px;
    margin-top:4px;
}
.kpi-note{
    color:#8996A8;
    font-size:10px;
    margin-top:3px;
}

/* Cards around charts */
.chart-card{
    background:#fff;
    border:1px solid var(--line);
    border-radius:18px;
    padding:14px 16px 8px;
    box-shadow:0 10px 30px rgba(20,44,77,.045);
}
.chart-card h4{
    margin:0 0 2px;
    color:var(--ink);
    font-size:14px;
}
.chart-card p{
    margin:0 0 5px;
    color:var(--muted);
    font-size:10px;
}

/* Insights */
.finding{
    background:#fff;
    border:1px solid var(--line);
    border-left:4px solid var(--cyan);
    border-radius:14px;
    padding:14px 16px;
    margin-bottom:9px;
    box-shadow:0 7px 22px rgba(20,44,77,.04);
}
.finding .num{
    color:#087F9F;
    font-weight:900;
    font-size:12px;
    margin-right:8px;
}
.finding .txt{
    color:#35465D;
    font-size:12px;
    line-height:1.55;
}
.finding b{color:var(--ink);}

/* Tabs */
.stTabs [data-baseweb="tab-list"]{
    gap:7px;
    background:#EAF0F6;
    padding:5px;
    border-radius:13px;
    width:fit-content;
}
.stTabs [data-baseweb="tab"]{
    border-radius:9px;
    padding:8px 16px;
    color:#637289;
    font-weight:700;
    font-size:12px;
}
.stTabs [aria-selected="true"]{
    background:#fff !important;
    color:#0B1730 !important;
    box-shadow:0 4px 13px rgba(20,44,77,.08);
}

/* Dataframe */
div[data-testid="stDataFrame"]{
    border:1px solid var(--line);
    border-radius:15px;
    overflow:hidden;
}

/* Buttons */
.stButton button{
    border-radius:10px;
    font-weight:700;
}
.stDownloadButton button{
    border-radius:10px;
    font-weight:700;
}

/* Mobile */
@media (max-width: 900px){
    .block-container{padding:1rem 1rem 3rem;}
    .hero{padding:25px 23px;min-height:230px;}
    .hero h1{font-size:29px;}
    .section-head{align-items:flex-start;}
}
</style>
""", unsafe_allow_html=True)


# =========================================================
# DATA
# =========================================================
@st.cache_data
def load_data():
    raw = pd.read_csv(
        "Global_Mobile_Phone_Specifications_and_Prices_2026.csv",
        low_memory=False
    )

    def first_number(value):
        if pd.isna(value):
            return np.nan
        text = str(value).replace(",", "")
        match = re.search(r"\d+(?:\.\d+)?", text)
        return float(match.group()) if match else np.nan

    df = pd.DataFrame({
        "Name": raw["Name"],
        "Price": raw["Price"].apply(first_number),
        "Rating": pd.to_numeric(raw["Rating"], errors="coerce"),
        "Battery_mAh": raw["Battery_Capacity"].apply(first_number),
        "Display_inches": raw["Display_Size"].apply(first_number),
        "Weight_g": raw["Body_Weight"].apply(first_number),
        "RAM_GB": raw["Memory_RAM"].apply(first_number),
        "Storage_GB": raw["Memory_Internal"].apply(first_number),
        "Brand": raw["General_Brand"],
        "Device_Type": raw["General_Device"],
        "Released": raw["Released"],
    })

    df["Release_Date"] = pd.to_datetime(df["Released"], errors="coerce")
    df["Release_Year"] = df["Release_Date"].dt.year
    df = df[df["Name"].notna()].copy()
    return df


df = load_data()


# =========================================================
# SIDEBAR
# =========================================================
with st.sidebar:
    st.markdown("""
    <div class="sidebar-brand">
        <span class="sidebar-logo">⌁</span>
        <span class="sidebar-title">
            <b>Mobile IQ</b>
            <span>EDA Dashboard</span>
        </span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="filter-label">Device type</div>', unsafe_allow_html=True)
    device_options = sorted(df["Device_Type"].dropna().unique().tolist())
    selected_devices = st.multiselect(
        "Device type",
        device_options,
        default=device_options,
        label_visibility="collapsed"
    )

    st.markdown('<div class="filter-label">Brand</div>', unsafe_allow_html=True)
    brand_options = sorted(df["Brand"].dropna().value_counts().head(30).index.tolist())
    selected_brands = st.multiselect(
        "Brand (top 30)",
        brand_options,
        default=brand_options,
        label_visibility="collapsed"
    )

    st.markdown('<div class="filter-label">Price range</div>', unsafe_allow_html=True)
    price_min = int(np.nanmin(df["Price"]))
    price_max = int(np.nanmax(df["Price"]))
    selected_price = st.slider(
        "Price range",
        min_value=price_min,
        max_value=price_max,
        value=(price_min, price_max),
        step=100,
        format="৳%d",
        label_visibility="collapsed"
    )

    st.markdown("---")
    st.markdown(
        '<div style="font-size:10px;color:#9FB4CF;line-height:1.7">'
        '<b>TIP</b><br>Use the filters to turn the dashboard into a focused market segment analysis.'
        '</div>',
        unsafe_allow_html=True
    )


# =========================================================
# FILTER
# =========================================================
filtered = df[
    df["Device_Type"].isin(selected_devices)
    & df["Brand"].isin(selected_brands)
    & df["Price"].between(selected_price[0], selected_price[1], inclusive="both")
].copy()


# =========================================================
# HERO
# =========================================================
st.markdown("""
<div class="hero">
  <div class="hero-content">
    <div class="eyebrow">GLOBAL MOBILE MARKET • 2026 DATASET</div>
    <h1>Global Mobile Intelligence</h1>
    <p>
      An interactive exploration of mobile-phone prices, brands, device categories
      and hardware specifications — designed to turn a large specification dataset
      into clear, decision-ready insights.
    </p>
    <div class="hero-pills">
      <span class="pill">📱 6,620 records</span>
      <span class="pill">📊 Exploratory analysis</span>
      <span class="pill">⚡ Interactive filters</span>
      <span class="pill">◈ Plotly analytics</span>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)


# =========================================================
# KPI CARDS
# =========================================================
def money(v):
    return "N/A" if pd.isna(v) else f"৳{v:,.0f}"

def number(v):
    return "N/A" if pd.isna(v) else f"{v:,.0f}"

c1, c2, c3, c4 = st.columns(4)

kpis = [
    ("◉", "Products", f"{len(filtered):,}", "Filtered records"),
    ("◈", "Average price", money(filtered["Price"].mean()), "Mean listed price"),
    ("★", "Median rating", f"{filtered['Rating'].median():.1f}/5" if filtered["Rating"].notna().any() else "N/A", "Customer rating"),
    ("⚡", "Median battery", f"{number(filtered['Battery_mAh'].median())} mAh", "Battery capacity"),
]

for col, (icon, label, value, note) in zip([c1,c2,c3,c4], kpis):
    with col:
        st.markdown(
            f"""
            <div class="kpi">
              <div class="kpi-icon">{icon}</div>
              <div class="kpi-label">{label}</div>
              <div class="kpi-value">{value}</div>
              <div class="kpi-note">{note}</div>
            </div>
            """,
            unsafe_allow_html=True
        )


# =========================================================
# TABS
# =========================================================
tab1, tab2, tab3, tab4 = st.tabs([
    "Overview",
    "Market & Pricing",
    "Specifications",
    "Data Explorer"
])


# ---------------------------------------------------------
# TAB 1 — OVERVIEW
# ---------------------------------------------------------
with tab1:
    st.markdown("""
    <div class="section">
      <div class="section-head">
        <div>
          <div class="section-title">Market overview</div>
          <div class="section-sub">A quick view of the distribution, device mix and leading brands.</div>
        </div>
        <span class="section-tag">OVERVIEW</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

    a, b = st.columns([1.15, .85])

    with a:
        chart = filtered.dropna(subset=["Price"])
        fig = px.histogram(
            chart,
            x="Price",
            nbins=45,
            marginal="box",
            title="Price distribution",
            labels={"Price":"Price (৳)", "count":"Products"},
        )
        fig.update_traces(marker_line_width=0)
        fig.update_layout(
            height=390,
            margin=dict(l=20,r=20,t=55,b=20),
            paper_bgcolor="white",
            plot_bgcolor="white",
            font=dict(family="Inter", color="#34465D"),
            title_font=dict(size=15,color="#14243B"),
            xaxis=dict(showgrid=True,gridcolor="#EEF2F7"),
            yaxis=dict(showgrid=True,gridcolor="#EEF2F7"),
        )
        st.plotly_chart(fig, use_container_width=True)

    with b:
        device_counts = filtered["Device_Type"].value_counts().reset_index()
        device_counts.columns = ["Device_Type","Count"]
        fig = px.bar(
            device_counts,
            x="Count", y="Device_Type",
            orientation="h",
            title="Device mix",
            labels={"Count":"Products","Device_Type":""},
        )
        fig.update_traces(marker_color="#13B8D1")
        fig.update_layout(
            height=390,
            margin=dict(l=20,r=20,t=55,b=20),
            paper_bgcolor="white",
            plot_bgcolor="white",
            font=dict(family="Inter",color="#34465D"),
            title_font=dict(size=15,color="#14243B"),
            xaxis=dict(showgrid=True,gridcolor="#EEF2F7"),
            yaxis=dict(showgrid=False),
        )
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("""
    <div class="section">
      <div class="section-head">
        <div>
          <div class="section-title">Top brands</div>
          <div class="section-sub">Brands with the highest number of listed products in the selected segment.</div>
        </div>
        <span class="section-tag">UNIVARIATE</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

    brand_counts = filtered["Brand"].value_counts().head(12).reset_index()
    brand_counts.columns = ["Brand","Count"]
    fig = px.bar(
        brand_counts,
        x="Count", y="Brand",
        orientation="h",
        text="Count",
        title="Top 12 brands by product count",
        labels={"Count":"Products","Brand":""},
    )
    fig.update_traces(marker_color="#0B1730", textposition="outside")
    fig.update_layout(
        height=470,
        margin=dict(l=20,r=50,t=55,b=25),
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(family="Inter",color="#34465D"),
        title_font=dict(size=15,color="#14243B"),
        xaxis=dict(showgrid=True,gridcolor="#EEF2F7"),
        yaxis=dict(showgrid=False),
    )
    st.plotly_chart(fig, use_container_width=True)


# ---------------------------------------------------------
# TAB 2 — MARKET & PRICING
# ---------------------------------------------------------
with tab2:
    st.markdown("""
    <div class="section">
      <div class="section-head">
        <div>
          <div class="section-title">Market & pricing intelligence</div>
          <div class="section-sub">Explore how price behaves across categories and specifications.</div>
        </div>
        <span class="section-tag">BIVARIATE</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

    a,b = st.columns(2)

    with a:
        scatter = filtered[["Battery_mAh","Price","Brand","Device_Type","Name"]].dropna()
        if len(scatter) > 2200:
            scatter = scatter.sample(2200, random_state=42)

        fig = px.scatter(
            scatter,
            x="Battery_mAh",
            y="Price",
            color="Device_Type",
            hover_name="Name",
            hover_data=["Brand"],
            opacity=.72,
            title="Battery capacity vs price",
            labels={"Battery_mAh":"Battery (mAh)","Price":"Price (৳)","Device_Type":"Device type"},
        )
        fig.update_layout(
            height=500,
            margin=dict(l=20,r=20,t=55,b=25),
            paper_bgcolor="white",
            plot_bgcolor="white",
            font=dict(family="Inter",color="#34465D"),
            title_font=dict(size=15,color="#14243B"),
            xaxis=dict(showgrid=True,gridcolor="#EEF2F7"),
            yaxis=dict(showgrid=True,gridcolor="#EEF2F7"),
            legend=dict(orientation="h",y=-.2)
        )
        st.plotly_chart(fig, use_container_width=True)

        if len(scatter) >= 2:
            corr = scatter["Battery_mAh"].corr(scatter["Price"])
            st.info(f"**Pearson correlation:** {corr:.2f} — this indicates association, not causation.")

    with b:
        box = filtered.dropna(subset=["Device_Type","Price"])
        fig = px.box(
            box,
            x="Device_Type",
            y="Price",
            points=False,
            title="Price comparison by device type",
            labels={"Device_Type":"Device type","Price":"Price (৳)"},
        )
        fig.update_traces(marker_color="#13B8D1")
        fig.update_layout(
            height=500,
            margin=dict(l=20,r=20,t=55,b=25),
            paper_bgcolor="white",
            plot_bgcolor="white",
            font=dict(family="Inter",color="#34465D"),
            title_font=dict(size=15,color="#14243B"),
            xaxis=dict(showgrid=False,tickangle=-18),
            yaxis=dict(showgrid=True,gridcolor="#EEF2F7"),
        )
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("""
    <div class="section">
      <div class="section-head">
        <div>
          <div class="section-title">Release activity</div>
          <div class="section-sub">Number of listed products by release year.</div>
        </div>
        <span class="section-tag">TREND</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

    years = (
        filtered["Release_Year"]
        .dropna()
        .astype(int)
        .value_counts()
        .sort_index()
        .reset_index()
    )
    years.columns = ["Release_Year","Count"]

    fig = px.area(
        years,
        x="Release_Year",
        y="Count",
        markers=True,
        title="Products by release year",
        labels={"Release_Year":"Release year","Count":"Products"},
    )
    fig.update_traces(line_color="#13B8D1", fillcolor="rgba(19,184,209,.15)")
    fig.update_layout(
        height=410,
        margin=dict(l=20,r=20,t=55,b=25),
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(family="Inter",color="#34465D"),
        title_font=dict(size=15,color="#14243B"),
        xaxis=dict(showgrid=False),
        yaxis=dict(showgrid=True,gridcolor="#EEF2F7"),
    )
    st.plotly_chart(fig, use_container_width=True)


# ---------------------------------------------------------
# TAB 3 — SPECIFICATIONS
# ---------------------------------------------------------
with tab3:
    st.markdown("""
    <div class="section">
      <div class="section-head">
        <div>
          <div class="section-title">Hardware specification profile</div>
          <div class="section-sub">Compare the numeric characteristics of devices in the filtered dataset.</div>
        </div>
        <span class="section-tag">SPECS</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

    a,b = st.columns(2)

    with a:
        fig = px.histogram(
            filtered.dropna(subset=["Battery_mAh"]),
            x="Battery_mAh",
            nbins=35,
            title="Battery capacity distribution",
            labels={"Battery_mAh":"Battery capacity (mAh)","count":"Products"},
        )
        fig.update_traces(marker_color="#13B8D1")
        fig.update_layout(
            height=430,
            margin=dict(l=20,r=20,t=55,b=25),
            paper_bgcolor="white",
            plot_bgcolor="white",
            font=dict(family="Inter",color="#34465D"),
            title_font=dict(size=15,color="#14243B"),
            xaxis=dict(showgrid=True,gridcolor="#EEF2F7"),
            yaxis=dict(showgrid=True,gridcolor="#EEF2F7"),
        )
        st.plotly_chart(fig, use_container_width=True)

    with b:
        corr_cols = [
            "Price","Rating","Battery_mAh","Display_inches",
            "Weight_g","RAM_GB","Storage_GB"
        ]
        corr = filtered[corr_cols].corr()

        fig = go.Figure(
            data=go.Heatmap(
                z=corr.values,
                x=corr.columns,
                y=corr.columns,
                zmin=-1,
                zmax=1,
                colorscale=[
                    [0.0,"#163B63"],
                    [0.5,"#F8FBFD"],
                    [1.0,"#13B8D1"]
                ],
                text=np.round(corr.values,2),
                texttemplate="%{text}",
                hovertemplate="%{y} × %{x}<br>Correlation: %{z:.2f}<extra></extra>",
            )
        )
        fig.update_layout(
            title="Numeric correlation matrix",
            height=430,
            margin=dict(l=20,r=20,t=55,b=25),
            paper_bgcolor="white",
            font=dict(family="Inter",color="#34465D"),
            title_font=dict(size=15,color="#14243B"),
        )
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("""
    <div class="section">
      <div class="section-head">
        <div>
          <div class="section-title">Specification comparison</div>
          <div class="section-sub">Median specification values across device categories.</div>
        </div>
        <span class="section-tag">COMPARISON</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

    compare = (
        filtered.groupby("Device_Type", dropna=True)
        [["Battery_mAh","RAM_GB","Storage_GB","Display_inches","Weight_g"]]
        .median()
        .reset_index()
    )

    metric_choice = st.selectbox(
        "Choose specification",
        ["Battery_mAh","RAM_GB","Storage_GB","Display_inches","Weight_g"],
        format_func=lambda x: {
            "Battery_mAh":"Battery capacity (mAh)",
            "RAM_GB":"RAM (GB)",
            "Storage_GB":"Storage (GB)",
            "Display_inches":"Display size (inches)",
            "Weight_g":"Weight (g)"
        }[x]
    )

    fig = px.bar(
        compare.sort_values(metric_choice),
        x=metric_choice,
        y="Device_Type",
        orientation="h",
        text=metric_choice,
        title=f"Median {metric_choice.replace('_',' ')} by device type",
        labels={metric_choice:"Median value","Device_Type":""},
    )
    fig.update_traces(marker_color="#0B1730", textposition="outside")
    fig.update_layout(
        height=430,
        margin=dict(l=20,r=50,t=55,b=25),
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(family="Inter",color="#34465D"),
        title_font=dict(size=15,color="#14243B"),
        xaxis=dict(showgrid=True,gridcolor="#EEF2F7"),
        yaxis=dict(showgrid=False),
    )
    st.plotly_chart(fig, use_container_width=True)


# ---------------------------------------------------------
# TAB 4 — DATA EXPLORER
# ---------------------------------------------------------
with tab4:
    st.markdown("""
    <div class="section">
      <div class="section-head">
        <div>
          <div class="section-title">Data explorer</div>
          <div class="section-sub">Inspect the cleaned dataset behind the visual analysis.</div>
        </div>
        <span class="section-tag">RAW DATA</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

    d1,d2,d3 = st.columns(3)
    d1.metric("Filtered rows", f"{len(filtered):,}")
    d2.metric("Columns", f"{filtered.shape[1]:,}")
    d3.metric("Missing cells", f"{int(filtered.isna().sum().sum()):,}")

    st.markdown("")

    show_data = st.checkbox("Show filtered data table", value=True)
    if show_data:
        st.dataframe(
            filtered,
            use_container_width=True,
            height=560,
            hide_index=True
        )

    csv = filtered.to_csv(index=False).encode("utf-8")
    st.download_button(
        "⬇ Download filtered CSV",
        data=csv,
        file_name="filtered_mobile_data.csv",
        mime="text/csv"
    )


# =========================================================
# FINDINGS
# =========================================================
st.markdown("""
<div class="section">
  <div class="section-head">
    <div>
      <div class="section-title">Key findings</div>
      <div class="section-sub">Automatically updated from the current filter selection.</div>
    </div>
    <span class="section-tag">INSIGHTS</span>
  </div>
</div>
""", unsafe_allow_html=True)

if len(filtered) > 0:
    top_device = (
        filtered["Device_Type"].value_counts().idxmax()
        if filtered["Device_Type"].notna().any()
        else "N/A"
    )
    top_brand = (
        filtered["Brand"].value_counts().idxmax()
        if filtered["Brand"].notna().any()
        else "N/A"
    )
    median_price = filtered["Price"].median()
    avg_rating = filtered["Rating"].mean()
    battery_corr = filtered["Battery_mAh"].corr(filtered["Price"])

    findings = [
        f"<b>{top_device}</b> is the most represented device type in the current selection.",
        f"<b>{top_brand}</b> has the highest number of listed products among the selected brands.",
        f"The median listed price is <b>{money(median_price)}</b>, showing the typical price level of the filtered market segment.",
        f"The average rating is <b>{avg_rating:.2f}/5</b>." if not pd.isna(avg_rating) else "Rating information is not available for the current selection.",
        f"Battery capacity and price have a Pearson correlation of <b>{battery_corr:.2f}</b>; this measures association rather than causation."
        if not pd.isna(battery_corr)
        else "There is not enough complete battery/price data to calculate the correlation."
    ]

    for i, item in enumerate(findings, 1):
        st.markdown(
            f'<div class="finding"><span class="num">0{i}</span>'
            f'<span class="txt">{item}</span></div>',
            unsafe_allow_html=True
        )
else:
    st.warning("No records match the selected filters. Expand the filters to continue.")


# =========================================================
# FOOTER
# =========================================================
st.markdown("""
<div style="
margin-top:35px;padding:17px 0 5px;border-top:1px solid #E2E8F0;
color:#8190A4;font-size:10px;display:flex;justify-content:space-between;gap:15px;">
<span>GLOBAL MOBILE INTELLIGENCE • EDA PROJECT</span>
<span>Built with Streamlit + Plotly • 2026</span>
</div>
""", unsafe_allow_html=True)
