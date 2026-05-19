import streamlit as st
import pandas as pd
import numpy as np
import pickle
import joblib
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings("ignore")

# ─── PAGE CONFIG ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Ford Price Intelligence",
    page_icon="🏎️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─── PREMIUM CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
/* Import fonts */
@import url('https://fonts.googleapis.com/css2?family=Rajdhani:wght@400;500;600;700&family=Exo+2:wght@300;400;600;800&display=swap');

/* Root variables */
:root {
    --red: #e30000;
    --red-glow: rgba(227,0,0,0.4);
    --gold: #f0a500;
    --dark: #080c10;
    --darker: #040608;
    --card: #0d1117;
    --card2: #111722;
    --border: rgba(227,0,0,0.25);
    --text: #e8ecf1;
    --muted: #7a8694;
}

/* Full dark background */
.stApp {
    background: radial-gradient(ellipse at 20% 0%, #1a0000 0%, #080c10 40%, #040608 100%);
    font-family: 'Exo 2', sans-serif;
    color: var(--text);
}

/* Hide streamlit branding */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 1rem; padding-bottom: 2rem; }

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0a0e14 0%, #080c10 100%);
    border-right: 1px solid var(--border);
}
[data-testid="stSidebar"] * { font-family: 'Exo 2', sans-serif !important; }

/* Header banner */
.header-banner {
    background: linear-gradient(135deg, #0a0e14 0%, #12010100 50%, #0a0e14 100%),
                url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='100' height='100'%3E%3Cdefs%3E%3ClinearGradient id='g' x1='0%25' y1='0%25' x2='100%25' y2='100%25'%3E%3Cstop offset='0%25' style='stop-color:%23e30000;stop-opacity:0.05'/%3E%3Cstop offset='100%25' style='stop-color:%230000;stop-opacity:0'/%3E%3C/linearGradient%3E%3C/defs%3E%3Crect fill='url(%23g)' width='100' height='100'/%3E%3C/svg%3E");
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 2.5rem 3rem;
    margin-bottom: 1.5rem;
    position: relative;
    overflow: hidden;
}
.header-banner::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    background: linear-gradient(90deg, transparent, #e30000, #f0a500, #e30000, transparent);
}
.header-banner::after {
    content: 'FORD';
    position: absolute;
    right: 2rem;
    top: 50%;
    transform: translateY(-50%);
    font-size: 8rem;
    font-weight: 900;
    color: rgba(227,0,0,0.04);
    font-family: 'Rajdhani', sans-serif;
    letter-spacing: -5px;
    pointer-events: none;
}
.header-title {
    font-family: 'Rajdhani', sans-serif;
    font-size: 3rem;
    font-weight: 700;
    color: #fff;
    letter-spacing: 4px;
    text-transform: uppercase;
    line-height: 1;
    margin-bottom: 0.4rem;
}
.header-title span { color: var(--red); }
.header-sub {
    font-family: 'Exo 2', sans-serif;
    font-size: 0.85rem;
    color: var(--muted);
    letter-spacing: 6px;
    text-transform: uppercase;
}
.header-badge {
    display: inline-block;
    background: rgba(227,0,0,0.12);
    border: 1px solid rgba(227,0,0,0.35);
    color: var(--red);
    font-size: 0.65rem;
    letter-spacing: 3px;
    padding: 3px 12px;
    border-radius: 20px;
    margin-top: 1rem;
    text-transform: uppercase;
    font-weight: 600;
}

/* Metric cards */
.metric-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 1rem;
    margin-bottom: 1.5rem;
}
.metric-card {
    background: linear-gradient(135deg, #0d1117, #111722);
    border: 1px solid rgba(227,0,0,0.2);
    border-radius: 12px;
    padding: 1.2rem 1.5rem;
    position: relative;
    overflow: hidden;
    transition: all 0.3s;
}
.metric-card::before {
    content: '';
    position: absolute;
    bottom: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, var(--red), var(--gold));
}
.metric-card:hover { border-color: rgba(227,0,0,0.5); transform: translateY(-2px); }
.metric-label {
    font-size: 0.68rem;
    color: var(--muted);
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-bottom: 0.5rem;
}
.metric-value {
    font-family: 'Rajdhani', sans-serif;
    font-size: 2rem;
    font-weight: 700;
    color: #fff;
    line-height: 1;
}
.metric-value span { color: var(--red); }
.metric-delta {
    font-size: 0.72rem;
    color: #22c55e;
    margin-top: 0.3rem;
}

/* Section title */
.section-title {
    font-family: 'Rajdhani', sans-serif;
    font-size: 1.4rem;
    font-weight: 700;
    color: #fff;
    letter-spacing: 3px;
    text-transform: uppercase;
    border-left: 3px solid var(--red);
    padding-left: 1rem;
    margin: 1.5rem 0 1rem 0;
    display: flex;
    align-items: center;
    gap: 0.6rem;
}

/* Prediction result */
.pred-card {
    background: linear-gradient(135deg, #1a0000, #0d0606);
    border: 1px solid rgba(227,0,0,0.5);
    border-radius: 16px;
    padding: 2.5rem;
    text-align: center;
    position: relative;
    overflow: hidden;
    box-shadow: 0 0 40px rgba(227,0,0,0.15), inset 0 0 40px rgba(0,0,0,0.3);
}
.pred-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, transparent, var(--red), var(--gold), var(--red), transparent);
}
.pred-label {
    font-size: 0.7rem;
    letter-spacing: 5px;
    color: var(--muted);
    text-transform: uppercase;
    margin-bottom: 0.5rem;
}
.pred-price {
    font-family: 'Rajdhani', sans-serif;
    font-size: 4.5rem;
    font-weight: 700;
    color: #fff;
    line-height: 1;
}
.pred-price .currency { color: var(--red); font-size: 2.5rem; }
.pred-range {
    font-size: 0.8rem;
    color: var(--muted);
    margin-top: 0.8rem;
    letter-spacing: 1px;
}
.pred-tier {
    display: inline-block;
    margin-top: 1rem;
    padding: 6px 20px;
    border-radius: 20px;
    font-size: 0.75rem;
    letter-spacing: 3px;
    font-weight: 700;
    text-transform: uppercase;
}

/* Sidebar inputs */
[data-testid="stSidebar"] .stSelectbox label,
[data-testid="stSidebar"] .stSlider label,
[data-testid="stSidebar"] .stNumberInput label {
    color: var(--muted) !important;
    font-size: 0.75rem !important;
    letter-spacing: 2px !important;
    text-transform: uppercase !important;
    font-weight: 600 !important;
}

/* Sidebar section headers */
.sidebar-section {
    font-family: 'Rajdhani', sans-serif;
    font-size: 0.8rem;
    font-weight: 700;
    letter-spacing: 4px;
    text-transform: uppercase;
    color: var(--red);
    border-bottom: 1px solid var(--border);
    padding-bottom: 0.5rem;
    margin: 1.5rem 0 1rem 0;
}

/* Selectbox and slider overrides */
[data-testid="stSelectbox"] > div > div {
    background: #0d1117 !important;
    border: 1px solid rgba(227,0,0,0.25) !important;
    border-radius: 8px !important;
    color: var(--text) !important;
}
[data-testid="stSelectbox"] > div > div:hover {
    border-color: var(--red) !important;
}

/* Tab styling */
.stTabs [data-baseweb="tab-list"] {
    background: #0d1117;
    border-radius: 10px;
    border: 1px solid var(--border);
    padding: 4px;
    gap: 4px;
}
.stTabs [data-baseweb="tab"] {
    background: transparent;
    color: var(--muted);
    border-radius: 7px;
    font-family: 'Exo 2', sans-serif;
    font-weight: 600;
    letter-spacing: 2px;
    font-size: 0.75rem;
    text-transform: uppercase;
    border: none;
    padding: 8px 20px;
    transition: all 0.2s;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #e30000, #b00000) !important;
    color: white !important;
}

/* Dividers */
hr { border-color: var(--border) !important; }

/* Speedometer gauge wrapper */
.gauge-wrap { position: relative; }

/* Status bar */
.status-bar {
    display: flex;
    align-items: center;
    gap: 1rem;
    background: #0d1117;
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 0.6rem 1.2rem;
    margin-bottom: 1rem;
    font-size: 0.72rem;
    color: var(--muted);
    letter-spacing: 2px;
    text-transform: uppercase;
}
.status-dot {
    width: 8px; height: 8px;
    border-radius: 50%;
    background: #22c55e;
    box-shadow: 0 0 6px #22c55e;
    animation: pulse 2s infinite;
}
@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.4; }
}
</style>
""", unsafe_allow_html=True)

# ─── LOAD ASSETS ────────────────────────────────────────────────────────────────
@st.cache_resource
def load_model():
    import os
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    model = joblib.load(os.path.join(BASE_DIR, "Random Forest_Heart_Prediction.pkl"))
    with open(os.path.join(BASE_DIR, "columns.pkl"), "rb") as f:
        columns = pickle.load(f)
    return model, columns

@st.cache_data
def load_data():
    import os
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    df = pd.read_csv(os.path.join(BASE_DIR, "ford.xls"))
    df.columns = df.columns.str.strip()
    df["model"] = df["model"].str.strip()
    return df

model, columns = load_model()
df = load_data()

# ─── CONSTANTS ──────────────────────────────────────────────────────────────────
MODELS = sorted(df["model"].unique().tolist())
FUEL_TYPES = sorted(df["fuelType"].unique().tolist())
TRANSMISSIONS = sorted(df["transmission"].unique().tolist())
YEARS = sorted(df["year"].unique().tolist())

PLOTLY_THEME = dict(
    template="plotly_dark",
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(8,12,16,0.8)",
    font=dict(family="Exo 2, sans-serif", color="#7a8694", size=11),
    margin=dict(l=50, r=20, t=50, b=50),
    colorway=["#e30000", "#f0a500", "#3b82f6", "#22c55e", "#a855f7", "#ec4899"],
    xaxis=dict(gridcolor="rgba(255,255,255,0.05)", linecolor="rgba(227,0,0,0.3)"),
    yaxis=dict(gridcolor="rgba(255,255,255,0.05)", linecolor="rgba(227,0,0,0.3)"),
)

def apply_theme(fig):
    fig.update_layout(**PLOTLY_THEME)
    return fig

# ─── SIDEBAR ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 1.2rem 0 0.5rem;'>
        <div style='font-family:Rajdhani,sans-serif; font-size:2rem; font-weight:700; color:#e30000; letter-spacing:6px;'>FORD</div>
        <div style='font-size:0.6rem; color:#7a8694; letter-spacing:4px; text-transform:uppercase;'>Price Intelligence</div>
    </div>
    <hr style='margin:0.8rem 0;'>
    """, unsafe_allow_html=True)

    st.markdown('<div class="sidebar-section">🚗 Vehicle Specs</div>', unsafe_allow_html=True)

    sel_model = st.selectbox("Car Model", MODELS, index=MODELS.index("Fiesta") if "Fiesta" in MODELS else 0)
    sel_year = st.select_slider("Model Year", options=YEARS, value=2018)
    sel_transmission = st.selectbox("Transmission", TRANSMISSIONS)
    sel_fuel = st.selectbox("Fuel Type", FUEL_TYPES)

    st.markdown('<div class="sidebar-section">⚙️ Performance</div>', unsafe_allow_html=True)

    sel_engine = st.slider("Engine Size (L)", 0.0, 5.0, 1.5, 0.1)
    sel_mileage = st.number_input("Mileage (miles)", min_value=0, max_value=200000, value=20000, step=500)
    sel_mpg = st.slider("MPG (Efficiency)", 20.0, 150.0, 55.0, 0.5)
    sel_tax = st.number_input("Road Tax (£)", min_value=0, max_value=600, value=150, step=10)

    st.markdown('<hr>', unsafe_allow_html=True)

    predict_btn = st.button("🔍  PREDICT PRICE", use_container_width=True, type="primary")

# ─── PREDICTION LOGIC ───────────────────────────────────────────────────────────
def predict_price(model_name, year, transmission, fuel, engine, mileage, mpg, tax):
    inp = pd.DataFrame(columns=columns)
    inp.loc[0] = 0
    inp = inp.astype(float)

    inp["year"] = year
    inp["mileage"] = mileage
    inp["tax"] = tax
    inp["mpg"] = mpg
    inp["engineSize"] = engine

    # Price bin guess: median
    inp["price_bin"] = 1

    # One-hot model
    model_col = f"model_ {model_name}"
    if model_col in columns:
        inp[model_col] = 1
    elif f"model_{model_name}" in columns:
        inp[f"model_{model_name}"] = 1

    # Transmission
    if transmission == "Manual" and "transmission_Manual" in columns:
        inp["transmission_Manual"] = 1
    elif transmission == "Semi-Auto" and "transmission_Semi-Auto" in columns:
        inp["transmission_Semi-Auto"] = 1

    # Fuel
    fuel_col = f"fuelType_{fuel}"
    if fuel_col in columns:
        inp[fuel_col] = 1

    pred = model.predict(inp.values)[0]
    return max(500, round(pred, -1))

# Run prediction on load or button click
if "price" not in st.session_state:
    st.session_state.price = predict_price(sel_model, sel_year, sel_transmission, sel_fuel,
                                            sel_engine, sel_mileage, sel_mpg, sel_tax)
if predict_btn:
    st.session_state.price = predict_price(sel_model, sel_year, sel_transmission, sel_fuel,
                                            sel_engine, sel_mileage, sel_mpg, sel_tax)

predicted = st.session_state.price

# Price tier
def price_tier(p):
    if p < 8000: return ("BUDGET", "#3b82f6", "rgba(59,130,246,0.15)")
    elif p < 15000: return ("MID-RANGE", "#22c55e", "rgba(34,197,94,0.15)")
    elif p < 25000: return ("PREMIUM", "#f0a500", "rgba(240,165,0,0.15)")
    else: return ("LUXURY", "#e30000", "rgba(227,0,0,0.15)")

tier_name, tier_color, tier_bg = price_tier(predicted)

# ─── MAIN LAYOUT ────────────────────────────────────────────────────────────────

# Header
st.markdown(f"""
<div class="header-banner">
    <div class="header-title">Ford <span>Price</span> Intelligence</div>
    <div class="header-sub">AI-Powered Market Valuation System</div>
    <div class="header-badge">● Live Model Active · R² 0.91 · Random Forest</div>
</div>
""", unsafe_allow_html=True)

# Status bar
st.markdown(f"""
<div class="status-bar">
    <div class="status-dot"></div>
    <span>Engine Online</span>
    <span style="color:#e30000">|</span>
    <span>17,966 vehicles analysed</span>
    <span style="color:#e30000">|</span>
    <span>Selected: Ford {sel_model} · {sel_year} · {sel_transmission} · {sel_fuel}</span>
</div>
""", unsafe_allow_html=True)

# ── KPI METRICS ──────────────────────────────────────────────────────────────────
model_df = df[df["model"] == sel_model]
avg_price = int(model_df["price"].mean()) if len(model_df) > 0 else 0
avg_mileage = int(model_df["mileage"].mean()) if len(model_df) > 0 else 0
avg_mpg = round(model_df["mpg"].mean(), 1) if len(model_df) > 0 else 0
total_listings = len(model_df)

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">📊 Predicted Value</div>
        <div class="metric-value"><span>£</span>{predicted:,.0f}</div>
        <div class="metric-delta">▲ AI Valuation</div>
    </div>""", unsafe_allow_html=True)
with col2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">📈 Market Average</div>
        <div class="metric-value">£{avg_price:,.0f}</div>
        <div class="metric-delta">Ford {sel_model} avg</div>
    </div>""", unsafe_allow_html=True)
with col3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">🚀 Avg Mileage</div>
        <div class="metric-value">{avg_mileage:,.0f}</div>
        <div class="metric-delta">miles · {sel_model}</div>
    </div>""", unsafe_allow_html=True)
with col4:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">🏪 Total Listings</div>
        <div class="metric-value">{total_listings:,}</div>
        <div class="metric-delta">in dataset</div>
    </div>""", unsafe_allow_html=True)

# ── MAIN CONTENT TABS ────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🎯 Prediction", "📊 Market Analysis", "🔬 3D Explorer", "📉 Trends", "🏆 Model Compare"
])

# ════════════════════════════════════════════════════════════════════════════════
# TAB 1: PREDICTION
# ════════════════════════════════════════════════════════════════════════════════
with tab1:
    col_pred, col_gauge = st.columns([1, 1])

    with col_pred:
        st.markdown(f"""
        <div class="pred-card">
            <div class="pred-label">Estimated Market Value</div>
            <div class="pred-price"><span class="currency">£</span>{predicted:,.0f}</div>
            <div class="pred-range">
                Range: £{max(500, predicted - 2000):,.0f} – £{predicted + 2000:,.0f}
            </div>
            <div class="pred-tier" style="background:{tier_bg}; border:1px solid {tier_color}; color:{tier_color};">
                {tier_name} SEGMENT
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="section-title">📋 Configuration Summary</div>', unsafe_allow_html=True)
        specs = {
            "Model": f"Ford {sel_model}",
            "Year": sel_year,
            "Transmission": sel_transmission,
            "Fuel Type": sel_fuel,
            "Engine": f"{sel_engine}L",
            "Mileage": f"{sel_mileage:,} mi",
            "MPG": f"{sel_mpg}",
            "Road Tax": f"£{sel_tax}",
        }
        spec_df = pd.DataFrame(list(specs.items()), columns=["Specification", "Value"])
        st.dataframe(spec_df, use_container_width=True, hide_index=True,
                     column_config={"Specification": st.column_config.TextColumn(width="medium"),
                                    "Value": st.column_config.TextColumn(width="medium")})

    with col_gauge:
        st.markdown('<div class="section-title">⚡ Price Gauge</div>', unsafe_allow_html=True)

        # Speedometer-style gauge
        max_val = 55000
        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number+delta",
            value=predicted,
            number={"prefix": "£", "font": {"size": 36, "color": "#fff", "family": "Rajdhani"}},
            delta={"reference": avg_price, "increasing": {"color": "#e30000"}, "decreasing": {"color": "#22c55e"},
                   "prefix": "£", "font": {"size": 16}},
            title={"text": f"Ford {sel_model} · {sel_year}", "font": {"size": 14, "color": "#7a8694"}},
            gauge={
                "axis": {"range": [0, max_val], "tickwidth": 1, "tickcolor": "#7a8694",
                         "tickfont": {"size": 10, "color": "#7a8694"}, "nticks": 6},
                "bar": {"color": tier_color, "thickness": 0.3},
                "bgcolor": "rgba(8,12,16,0.8)",
                "borderwidth": 0,
                "steps": [
                    {"range": [0, 8000], "color": "rgba(59,130,246,0.15)"},
                    {"range": [8000, 15000], "color": "rgba(34,197,94,0.12)"},
                    {"range": [15000, 25000], "color": "rgba(240,165,0,0.12)"},
                    {"range": [25000, 55000], "color": "rgba(227,0,0,0.15)"},
                ],
                "threshold": {"line": {"color": "#f0a500", "width": 3}, "thickness": 0.75, "value": avg_price},
            }
        ))
        fig_gauge.update_layout(paper_bgcolor="rgba(0,0,0,0)", font=dict(color="#7a8694"),
                                 height=320, margin=dict(l=30, r=30, t=50, b=10))
        st.plotly_chart(fig_gauge, use_container_width=True)

        # Price tier bar
        st.markdown('<div class="section-title">🏷️ Segment Breakdown</div>', unsafe_allow_html=True)
        segs = ["Budget\n<£8k", "Mid-Range\n£8-15k", "Premium\n£15-25k", "Luxury\n>£25k"]
        seg_counts = [
            len(df[df["price"] < 8000]),
            len(df[(df["price"] >= 8000) & (df["price"] < 15000)]),
            len(df[(df["price"] >= 15000) & (df["price"] < 25000)]),
            len(df[df["price"] >= 25000])
        ]
        seg_colors = ["#3b82f6", "#22c55e", "#f0a500", "#e30000"]
        fig_seg = go.Figure(go.Bar(
            x=segs, y=seg_counts,
            marker_color=seg_colors,
            text=seg_counts, textposition="outside",
            textfont=dict(color="#e8ecf1", size=11)
        ))
        apply_theme(fig_seg)
        fig_seg.update_layout(height=260, showlegend=False, margin=dict(l=20, r=20, t=20, b=20),
                               yaxis_title="Vehicles")
        st.plotly_chart(fig_seg, use_container_width=True)

# ════════════════════════════════════════════════════════════════════════════════
# TAB 2: MARKET ANALYSIS
# ════════════════════════════════════════════════════════════════════════════════
with tab2:
    c1, c2 = st.columns(2)

    with c1:
        st.markdown('<div class="section-title">💰 Price Distribution</div>', unsafe_allow_html=True)
        fig_hist = px.histogram(df, x="price", nbins=60,
                                color_discrete_sequence=["#e30000"],
                                labels={"price": "Price (£)"})
        fig_hist.add_vline(x=predicted, line_color="#f0a500", line_width=2,
                           annotation_text=f"Your Car £{predicted:,}", annotation_font_color="#f0a500")
        fig_hist.add_vline(x=avg_price, line_color="#3b82f6", line_width=1, line_dash="dash",
                           annotation_text=f"Avg £{avg_price:,}", annotation_font_color="#3b82f6")
        apply_theme(fig_hist)
        fig_hist.update_layout(height=320, bargap=0.05)
        st.plotly_chart(fig_hist, use_container_width=True)

    with c2:
        st.markdown('<div class="section-title">🔥 Price by Fuel Type</div>', unsafe_allow_html=True)
        fuel_prices = df.groupby("fuelType")["price"].median().reset_index().sort_values("price", ascending=False)
        fig_fuel = px.bar(fuel_prices, x="fuelType", y="price",
                          color="price",
                          color_continuous_scale=[[0, "#3b82f6"], [0.5, "#f0a500"], [1, "#e30000"]],
                          labels={"fuelType": "Fuel Type", "price": "Median Price (£)"})
        fig_fuel.update_traces(text=[f"£{v:,.0f}" for v in fuel_prices["price"]],
                               textposition="outside", textfont_color="#e8ecf1")
        apply_theme(fig_fuel)
        fig_fuel.update_layout(height=320, showlegend=False, coloraxis_showscale=False)
        st.plotly_chart(fig_fuel, use_container_width=True)

    c3, c4 = st.columns(2)

    with c3:
        st.markdown('<div class="section-title">⚙️ Transmission Split</div>', unsafe_allow_html=True)
        trans_counts = df["transmission"].value_counts()
        fig_pie = go.Figure(go.Pie(
            labels=trans_counts.index,
            values=trans_counts.values,
            hole=0.55,
            marker=dict(colors=["#e30000", "#f0a500", "#3b82f6"],
                        line=dict(color="#080c10", width=2)),
            textfont=dict(color="#fff", size=12)
        ))
        fig_pie.add_annotation(text="<b>Drive</b>", x=0.5, y=0.5, font_size=16,
                               showarrow=False, font_color="#fff")
        apply_theme(fig_pie)
        fig_pie.update_layout(height=300, legend=dict(font_color="#e8ecf1"))
        st.plotly_chart(fig_pie, use_container_width=True)

    with c4:
        st.markdown('<div class="section-title">📦 Engine Size vs Price</div>', unsafe_allow_html=True)
        fig_eng = px.box(df, x="engineSize", y="price",
                         color_discrete_sequence=["#e30000"],
                         labels={"engineSize": "Engine (L)", "price": "Price (£)"})
        apply_theme(fig_eng)
        fig_eng.update_layout(height=300)
        st.plotly_chart(fig_eng, use_container_width=True)

    # Correlation heatmap
    st.markdown('<div class="section-title">🔗 Feature Correlation Matrix</div>', unsafe_allow_html=True)
    corr = df[["year", "price", "mileage", "tax", "mpg", "engineSize"]].corr()
    fig_corr = go.Figure(go.Heatmap(
        z=corr.values,
        x=corr.columns,
        y=corr.columns,
        colorscale=[[0, "#3b82f6"], [0.5, "#080c10"], [1, "#e30000"]],
        text=np.round(corr.values, 2),
        texttemplate="%{text}",
        textfont={"size": 12, "color": "#fff"},
        zmin=-1, zmax=1
    ))
    apply_theme(fig_corr)
    fig_corr.update_layout(height=380)
    st.plotly_chart(fig_corr, use_container_width=True)

# ════════════════════════════════════════════════════════════════════════════════
# TAB 3: 3D EXPLORER
# ════════════════════════════════════════════════════════════════════════════════
with tab3:
    st.markdown('<div class="section-title">🔬 3D Price Explorer · Mileage × Year × Price</div>', unsafe_allow_html=True)

    # Subsample for performance
    sample = df.sample(min(3000, len(df)), random_state=42)

    fig_3d = go.Figure(data=[go.Scatter3d(
        x=sample["mileage"],
        y=sample["year"],
        z=sample["price"],
        mode="markers",
        marker=dict(
            size=3,
            color=sample["price"],
            colorscale=[[0, "#3b82f6"], [0.3, "#22c55e"], [0.6, "#f0a500"], [1, "#e30000"]],
            opacity=0.75,
            showscale=True,
            colorbar=dict(title=dict(text="Price £", font=dict(color="#7a8694")),
                          tickfont=dict(color="#7a8694"))
        ),
        hovertemplate="<b>Mileage:</b> %{x:,.0f}<br><b>Year:</b> %{y}<br><b>Price:</b> £%{z:,.0f}<extra></extra>"
    )])

    # Mark user's car
    fig_3d.add_trace(go.Scatter3d(
        x=[sel_mileage], y=[sel_year], z=[predicted],
        mode="markers",
        marker=dict(size=10, color="#f0a500", symbol="diamond",
                    line=dict(color="#fff", width=2)),
        name="Your Car",
        hovertemplate=f"<b>YOUR CAR</b><br>£{predicted:,.0f}<extra></extra>"
    ))

    fig_3d.update_layout(
        scene=dict(
            xaxis=dict(title="Mileage", backgroundcolor="rgba(8,12,16,0.8)",
                       gridcolor="rgba(255,255,255,0.05)", color="#7a8694"),
            yaxis=dict(title="Year", backgroundcolor="rgba(8,12,16,0.8)",
                       gridcolor="rgba(255,255,255,0.05)", color="#7a8694"),
            zaxis=dict(title="Price (£)", backgroundcolor="rgba(8,12,16,0.8)",
                       gridcolor="rgba(255,255,255,0.05)", color="#7a8694"),
            bgcolor="rgba(8,12,16,0.9)"
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#7a8694"),
        height=560,
        legend=dict(font_color="#e8ecf1"),
        margin=dict(l=0, r=0, t=10, b=0)
    )
    st.plotly_chart(fig_3d, use_container_width=True)

    st.markdown('<div class="section-title">🌐 3D Bubble · MPG × Engine × Price</div>', unsafe_allow_html=True)

    fuel_colors = {"Petrol": "#e30000", "Diesel": "#3b82f6", "Hybrid": "#22c55e", "Electric": "#f0a500", "Other": "#a855f7"}

    fig_3d2 = go.Figure()
    for fuel in sample["fuelType"].unique():
        sub = sample[sample["fuelType"] == fuel]
        fig_3d2.add_trace(go.Scatter3d(
            x=sub["mpg"], y=sub["engineSize"], z=sub["price"],
            mode="markers",
            name=fuel,
            marker=dict(size=3.5, color=fuel_colors.get(fuel, "#999"), opacity=0.65),
            hovertemplate=f"<b>{fuel}</b><br>MPG: %{{x}}<br>Engine: %{{y}}L<br>Price: £%{{z:,.0f}}<extra></extra>"
        ))

    fig_3d2.update_layout(
        scene=dict(
            xaxis=dict(title="MPG", backgroundcolor="rgba(8,12,16,0.8)",
                       gridcolor="rgba(255,255,255,0.05)", color="#7a8694"),
            yaxis=dict(title="Engine (L)", backgroundcolor="rgba(8,12,16,0.8)",
                       gridcolor="rgba(255,255,255,0.05)", color="#7a8694"),
            zaxis=dict(title="Price (£)", backgroundcolor="rgba(8,12,16,0.8)",
                       gridcolor="rgba(255,255,255,0.05)", color="#7a8694"),
            bgcolor="rgba(8,12,16,0.9)"
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#7a8694"),
        height=500,
        legend=dict(font_color="#e8ecf1"),
        margin=dict(l=0, r=0, t=10, b=0)
    )
    st.plotly_chart(fig_3d2, use_container_width=True)

# ════════════════════════════════════════════════════════════════════════════════
# TAB 4: TRENDS
# ════════════════════════════════════════════════════════════════════════════════
with tab4:
    c1, c2 = st.columns(2)

    with c1:
        st.markdown('<div class="section-title">📅 Price Trend by Year</div>', unsafe_allow_html=True)
        yearly = df.groupby("year")["price"].agg(["mean", "median", "min", "max"]).reset_index()
        fig_yr = go.Figure()
        fig_yr.add_trace(go.Scatter(x=yearly["year"], y=yearly["max"], name="Max",
                                     line=dict(color="rgba(227,0,0,0.3)", width=1), fill=None))
        fig_yr.add_trace(go.Scatter(x=yearly["year"], y=yearly["mean"], name="Mean",
                                     line=dict(color="#e30000", width=2.5), fill="tonexty",
                                     fillcolor="rgba(227,0,0,0.08)"))
        fig_yr.add_trace(go.Scatter(x=yearly["year"], y=yearly["median"], name="Median",
                                     line=dict(color="#f0a500", width=2, dash="dot")))
        fig_yr.add_trace(go.Scatter(x=yearly["year"], y=yearly["min"], name="Min",
                                     line=dict(color="#3b82f6", width=1)))
        apply_theme(fig_yr)
        fig_yr.update_layout(height=340, legend=dict(font_color="#e8ecf1"),
                              yaxis_title="Price (£)", xaxis_title="Year")
        st.plotly_chart(fig_yr, use_container_width=True)

    with c2:
        st.markdown('<div class="section-title">📉 Mileage vs Price Scatter</div>', unsafe_allow_html=True)
        sample2 = df.sample(min(2500, len(df)), random_state=7)
        fig_scat = px.scatter(sample2, x="mileage", y="price", color="year",
                              color_continuous_scale=[[0, "#3b82f6"], [0.5, "#f0a500"], [1, "#e30000"]],
                              opacity=0.5,
                              labels={"mileage": "Mileage (mi)", "price": "Price (£)"})
        fig_scat.add_scatter(x=[sel_mileage], y=[predicted], mode="markers",
                             marker=dict(size=14, color="#f0a500", symbol="star",
                                         line=dict(color="#fff", width=2)),
                             name="Your Car", showlegend=True)
        apply_theme(fig_scat)
        fig_scat.update_layout(height=340, coloraxis_colorbar=dict(title="Year", tickfont=dict(color="#7a8694")))
        st.plotly_chart(fig_scat, use_container_width=True)

    st.markdown('<div class="section-title">🚘 Top Models — Avg Price Ranking</div>', unsafe_allow_html=True)
    top_models = df.groupby("model")["price"].mean().sort_values(ascending=True).reset_index()
    top_models["model"] = top_models["model"].str.strip()
    colors = ["#e30000" if m.strip() == sel_model else "#3b82f6" for m in top_models["model"]]

    fig_bar = go.Figure(go.Bar(
        x=top_models["price"], y=top_models["model"],
        orientation="h",
        marker_color=colors,
        text=[f"£{v:,.0f}" for v in top_models["price"]],
        textposition="outside",
        textfont=dict(color="#e8ecf1", size=10)
    ))
    apply_theme(fig_bar)
    fig_bar.update_layout(height=max(350, len(top_models) * 22), xaxis_title="Avg Price (£)",
                          yaxis_title="", margin=dict(l=120, r=80))
    st.plotly_chart(fig_bar, use_container_width=True)

    # Animated bubble chart: year vs avg price per model
    st.markdown('<div class="section-title">🎬 Year-by-Year Price Animation</div>', unsafe_allow_html=True)
    anim_data = df.groupby(["year", "model"]).agg(
        avg_price=("price", "mean"),
        count=("price", "count"),
        avg_mileage=("mileage", "mean")
    ).reset_index()
    anim_data["model"] = anim_data["model"].str.strip()
    anim_data = anim_data[anim_data["count"] >= 5]

    fig_anim = px.scatter(anim_data, x="avg_mileage", y="avg_price",
                          size="count", color="model", animation_frame="year",
                          size_max=40, opacity=0.8,
                          labels={"avg_mileage": "Avg Mileage (mi)", "avg_price": "Avg Price (£)"},
                          color_discrete_sequence=px.colors.qualitative.Set1)
    apply_theme(fig_anim)
    fig_anim.update_layout(height=440, legend=dict(font_color="#e8ecf1"),
                            xaxis_range=[0, 120000], yaxis_range=[0, 40000])
    st.plotly_chart(fig_anim, use_container_width=True)

# ════════════════════════════════════════════════════════════════════════════════
# TAB 5: MODEL COMPARE
# ════════════════════════════════════════════════════════════════════════════════
with tab5:
    st.markdown('<div class="section-title">🏆 Ford Model Head-to-Head Comparison</div>', unsafe_allow_html=True)

    compare_models = st.multiselect("Select models to compare",
                                    options=sorted(df["model"].str.strip().unique()),
                                    default=["Fiesta", "Focus", "Kuga", "Mustang"]
                                    if all(m in df["model"].str.strip().unique() for m in ["Fiesta","Focus","Kuga","Mustang"])
                                    else sorted(df["model"].str.strip().unique())[:4])

    if compare_models:
        cmp_df = df[df["model"].str.strip().isin(compare_models)]

        c1, c2 = st.columns(2)
        with c1:
            st.markdown('<div class="section-title" style="font-size:1rem">Price Box Plot</div>', unsafe_allow_html=True)
            fig_box = px.box(cmp_df, x="model", y="price", color="model",
                             color_discrete_sequence=["#e30000","#f0a500","#3b82f6","#22c55e","#a855f7"],
                             labels={"model": "", "price": "Price (£)"})
            apply_theme(fig_box)
            fig_box.update_layout(height=340, showlegend=False)
            st.plotly_chart(fig_box, use_container_width=True)

        with c2:
            st.markdown('<div class="section-title" style="font-size:1rem">MPG Comparison</div>', unsafe_allow_html=True)
            mpg_data = cmp_df.groupby("model")["mpg"].mean().reset_index()
            fig_mpg = px.bar(mpg_data, x="model", y="mpg", color="model",
                             color_discrete_sequence=["#e30000","#f0a500","#3b82f6","#22c55e","#a855f7"],
                             text=mpg_data["mpg"].round(1),
                             labels={"model": "", "mpg": "Avg MPG"})
            fig_mpg.update_traces(textposition="outside", textfont_color="#e8ecf1")
            apply_theme(fig_mpg)
            fig_mpg.update_layout(height=340, showlegend=False)
            st.plotly_chart(fig_mpg, use_container_width=True)

        # Radar chart
        st.markdown('<div class="section-title">🕸️ Multi-Metric Radar Chart</div>', unsafe_allow_html=True)

        metrics = ["price", "mileage", "mpg", "engineSize", "tax", "year"]
        norm_data = cmp_df.groupby("model")[metrics].mean()

        # Normalize 0-1
        norm_scaled = (norm_data - norm_data.min()) / (norm_data.max() - norm_data.min() + 1e-9)

        fig_radar = go.Figure()
        colors_radar = [
            ("rgba(227,0,0,0.3)",    "#e30000"),
            ("rgba(240,165,0,0.3)",  "#f0a500"),
            ("rgba(59,130,246,0.3)", "#3b82f6"),
            ("rgba(34,197,94,0.3)",  "#22c55e"),
            ("rgba(168,85,247,0.3)", "#a855f7"),
            ("rgba(236,72,153,0.3)", "#ec4899"),
        ]
        for i, mdl in enumerate(norm_scaled.index):
            vals = norm_scaled.loc[mdl].values.tolist()
            vals += [vals[0]]
            cats = metrics + [metrics[0]]
            fill_c, line_c = colors_radar[i % len(colors_radar)]
            fig_radar.add_trace(go.Scatterpolar(
                r=vals, theta=cats, fill="toself", name=mdl,
                line_color=line_c,
                fillcolor=fill_c,
                opacity=0.6
            ))
        fig_radar.update_layout(
            polar=dict(
                bgcolor="rgba(8,12,16,0.8)",
                radialaxis=dict(visible=True, color="#7a8694", gridcolor="rgba(255,255,255,0.05)"),
                angularaxis=dict(color="#7a8694", gridcolor="rgba(255,255,255,0.08)")
            ),
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#7a8694"),
            height=460,
            legend=dict(font_color="#e8ecf1"),
            showlegend=True
        )
        st.plotly_chart(fig_radar, use_container_width=True)

        # Summary table
        st.markdown('<div class="section-title">📋 Statistical Summary</div>', unsafe_allow_html=True)
        summary = cmp_df.groupby("model").agg(
            Listings=("price", "count"),
            Avg_Price=("price", lambda x: f"£{x.mean():,.0f}"),
            Min_Price=("price", lambda x: f"£{x.min():,.0f}"),
            Max_Price=("price", lambda x: f"£{x.max():,.0f}"),
            Avg_Mileage=("mileage", lambda x: f"{x.mean():,.0f} mi"),
            Avg_MPG=("mpg", lambda x: f"{x.mean():.1f}"),
        ).reset_index()
        st.dataframe(summary, use_container_width=True, hide_index=True)
    else:
        st.info("Select at least one model above to compare.")

# ─── FOOTER ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div style='text-align:center; padding: 2rem 0 1rem; color: #3a4455; font-size:0.7rem; letter-spacing:3px; text-transform:uppercase;'>
    FORD PRICE INTELLIGENCE · RANDOM FOREST AI · R² 0.91 · 17,966 VEHICLES
</div>
""", unsafe_allow_html=True)