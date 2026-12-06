import streamlit as st


# Chart colors (validated for the dark surface)
CHART_BLUE = "#3987e5"
TEXT_MUTED = "#8b949e"
GRID_COLOR = "#21262d"


CSS = """
<style>
/* Tighter top spacing */
.block-container {
    padding-top: 0;
    max-width: 1500px;
}

/* KPI cards: wrap instead of squeezing on narrow screens */
[data-testid="stMetric"] {
    min-width: 170px;
    padding: 1.1rem 1.25rem;
}
[data-testid="stMetricValue"] {
    font-size: 2.6rem;
}

/* Bigger tab labels */
[data-baseweb="tab"] p {
    font-size: 1.1rem;
}

/* ---------- Login page ---------- */
.hero {
    text-align: center;
    padding: 4rem 1rem 2rem;
}
.hero h1 {
    font-size: 2.8rem;
    line-height: 1.15;
    margin-bottom: 0.75rem;
}
.hero .accent {
    background: linear-gradient(90deg, #58a6ff, #a371f7);
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
}
.hero p {
    color: #8b949e;
    font-size: 1.15rem;
    max-width: 560px;
    margin: 0 auto 2rem;
}
.github-btn {
    display: inline-flex;
    align-items: center;
    gap: 0.6rem;
    padding: 0.8rem 1.6rem;
    background: #238636;
    color: #ffffff !important;
    border: 1px solid rgba(240, 246, 252, 0.1);
    border-radius: 8px;
    font-weight: 600;
    font-size: 1.05rem;
    text-decoration: none !important;
    transition: background 0.15s ease;
}
.github-btn:hover {
    background: #2ea043;
}
.github-btn svg {
    fill: currentColor;
}
.feature-card {
    background: #161b22;
    border: 1px solid #30363d;
    border-radius: 10px;
    padding: 1.25rem;
    height: 100%;
}
.feature-card .icon {
    font-size: 1.6rem;
}
.feature-card h4 {
    margin: 0.5rem 0 0.25rem;
    padding: 0;
}
.feature-card p {
    color: #8b949e;
    margin: 0;
    font-size: 0.95rem;
}

/* ---------- Sidebar profile ---------- */
.profile {
    text-align: center;
    padding-top: 0.5rem;
}
.profile img {
    width: 150px;
    height: 150px;
    border-radius: 50%;
    border: 3px solid #30363d;
}
.profile .name {
    font-size: 1.6rem;
    font-weight: 700;
    margin-top: 0.75rem;
}
.profile .login a {
    color: #8b949e;
    font-size: 1.1rem;
    text-decoration: none;
}
.profile .bio {
    color: #c9d1d9;
    font-size: 1rem;
    margin-top: 0.6rem;
}
.profile .meta {
    color: #8b949e;
    font-size: 0.95rem;
    margin-top: 0.5rem;
}
.profile .stats {
    display: flex;
    justify-content: center;
    gap: 1.5rem;
    margin-top: 1rem;
    font-size: 1.05rem;
    color: #8b949e;
}
.profile .stats b {
    color: #e6edf3;
    font-size: 1.25rem;
}

/* Bigger sidebar buttons (GitHub profile, Refresh data, Log out) */
[data-testid="stSidebar"] .stButton button,
[data-testid="stSidebar"] .stLinkButton a {
    min-height: 3rem;
}
[data-testid="stSidebar"] .stButton button p,
[data-testid="stSidebar"] .stLinkButton a p {
    font-size: 1.05rem;
}

/* ---------- Top bar ---------- */
/* The main area is the reference size, so the bar can span all of it */
[data-testid="stMain"] {
    container-type: inline-size;
}
/* Streamlit's own (empty, see-through) header sits over the bar:
   let clicks pass through it, except on its own buttons */
[data-testid="stHeader"] {
    pointer-events: none;
}
[data-testid="stHeader"] button,
[data-testid="stHeader"] a {
    pointer-events: auto;
}
/* Full-width bar: stretch past the centered content on both sides */
.st-key-topbar {
    width: 100cqw !important;
    max-width: none !important;
    margin-left: calc(50% - 50cqw);
    /* cancel the gap left by the hidden <style> element above */
    margin-top: -1rem;
    margin-bottom: 1.5rem;
    /* extra right padding leaves room for Streamlit's own menu icons */
    padding: 0.85rem 4.5rem 0.85rem 2.5rem;
    background: #161b22;
    border-bottom: 1px solid #30363d;
}
.topbar-brand {
    display: flex;
    align-items: baseline;
    gap: 0.75rem;
}
.topbar-brand .brand {
    font-size: 1.9rem;
    font-weight: 800;
    background: linear-gradient(90deg, #58a6ff, #a371f7);
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
}
.topbar-brand .tagline {
    color: #8b949e;
    font-size: 1rem;
}

/* Muted helper text */
.muted {
    color: #8b949e;
    font-size: 0.9rem;
}
</style>
"""


def inject_styles():
    st.markdown(CSS, unsafe_allow_html=True)
