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

theme = st.sidebar.radio(
    "Appearance",
    ["☀ Daylight", "☾ Moonlight"],
    horizontal=True,
    key="yenos_theme"
)

DARK_MODE = theme == "☾ Moonlight"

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

        st.dataframe(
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
