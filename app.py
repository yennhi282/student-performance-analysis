import streamlit as st
import pandas as pd
import numpy as np
import joblib
import altair as alt
from pathlib import Path

# ==================================================
# Y E N O S
# Moonlight Coquette Academia
# Project 001 — Student Performance Analytics
# Small beginnings. Lasting value.
# ==================================================

st.set_page_config(
    page_title="YENOS | Student Performance Analytics",
    page_icon="☾",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE = Path(__file__).resolve().parent


# ==================================================
# DAYLIGHT & MOONLIGHT MODE
# ==================================================
if "yenos_theme" not in st.session_state:
    st.session_state.yenos_theme = "☀ Daylight"

DARK_MODE = (
    st.session_state.yenos_theme == "☾ Moonlight"
)

# ==================================================
# BRAND COLOR PALETTE
# ==================================================


if DARK_MODE:

    BLUE = "#9DBBE4"
    SAGE = "#91B7AB"
    INK = "#E3EDFF"
    IVORY = "#111C2C"
    PINK = "#C9ADC9"
    SILVER = "#394D65"

else:

    BLUE = "#91B5D2"
    SAGE = "#A8BFA2"
    INK = "#344D66"
    IVORY = "#FCFAF6"
    PINK = "#F1DFE6"
    SILVER = "#D6DCE5"


# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600&family=DM+Sans:wght@400;500;600&display=swap');

.stApp {
    background: #FCFAF6;
    color: #344D66;
}

[data-testid="stSidebar"] {
    background: #EAF1F7;
    border-right: 1px solid #D6DCE5;
}

[data-testid="stHeader"] {
    background: rgba(252,250,246,.94);
}

h1, h2, h3 {
    font-family: 'Cormorant Garamond', Georgia, serif !important;
    color: #344D66 !important;
    font-weight: 600 !important;
}

.stMarkdown p, .stCaption {
    color: #344D66;
}

[data-testid="stMetric"] {
    background: #E7EFF7;
    border: 1px solid #D6DCE5;
    border-radius: 16px;
    padding: 18px;
}

[data-testid="stMetricValue"] {
    color: #344D66;
}

[data-testid="stHorizontalBlock"] > div:nth-child(2)
[data-testid="stMetric"] {
    background: #E9EFE5;
}

[data-testid="stHorizontalBlock"] > div:nth-child(3)
[data-testid="stMetric"] {
    background: #F5E9EF;
}

[data-testid="stHorizontalBlock"] > div:nth-child(4)
[data-testid="stMetric"] {
    background: #EEEFF5;
}

.yenos-brand {
    text-align: center;
    padding: 22px 12px;
}

.yenos-logo {
    font-family: 'Cormorant Garamond', Georgia, serif;
    font-size: 40px;
    letter-spacing: 9px;
    color: #344D66;
}

.yenos-tag {
    font-family: 'Cormorant Garamond', Georgia, serif;
    font-size: 17px;
    font-style: italic;
    color: #526D85;
}

.yenos-hero {
    text-align: center;
    background: linear-gradient(
        120deg,
        #E3EDF7,
        #FCFAF6 65%,
        #E9EFE5
    );
    border: 1px solid #D6DCE5;
    border-radius: 20px;
    padding: 24px 12px;
    margin-bottom: 22px;
}

.yenos-kicker {
    font-size: 11px;
    letter-spacing: 3px;
    color: #526D85;
}

.yenos-footer {
    text-align: center;
    color: #526D85;
    padding: 20px;
    font-size: 13px;
    line-height: 1.9;
}

.stButton button,
.stDownloadButton button {
    border-radius: 12px;
}

.stButton button[kind="primary"] {
    background: #344D66;
    color: white;
    border: 0;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# MOONLIGHT EDITION — DARK MODE CSS
# ==================================================

if DARK_MODE:

    st.html("""
    <style>

    /* MAIN BACKGROUND */

    .stApp,
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"] {
        background: #111C2C !important;
        color: #E3EDFF !important;
    }

    [data-testid="stHeader"] {
        background: rgba(17,28,44,0.95) !important;
    }

    /* SIDEBAR */

    [data-testid="stSidebar"] {
        background: linear-gradient(
            180deg,
            #17263D,
            #111C2C
        ) !important;

        border-right: 1px solid #394D65;
    }

    /* TYPOGRAPHY */

    h1, h2, h3, h4 {
        color: #E3EDFF !important;
    }

    .stMarkdown p,
    .stCaption,
    [data-testid="stCaptionContainer"],
    [data-testid="stWidgetLabel"],
    [data-testid="stWidgetLabel"] p,
    [data-testid="stRadio"] label,
    [data-testid="stRadio"] label p {
        color: #C3D1E6 !important;
    }

    /* HERO BANNER */

    .yenos-hero {

        background: radial-gradient(
            ellipse at 50% 20%,
            rgba(157,187,228,0.18),
            transparent 55%
        ),
        linear-gradient(
            120deg,
            #15243C,
            #101A2C 60%,
            #203C40
        ) !important;

        border: 1px solid #536781 !important;

        box-shadow:
            0 0 30px rgba(157,187,228,0.07),
            inset 0 0 35px rgba(157,187,228,0.04);

    }

    /* LUMINOUS YENOS LOGO */

    .yenos-logo {

        color: #E7EFFF !important;

        text-shadow:
            0 0 8px rgba(199,221,251,0.65),
            0 0 20px rgba(157,187,228,0.35),
            0 0 40px rgba(157,187,228,0.15);

        animation: yenos-glow 6s ease-in-out infinite;

    }

    .yenos-tag,
    .yenos-kicker,
    .yenos-footer {
        color: #C3D1E6 !important;
    }

    /* MOON, RIBBON & STARS */

    .yenos-brand img,
    .yenos-hero img,
    .yenos-footer img {

        filter:
            brightness(1.35)
            drop-shadow(
                0 0 6px rgba(213,231,255,0.85)
            )
            drop-shadow(
                0 0 18px rgba(157,187,228,0.35)
            );

        animation: moonlight 6s ease-in-out infinite;

    }

    /* METRIC CARDS */

    [data-testid="stMetric"] {

        background: #20344D !important;
        border: 1px solid #394D65 !important;

        box-shadow:
            0 4px 15px rgba(0,0,0,0.12);

    }

    [data-testid="stMetricValue"],
    [data-testid="stMetricLabel"],
    [data-testid="stMetricLabel"] p {
        color: #E3EDFF !important;
    }

    [data-testid="stHorizontalBlock"]
    > div:nth-child(2)
    [data-testid="stMetric"] {
        background: #233B38 !important;
    }

    [data-testid="stHorizontalBlock"]
    > div:nth-child(3)
    [data-testid="stMetric"] {
        background: #393044 !important;
    }

    [data-testid="stHorizontalBlock"]
    > div:nth-child(4)
    [data-testid="stMetric"] {
        background: #293448 !important;
    }

    /* SELECT BOXES */

    [data-baseweb="select"] > div {
        background-color: #20344D !important;
        color: #E3EDFF !important;
        border-color: #536781 !important;
    }

    [data-baseweb="select"] span,
    [data-baseweb="select"] input {
        color: #E3EDFF !important;
    }

    [data-baseweb="popover"],
    [data-baseweb="menu"],
    [role="listbox"],
    [role="option"] {
        background: #20344D !important;
        color: #E3EDFF !important;
    }

    [role="option"]:hover {
        background: #394D65 !important;
    }

    /* BUTTONS */

    .stButton button,
    .stDownloadButton button {

        background: #20344D !important;
        color: #E3EDFF !important;
        border: 1px solid #536781 !important;

    }

    .stButton button[kind="primary"] {

        background: #C6DCEC !important;
        color: #111C2C !important;

        box-shadow:
            0 0 15px rgba(157,187,228,0.25);

    }

    .stButton button[kind="primary"] p {
        color: #111C2C !important;
    }

    /* DIVIDERS */

    hr {
        border-color: #394D65 !important;
    }

    /* ANIMATION */

    @keyframes yenos-glow {

        0%, 100% {
            text-shadow:
                0 0 8px rgba(199,221,251,0.5),
                0 0 20px rgba(157,187,228,0.2);
        }

        50% {
            text-shadow:
                0 0 12px rgba(199,221,251,0.8),
                0 0 30px rgba(157,187,228,0.4);
        }

    }

    @keyframes moonlight {

        0%, 100% {

            filter:
                brightness(1.25)
                drop-shadow(
                    0 0 6px rgba(213,231,255,0.6)
                );

        }

        50% {

            filter:
                brightness(1.45)
                drop-shadow(
                    0 0 12px rgba(213,231,255,0.9)
                );

        }

    }

    @media (prefers-reduced-motion: reduce) {

        .yenos-logo,
        .yenos-brand img,
        .yenos-hero img,
        .yenos-footer img {
            animation: none !important;
        }

    }

    </style>
    """)

# ==================================================
# YENOS — PREMIUM UI REFINEMENT
# ==================================================

if DARK_MODE:

    UI_BG = "#111C2C"
    UI_SURFACE = "#1B2B40"
    UI_HOVER = "#293E56"
    UI_TEXT = "#E3EDFF"
    UI_MUTED = "#B5C6DB"
    UI_BORDER = "#394D65"
    UI_ACCENT = "#C6DCEC"
    UI_ACTIVE = "#D5E7FF"
    UI_ACTIVE_TEXT = "#263B52"
    UI_TRACK = "#394D65"

else:

    UI_BG = "#FCFAF6"
    UI_SURFACE = "#EAF1F7"
    UI_HOVER = "#DCE8F2"
    UI_TEXT = "#344D66"
    UI_MUTED = "#526D85"
    UI_BORDER = "#D6DCE5"
    UI_ACCENT = "#7899B7"
    UI_ACTIVE = "#FFFFFF"
    UI_ACTIVE_TEXT = "#344D66"
    UI_TRACK = "#D6DCE5"


st.html(f"""
<style>

:root {{
    --yenos-bg: {UI_BG};
    --yenos-surface: {UI_SURFACE};
    --yenos-hover: {UI_HOVER};
    --yenos-text: {UI_TEXT};
    --yenos-muted: {UI_MUTED};
    --yenos-border: {UI_BORDER};
    --yenos-accent: {UI_ACCENT};
    --yenos-active: {UI_ACTIVE};
    --yenos-active-text: {UI_ACTIVE_TEXT};
    --yenos-track: {UI_TRACK};
}}


/* =====================================
   01. PAGE SPACING
   ===================================== */

[data-testid="stMainBlockContainer"],
section.main .block-container {{
    padding-top: 2.6rem !important;
    padding-bottom: 2rem !important;
    max-width: 1450px;
}}

[data-testid="stSidebarContent"] {{
    padding-top: 0.5rem !important;
}}

[data-testid="stSidebarUserContent"] {{
    padding-top: 1rem !important;
}}

.yenos-brand {{
    padding: 8px 8px 12px !important;
}}

.yenos-hero {{
    padding: 22px 16px !important;
    margin-bottom: 10px !important;
}}

.yenos-mood {{
    text-align: center;
    color: var(--yenos-muted);
    font-family: 'Cormorant Garamond', Georgia, serif;
    font-style: italic;
    font-size: 15px;
    padding: 2px 0 12px;
}}


/* =====================================
   02. PILL-SHAPED THEME SWITCH
   ===================================== */

[data-testid="stSidebar"]
[data-testid="stSegmentedControl"]
[role="group"] {{
    display: flex;
    width: 100%;
    background: var(--yenos-surface);
    border: 1px solid var(--yenos-border);
    border-radius: 999px;
    padding: 4px;
    gap: 4px;
}}

[data-testid="stSidebar"]
[data-testid="stSegmentedControl"] button {{
    flex: 1;
    border-radius: 999px !important;
    background: transparent !important;
    border: none !important;
    color: var(--yenos-muted) !important;
    font-size: 12px !important;
    font-weight: 500 !important;
    min-height: 36px;
    box-shadow: none;
}}

[data-testid="stSidebar"]
[data-testid="stSegmentedControl"]
button[aria-pressed="true"],

[data-testid="stSidebar"]
button[data-testid="stBaseButton-segmented_controlActive"] {{
    background: var(--yenos-active) !important;
    color: var(--yenos-active-text) !important;
    box-shadow: 0 2px 8px rgba(0,0,0,.10);
}}

[data-testid="stSidebar"]
[data-testid="stSegmentedControl"]
button[aria-pressed="true"] p,

[data-testid="stSidebar"]
button[data-testid="stBaseButton-segmented_controlActive"] p {{
    color: var(--yenos-active-text) !important;
}}

[data-testid="stSidebar"]
[data-testid="stSegmentedControl"] button:hover {{
    background: var(--yenos-hover);
}}


/* =====================================
   03. SIDEBAR NAVIGATION
   ===================================== */

[data-testid="stSidebar"]
[data-testid="stRadio"] label {{
    padding: 7px 10px;
    border-radius: 10px;
    margin: 2px 0;
    cursor: pointer;
}}

[data-testid="stSidebar"]
[data-testid="stRadio"] label:hover {{
    background: var(--yenos-hover);
}}

[data-testid="stSidebar"]
[data-testid="stRadio"] label:has(input:checked) {{
    background: var(--yenos-hover);
}}

[data-testid="stSidebar"]
[data-testid="stRadio"] label p {{
    color: var(--yenos-text) !important;
}}


/* =====================================
   04. DROPDOWN & SELECT BOX
   ===================================== */

[data-baseweb="select"],
[data-baseweb="select"] > div,
[data-baseweb="select"] [role="combobox"] {{
    background-color: var(--yenos-surface) !important;
    color: var(--yenos-text) !important;
    border-color: var(--yenos-border) !important;
    border-radius: 10px !important;
}}

[data-baseweb="select"] > div > div,
[data-baseweb="select"] input,
[data-baseweb="select"] span {{
    background-color: transparent !important;
    color: var(--yenos-text) !important;
}}

[data-baseweb="select"] svg {{
    fill: var(--yenos-text) !important;
    color: var(--yenos-text) !important;
}}

[data-baseweb="popover"],
[data-baseweb="menu"],
[role="listbox"],
[role="option"] {{
    background-color: var(--yenos-surface) !important;
    color: var(--yenos-text) !important;
}}

[role="option"] * {{
    color: var(--yenos-text) !important;
}}

[role="option"]:hover,
[role="option"][aria-selected="true"] {{
    background: var(--yenos-hover) !important;
}}


/* =====================================
   05. SLIDERS
   ===================================== */

[data-testid="stSlider"] {{
    color: var(--yenos-text) !important;
}}

[data-testid="stSlider"] p,
[data-testid="stSlider"] span {{
    color: var(--yenos-text) !important;
}}

[data-testid="stSlider"]
[data-testid="stTickBarMin"],

[data-testid="stSlider"]
[data-testid="stTickBarMax"] {{
    color: var(--yenos-muted) !important;
}}

[data-baseweb="slider"] [role="slider"] {{
    background-color: var(--yenos-accent) !important;
    border: 2px solid var(--yenos-accent) !important;
    box-shadow: 0 0 8px rgba(145,181,210,.25);
}}


/* =====================================
   06. DATA TABLE CONTAINERS
   ===================================== */

[data-testid="stDataFrame"],
[data-testid="stTable"] {{
    border: 1px solid var(--yenos-border);
    border-radius: 12px;
    overflow: hidden;
}}

.yenos-table-wrapper {{
    width: 100%;
    max-height: 420px;
    overflow: auto;
    border: 1px solid var(--yenos-border);
    border-radius: 12px;
    background: var(--yenos-bg);
}}

.yenos-table {{
    width: 100%;
    border-collapse: separate;
    border-spacing: 0;
    font-size: 13px;
    color: var(--yenos-text);
}}

.yenos-table th {{
    background: var(--yenos-surface);
    color: var(--yenos-text);
    font-weight: 600;
    padding: 12px;
    border-bottom: 1px solid var(--yenos-border);
    position: sticky;
    top: 0;
    z-index: 1;
    white-space: nowrap;
}}

.yenos-table td {{
    padding: 10px 12px;
    border-bottom: 1px solid var(--yenos-border);
    color: var(--yenos-text);
    white-space: nowrap;
}}

.yenos-table tbody tr:hover {{
    background: var(--yenos-hover);
}}


/* =====================================
   07. EXPANDERS
   ===================================== */

[data-testid="stExpander"] details {{
    background: var(--yenos-surface) !important;
    border: 1px solid var(--yenos-border) !important;
    border-radius: 12px;
}}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p {{
    color: var(--yenos-text) !important;
}}


/* =====================================
   08. ALERTS & INFORMATION BOXES
   ===================================== */

[data-testid="stAlert"] {{
    background: var(--yenos-surface) !important;
    border: 1px solid var(--yenos-border);
    border-radius: 12px;
}}

[data-testid="stAlert"] p {{
    color: var(--yenos-text) !important;
}}


/* =====================================
   09. BUTTONS
   ===================================== */

.stButton button,
.stDownloadButton button {{
    border-radius: 12px !important;
    border-color: var(--yenos-border) !important;
}}

.stButton button:hover,
.stDownloadButton button:hover {{
    box-shadow: 0 3px 12px rgba(145,181,210,.18);
    transform: translateY(-1px);
}}


/* =====================================
   10. SMOOTH TRANSITIONS
   ===================================== */

.stApp,
[data-testid="stMain"],
[data-testid="stSidebar"],
[data-testid="stHeader"],
[data-testid="stMetric"],
[data-baseweb="select"] > div,
.yenos-hero,
.yenos-brand,
.yenos-logo,
.yenos-tag,
.yenos-footer,
.yenos-table-wrapper,
button,
h1, h2, h3 {{
    transition:
        background-color .4s ease,
        color .4s ease,
        border-color .4s ease,
        box-shadow .4s ease,
        text-shadow .4s ease,
        filter .4s ease;
}}


/* =====================================
   11. ELEGANT SCROLLBAR
   ===================================== */

::-webkit-scrollbar {{
    width: 7px;
    height: 7px;
}}

::-webkit-scrollbar-track {{
    background: var(--yenos-bg);
}}

::-webkit-scrollbar-thumb {{
    background: var(--yenos-border);
    border-radius: 20px;
}}

::-webkit-scrollbar-thumb:hover {{
    background: var(--yenos-accent);
}}


/* =====================================
   12. KEYBOARD ACCESSIBILITY
   ===================================== */

button:focus-visible,
[role="slider"]:focus-visible,
[role="combobox"]:focus-visible {{
    outline: 2px solid var(--yenos-accent);
    outline-offset: 3px;
}}


/* =====================================
   13. MOBILE RESPONSIVENESS
   ===================================== */

@media (max-width: 768px) {{

    [data-testid="stMainBlockContainer"] {{
        padding-top: 2.5rem !important;
        padding-left: 1rem !important;
        padding-right: 1rem !important;
    }}

    .yenos-hero {{
        padding: 18px 10px !important;
    }}

    .yenos-logo {{
        font-size: 32px !important;
        letter-spacing: 6px !important;
    }}

    h1 {{
        font-size: 32px !important;
    }}

    [data-testid="stMetric"] {{
        padding: 12px !important;
    }}

}}


/* =====================================
   14. REDUCED MOTION
   ===================================== */

@media (prefers-reduced-motion: reduce) {{

    .stApp *,
    .stApp *::before,
    .stApp *::after {{
        animation: none !important;
        transition: none !important;
    }}

}}

</style>
""")

# ==================================================
# SIGNATURE ORNAMENT
# Crescent Moon + Stars + Silk Ribbon
# ==================================================


import base64

ORNAMENT_SVG = """
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 220 100">
    <defs>
        <linearGradient id="moon" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#D6E5F3"/>
            <stop offset="100%" stop-color="#91B5D2"/>
        </linearGradient>
    </defs>

    <path d="M116 6 A25 25 0 1 0 135 44 A23 23 0 0 1 116 6Z"
          fill="url(#moon)"/>

    <g fill="#91B5D2">
        <path d="M65 12 Q65 23 76 23 Q65 23 65 34 Q65 23 54 23 Q65 23 65 12Z"/>
        <path d="M157 5 Q157 13 165 13 Q157 13 157 21 Q157 13 149 13 Q157 13 157 5Z"/>
        <path d="M174 34 Q174 42 182 42 Q174 42 174 50 Q174 42 166 42 Q174 42 174 34Z"/>
        <circle cx="48" cy="43" r="2"/>
        <circle cx="150" cy="45" r="2"/>
        <circle cx="85" cy="8" r="1.5"/>
    </g>

    <g fill="#C6DCEC" stroke="#7899B7" stroke-width="1.2">
        <path d="M110 65 C73 39 70 79 110 65 C147 39 150 79 110 65Z"/>
        <path d="M106 66 Q89 78 90 90 L98 85 L102 90 Q100 77 114 66Z"/>
        <path d="M114 66 Q131 78 130 90 L122 85 L118 90 Q120 77 106 66Z"/>
        <ellipse cx="110" cy="65" rx="5" ry="6"/>
    </g>
</svg>
"""

encoded_svg = base64.b64encode(
    ORNAMENT_SVG.encode("utf-8")
).decode("utf-8")

ORNAMENT = f'<img src="data:image/svg+xml;base64,{encoded_svg}" width="160" alt="YENOS Moon and Ribbon">'


# ==================================================
# LOAD DATA
# ==================================================

@st.cache_data
def load_data():

    math = pd.read_csv(
        BASE / "data/student_math.csv"
    )

    por = pd.read_csv(
        BASE / "data/student_portuguese.csv"
    )

    return math, por


df_math, df_por = load_data()


# ==================================================
# LOAD RESULTS
# ==================================================

@st.cache_data
def load_results(filename):

    return pd.read_csv(
        BASE / "results" / filename
    )


# ==================================================
# LOAD PREDICTION MODELS
# ==================================================

@st.cache_resource
def load_model(scenario):

    filename = (
        "early_prediction.joblib"
        if scenario == "Early Prediction"
        else "later_prediction.joblib"
    )

    return joblib.load(
        BASE / "models" / filename
    )


# ==================================================
# SIDEBAR
# ==================================================


st.sidebar.html(
    f"""
    <div class="yenos-brand">
        {ORNAMENT}
        <div class="yenos-logo">
            YENOS
        </div>
        <div class="yenos-tag">
            Small beginnings.<br>
            Lasting value.
        </div>
    </div>
    """
)

st.sidebar.caption(
    "Applied Statistics & Data Analytics"
)

st.sidebar.divider()

page = st.sidebar.radio(
    "THE RESEARCH COLLECTION",
    [
        "Overview",
        "Exploratory Analysis",
        "Statistical Analysis",
        "Predictive Analytics",
        "Research Findings"
    ]
)

st.sidebar.divider()

st.sidebar.markdown(
    "**✧ Project 001**"
)

st.sidebar.caption(
    "Student Performance Analytics"
)

st.sidebar.caption(
    "Developed by Yenii Tran · 2026"
)

st.sidebar.markdown(
    "☾ ── ୨ৎ ── ✧"
)

# YENOS APPEARANCE SWITCH

st.sidebar.segmented_control(
    "Appearance",
    options=["☀ Daylight", "☾ Moonlight"],
    selection_mode="single",
    key="yenos_theme",
    label_visibility="collapsed",
    on_change=lambda: None
)

if DARK_MODE:
    mood = "Luminous by night."
else:
    mood = "Elegant by day."

st.sidebar.html(
    f'<div class="yenos-mood">{mood}</div>'
)

# ==================================================
# YENOS — FINAL UI OVERRIDES
# ==================================================

st.html("""
<style>

/* PILL THEME SWITCH */

[data-testid="stSegmentedControl"]
[data-baseweb="button-group"] {
    border-radius: 999px !important;
    overflow: hidden;
}

[data-testid="stSegmentedControl"] button {
    border-radius: 999px !important;
    margin: 3px !important;
    padding: 8px 12px !important;
    background: var(--yenos-surface) !important;
    color: var(--yenos-text) !important;
    border: 1px solid var(--yenos-border) !important;
}

[data-testid="stSegmentedControl"] button * {
    color: var(--yenos-text) !important;
}

/* SELECTED THEME */

[data-testid="stSegmentedControl"]
button[aria-pressed="true"],

[data-testid="stSegmentedControl"]
button[data-testid*="Active"] {
    background: var(--yenos-active) !important;
    border-radius: 999px !important;
    color: var(--yenos-active-text) !important;
    box-shadow: 0 0 10px rgba(145,181,210,.20);
}

[data-testid="stSegmentedControl"]
button[aria-pressed="true"] *,

[data-testid="stSegmentedControl"]
button[data-testid*="Active"] * {
    color: var(--yenos-active-text) !important;
}

/* DROPDOWN — FULL COLOR OVERRIDE */

.stSelectbox [data-baseweb="select"],
.stSelectbox [data-baseweb="select"] > div,
.stSelectbox [data-baseweb="select"] > div > div,
.stSelectbox [data-baseweb="select"] input,
.stSelectbox [role="combobox"] {
    background: var(--yenos-surface) !important;
    background-color: var(--yenos-surface) !important;
    color: var(--yenos-text) !important;
    border-color: var(--yenos-border) !important;
    box-shadow: none !important;
}

.stSelectbox [data-baseweb="select"] * {
    color: var(--yenos-text) !important;
}

.stSelectbox [data-baseweb="select"] svg {
    fill: var(--yenos-text) !important;
}

/* DROPDOWN MENU */

[data-baseweb="popover"],
[data-baseweb="menu"],
[data-baseweb="menu"] li,
[role="listbox"],
[role="option"] {
    background: var(--yenos-surface) !important;
    color: var(--yenos-text) !important;
}

[role="option"]:hover {
    background: var(--yenos-hover) !important;
}

/* SIDEBAR SPACING */

[data-testid="stSidebar"]
[data-testid="stVerticalBlock"] {
    gap: 0.65rem;
}

.yenos-brand {
    margin-bottom: 0 !important;
}

.yenos-mood {
    padding: 0 0 8px !important;
    margin-top: 0 !important;
}

</style>
""")

# ==================================================
# YENOS HERO BANNER
# ==================================================

st.html(
    f"""
    <div class="yenos-hero">
        {ORNAMENT}
        <div class="yenos-logo">
            YENOS
        </div>
        <div class="yenos-kicker">
            THE RESEARCH COLLECTION · NO. 001
        </div>
        <div class="yenos-tag">
            Small beginnings. Lasting value.
        </div>
    </div>
    """
)

# ==================================================
# CHART CONFIGURATION
# ==================================================


def show_chart(chart):

    grid_color = (
        "#35445A"
        if DARK_MODE
        else "#E3E9EF"
    )

    chart = (
        chart
        .configure_view(
            stroke=None
        )
        .configure_axis(
            labelColor=INK,
            titleColor=INK,
            gridColor=grid_color,
            domainColor=SILVER,
            tickColor=SILVER
        )
        .configure_legend(
            labelColor=INK,
            titleColor=INK
        )
        .configure_title(
            color=INK
        )
        .configure(
            background=IVORY
        )
    )

    st.altair_chart(
        chart,
        use_container_width=True,
        theme=None
    )

# ==================================================
# YENOS THEMED DATA TABLE
# ==================================================

def show_table(
    data,
    hide_index=False,
    use_container_width=True
):

    table_html = data.to_html(
        index=not hide_index,
        classes="yenos-table",
        border=0,
        escape=True
    )

    st.html(
        f"""
        <div class="yenos-table-wrapper"
             tabindex="0"
             aria-label="Research data table">
            {table_html}
        </div>
        """
    )

# ==================================================
# SUBJECT SELECTOR
# ==================================================

def select_subject():

    subject = st.selectbox(
        "Select Subject",
        [
            "Mathematics",
            "Portuguese"
        ]
    )

    df = (
        df_math
        if subject == "Mathematics"
        else df_por
    )

    return subject, df


# ==================================================
# PAGE 01 — OVERVIEW
# ==================================================

if page == "Overview":

    st.title(
        "Student Performance Analytics"
    )

    st.markdown(
        "An interactive dashboard exploring academic "
        "performance through applied statistics, "
        "data analytics and machine learning."
    )

    st.caption(
        "An exploration of education through data."
    )

    subject, df = select_subject()

    # KEY PERFORMANCE INDICATORS

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Student Records",
        len(df)
    )

    c2.metric(
        "Average Grade",
        f"{df['G3'].mean():.2f}"
    )

    c3.metric(
        "Pass Rate",
        f"{(df['G3'] >= 10).mean() * 100:.1f}%"
    )

    c4.metric(
        "Average Absences",
        f"{df['absences'].mean():.2f}"
    )

    st.divider()

    left, right = st.columns(2)

    # FINAL GRADE DISTRIBUTION

    with left:

        st.subheader(
            "✧ Final Grade Distribution"
        )

        distribution = (
            df["G3"]
            .value_counts()
            .reindex(
                range(21),
                fill_value=0
            )
            .rename_axis("Grade")
            .reset_index(name="Students")
        )

        chart = (
            alt.Chart(distribution)
            .mark_bar(
                cornerRadiusTopLeft=4,
                cornerRadiusTopRight=4
            )
            .encode(

                x=alt.X(
                    "Grade:O",
                    title="Final Grade",
                    sort="ascending"
                ),

                y=alt.Y(
                    "Students:Q",
                    title="Number of Students"
                ),

                color=alt.condition(
                    alt.datum.Grade >= 10,
                    alt.value(SAGE),
                    alt.value(BLUE)
                ),

                tooltip=[
                    "Grade",
                    "Students"
                ]

            )
            .properties(height=310)
        )

        show_chart(chart)

        st.caption(
            "Blue: below passing grade · "
            "Sage green: passing grade"
        )

    # PASS RATE BY STUDY TIME

    with right:

        st.subheader(
            "✧ Pass Rate by Study Time"
        )

        pass_rate = (
            df.assign(
                Pass=df["G3"] >= 10
            )
            .groupby("studytime")["Pass"]
            .mean()
            .mul(100)
            .reset_index(name="Rate")
        )

        labels = {
            1: "<2 hours",
            2: "2–5 hours",
            3: "5–10 hours",
            4: ">10 hours"
        }

        pass_rate["Study Time"] = (
            pass_rate["studytime"]
            .map(labels)
        )

        chart = (
            alt.Chart(pass_rate)
            .mark_bar(
                color=BLUE,
                cornerRadiusTopLeft=4,
                cornerRadiusTopRight=4
            )
            .encode(

                x=alt.X(
                    "Study Time:N",
                    title="Weekly Study Time",
                    sort=list(labels.values()),
                    axis=alt.Axis(
                        labelAngle=0
                    )
                ),

                y=alt.Y(
                    "Rate:Q",
                    title="Pass Rate (%)",
                    scale=alt.Scale(
                        domain=[0, 100]
                    )
                ),

                tooltip=[
                    "Study Time",
                    alt.Tooltip(
                        "Rate:Q",
                        format=".2f"
                    )
                ]

            )
            .properties(height=310)
        )

        show_chart(chart)

    st.divider()

    st.subheader(
        "✧ Dataset Preview"
    )

    st.dataframe(
        df.head(20),
        use_container_width=True
    )

    st.download_button(
        "Download Selected Dataset",
        data=df.to_csv(index=False),
        file_name=f"yenos_{subject.lower()}_data.csv",
        mime="text/csv"
    )


# ==================================================
# PAGE 02 — EXPLORATORY DATA ANALYSIS
# ==================================================

elif page == "Exploratory Analysis":

    st.title(
        "Exploratory Data Analysis"
    )

    st.markdown(
        "Discover patterns, distributions and "
        "relationships within the student dataset."
    )

    subject, df = select_subject()

    st.subheader(
        "✧ Descriptive Statistics"
    )

    st.dataframe(
        df.describe().round(3),
        use_container_width=True
    )

    st.divider()

    st.subheader(
        "✧ Explore Relationships"
    )

    numerical = (
        df.select_dtypes(
            include=np.number
        )
        .columns
        .tolist()
    )

    feature = st.selectbox(
        "Select Explanatory Variable",
        [
            c for c in numerical
            if c != "G3"
        ]
    )

    chart = (
        alt.Chart(df)
        .mark_circle(
            color=BLUE,
            size=65,
            opacity=0.55
        )
        .encode(

            x=alt.X(
                field=feature,
                type="quantitative",
                title=feature
            ),

            y=alt.Y(
                "G3:Q",
                title="Final Grade"
            ),

            tooltip=[
                feature,
                "G3"
            ]

        )
        .properties(height=350)
    )

    show_chart(chart)

    correlation = df[feature].corr(
        df["G3"]
    )

    st.metric(
        "Pearson Correlation",
        f"{correlation:.4f}"
    )

    st.caption(
        "Correlation does not imply causation."
    )

    st.divider()

    st.subheader(
        "✧ Correlation Matrix"
    )

    st.dataframe(
        df[numerical]
        .corr()
        .round(3),
        use_container_width=True
    )


# ==================================================
# PAGE 03 — STATISTICAL ANALYSIS
# ==================================================

elif page == "Statistical Analysis":

    st.title(
        "Statistical Analysis"
    )

    st.markdown(
        "Hypothesis testing and statistical inference "
        "for understanding academic performance."
    )

    results = load_results(
        "statistical_tests.csv"
    )

    st.subheader(
        "✧ Hypothesis Testing Results"
    )

    st.dataframe(
        results,
        use_container_width=True
    )

    st.info(
        "Statistical significance should be interpreted "
        "alongside effect sizes, assumptions "
        "and practical relevance."
    )

    st.divider()

    st.subheader(
        "✧ Statistical Interpretation"
    )

    st.markdown("""
    **Significance Level**

    The significance level determines the threshold
    for rejecting the null hypothesis.

    **P-value**

    The probability, assuming the null hypothesis
    and statistical model are true, of observing a
    test statistic at least as extreme as the one
    obtained.

    **Practical Significance**

    Statistical significance does not necessarily
    imply a meaningful real-world effect.

    **Association and Causation**

    Observational relationships should not be
    interpreted as causal effects without an
    appropriate research design.
    """)

    st.download_button(
        "Download Statistical Results",
        data=results.to_csv(index=False),
        file_name="yenos_statistical_results.csv",
        mime="text/csv"
    )


# ==================================================
# PAGE 04 — PREDICTIVE ANALYTICS
# ==================================================

elif page == "Predictive Analytics":

    st.title(
        "Predictive Analytics"
    )

    st.markdown(
        "Comparing regression models and exploring "
        "student performance predictions."
    )

    performance = load_results(
        "model_performance.csv"
    )

    best = load_results(
        "best_models.csv"
    )

    st.subheader(
        "✧ Selected Models"
    )

    st.dataframe(
        best.round(4),
        use_container_width=True
    )

    st.divider()

    st.subheader(
        "✧ Model Performance Comparison"
    )

    metric = st.selectbox(
        "Evaluation Metric",
        [
            "RMSE",
            "MAE",
            "R2"
        ]
    )

    descriptions = {

        "RMSE":
            "Root Mean Squared Error — "
            "lower values indicate better performance.",

        "MAE":
            "Mean Absolute Error — "
            "lower values indicate better performance.",

        "R2":
            "Coefficient of Determination — "
            "higher values generally indicate better fit."

    }

    st.caption(
        descriptions[metric]
    )

    chart = (
        alt.Chart(performance)
        .mark_bar()
        .encode(

            x=alt.X(
                "Model:N",
                title="Regression Model",
                axis=alt.Axis(
                    labelAngle=-15
                )
            ),

            xOffset="Scenario:N",

            y=alt.Y(
                field=metric,
                type="quantitative",
                title=metric
            ),

            color=alt.Color(
                "Scenario:N",
                scale=alt.Scale(

                    domain=[
                        "Early Prediction",
                        "Later Prediction"
                    ],

                    range=[
                        BLUE,
                        SAGE
                    ]

                )
            ),

            tooltip=[

                "Model",

                "Scenario",

                alt.Tooltip(
                    field=metric,
                    type="quantitative",
                    format=".4f"
                )

            ]

        )
        .properties(height=330)
    )

    show_chart(chart)

    # CROSS-VALIDATION

    if (
        BASE / "results/cross_validation.csv"
    ).exists():

        st.divider()

        st.subheader(
            "✧ Cross-validation Results"
        )

        cross_validation = load_results(
            "cross_validation.csv"
        )

        st.dataframe(
            cross_validation.round(4),
            use_container_width=True
        )

    st.divider()

    # INTERACTIVE PREDICTION

    st.subheader(
        "☾ Interactive Grade Prediction"
    )

    st.caption(
        "Mathematics dataset · Educational demonstration"
    )

    scenario = st.selectbox(
        "Prediction Scenario",
        [
            "Early Prediction",
            "Later Prediction"
        ]
    )

    if scenario == "Early Prediction":

        st.info(
            "Explore prediction using the variables "
            "included in the early prediction model."
        )

    else:

        st.info(
            "Explore prediction using the variables "
            "included in the later prediction model."
        )

    model = load_model(scenario)

    features = list(
        model.feature_names_in_
    )

    student_id = st.selectbox(
        "Select an Example Student Record",
        df_math.index.tolist()
    )

    input_data = df_math.loc[
        [student_id],
        features
    ].copy()

    st.caption(
        "Modify selected attributes. Other features "
        "remain fixed at the example record values."
    )

    # STUDENT INPUT VARIABLES

    left, right = st.columns(2)

    with left:

        if "studytime" in features:

            input_data["studytime"] = st.slider(
                "Study Time Category",
                1,
                4,
                int(
                    input_data["studytime"].iloc[0]
                ),
                key=f"{scenario}_{student_id}_studytime"
            )

            st.caption(
                "1: <2h | 2: 2–5h | "
                "3: 5–10h | 4: >10h"
            )

        if "failures" in features:

            input_data["failures"] = st.slider(
                "Previous Class Failures",
                0,
                3,
                int(
                    input_data["failures"].iloc[0]
                ),
                key=f"{scenario}_{student_id}_failures"
            )

    with right:

        for grade in ["G1", "G2"]:

            if grade in features:

                input_data[grade] = st.slider(
                    grade + " Grade",
                    0,
                    20,
                    int(
                        input_data[grade].iloc[0]
                    ),
                    key=f"{scenario}_{student_id}_{grade}"
                )

    with st.expander(
        "View Complete Model Input"
    ):

       show_table(
            input_data,
            use_container_width=True
        )

    if st.button(
        "✧ Predict Final Grade",
        type="primary"
    ):

        prediction = model.predict(
            input_data
        )[0]

        st.metric(
            "Predicted Final Grade",
            f"{prediction:.2f} / 20"
        )

        st.caption(
            "Educational demonstration only. "
            "Predictions may fall outside the grade scale. "
            "Changing inputs does not establish "
            "causal effects."
        )

    st.divider()

    # FEATURE IMPORTANCE

    st.subheader(
        "✧ Feature Importance — Later Prediction"
    )

    importance = load_results(
        "feature_importance.csv"
    )

    top_features = (
        importance
        .sort_values(
            "Importance",
            ascending=False
        )
        .head(10)
    )

    chart = (
        alt.Chart(top_features)
        .mark_bar(
            color=SAGE
        )
        .encode(

            x=alt.X(
                "Importance:Q",
                title="Feature Importance"
            ),

            y=alt.Y(
                "Feature:N",
                sort="-x",
                title="Predictive Feature"
            ),

            tooltip=[

                "Feature",

                alt.Tooltip(
                    "Importance:Q",
                    format=".4f"
                )

            ]

        )
        .properties(height=330)
    )

    show_chart(chart)

    st.caption(
        "Feature importance describes model behavior, "
        "not causal impact."
    )


# ==================================================
# PAGE 05 — RESEARCH FINDINGS
# ==================================================

elif page == "Research Findings":

    st.title(
        "Research Findings"
    )

    st.markdown(
        "Research insights, methodological limitations "
        "and technical competencies."
    )

    st.subheader(
        "☾ Research Objective"
    )

    st.markdown("""
    This project investigates factors associated with
    student academic performance and explores the
    predictive ability of regression models under
    different information-availability scenarios.
    """)

    st.divider()

    st.subheader(
        "✧ Key Insights"
    )

    st.markdown("""
    - Previous academic grades provide useful
      information for predicting final performance.

    - The second-period grade (G2) is a prominent
      predictive feature in the later prediction model.

    - Academic performance should be interpreted
      using multiple factors rather than a single
      explanatory variable.

    - Predictive accuracy should be considered
      alongside the availability of information
      at the time of prediction.
    """)

    st.divider()

    st.subheader(
        "✧ Research Limitations"
    )

    st.markdown("""
    - The dataset represents a limited educational
      context.

    - Statistical associations do not establish
      causation.

    - Predictive performance may not generalize
      to other student populations.

    - Early prediction requires verifying when
      each explanatory variable becomes available.

    - The application is not intended for
      high-stakes educational decisions.
    """)

    st.divider()

    st.subheader(
        "✧ Technical Skills"
    )

    left, right = st.columns(2)

    with left:

        st.markdown("""
        **Statistical Analysis**

        - Descriptive Statistics
        - Exploratory Data Analysis
        - Correlation Analysis
        - Hypothesis Testing
        - Statistical Inference
        """)

    with right:

        st.markdown("""
        **Predictive Analytics**

        - Regression Modeling
        - Cross-validation
        - Model Evaluation
        - Feature Importance
        - Interactive Dashboard Development
        """)

    st.divider()

    st.subheader(
        "✧ Technology Stack"
    )

    st.markdown("""
    `Python` · `Pandas` · `NumPy` ·
    `Scikit-learn` · `Altair` · `Streamlit` ·
    `Joblib` · `GitHub`
    """)

    st.divider()

    st.subheader(
        "☾ About YENOS"
    )

    st.markdown("""
    YENOS is a personal research and analytics
    portfolio dedicated to learning, statistical
    exploration and data-driven problem solving.

    A collection of small beginnings, thoughtful
    research and meaningful discoveries.

    **Small beginnings. Lasting value.**
    """)


# ==================================================
# YENOS SIGNATURE FOOTER
# ==================================================

st.divider()

st.html(
    f"""
    <div class="yenos-footer">

        {ORNAMENT}

        <div style="font-size: 23px;">
            ✧ ── ☾ ── ୨ৎ ── ✧
        </div>

        <div class="yenos-logo"
             style="font-size: 30px;">
            YENOS
        </div>

        <div style="
            font-size: 10px;
            letter-spacing: 3px;
            margin-bottom: 12px;
        ">
            THE RESEARCH COLLECTION
        </div>

        Project 001 · Student Performance Analytics

        <br>

        Applied Statistics & Data Analytics

        <br>

        Developed by Yenii Tran · 2026

        <br><br>

        <i>
            Small beginnings. Lasting value.
        </i>

        <br>

        <span style="
            font-size: 11px;
            color: #7899B7;
        ">
            Designed with curiosity, grace & purpose.
        </span>

        <br><br>

        © 2026 YENOS

    </div>
    """
)
