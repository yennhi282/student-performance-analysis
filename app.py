import streamlit as st
import pandas as pd
import numpy as np
import joblib
from pathlib import Path

# PAGE CONFIGURATION

st.set_page_config(
    page_title="Student Performance Analytics",
    page_icon="🎓",
    layout="wide"
)

BASE = Path(__file__).resolve().parent

# LOAD DATA

@st.cache_data
def load_data():
    math = pd.read_csv(BASE / "data/student_math.csv")
    por = pd.read_csv(BASE / "data/student_portuguese.csv")
    return math, por

df_math, df_por = load_data()

@st.cache_resource
def load_model(scenario):
    filename = (
        "early_prediction.joblib"
        if scenario == "Early Prediction"
        else "later_prediction.joblib"
    )
    return joblib.load(BASE / "models" / filename)

# SIDEBAR

st.sidebar.title("🎓 Student Analytics")

st.sidebar.caption(
    "Applied Statistics & Data Analytics"
)

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Exploratory Analysis",
        "Statistical Analysis",
        "Predictive Analytics",
        "Research Findings"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    "Personal Portfolio Project | Applied Statistics"
)

# PAGE 1: OVERVIEW

if page == "Overview":

    st.title("Student Performance Analytics")

    st.markdown(
        "An interactive dashboard exploring academic "
        "performance through statistical analysis "
        "and machine learning."
    )

    subject = st.selectbox(
        "Select Subject",
        ["Mathematics", "Portuguese"]
    )

    df = df_math if subject == "Mathematics" else df_por

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Student Records", len(df))
    c2.metric("Average Grade", f"{df['G3'].mean():.2f}")
    c3.metric("Pass Rate", f"{(df['G3'] >= 10).mean()*100:.1f}%")
    c4.metric("Average Absences", f"{df['absences'].mean():.2f}")

    st.divider()

    left, right = st.columns(2)

    with left:

        st.subheader("Final Grade Distribution")

        distribution = (
            df["G3"]
            .value_counts()
            .reindex(range(21), fill_value=0)
        )

        st.bar_chart(distribution)

    with right:

        st.subheader("Pass Rate by Study Time")

        pass_rate = (
            df.assign(Pass=df["G3"] >= 10)
            .groupby("studytime")["Pass"]
            .mean() * 100
        )

        pass_rate.index = pass_rate.index.map({
            1: "<2 hours",
            2: "2–5 hours",
            3: "5–10 hours",
            4: ">10 hours"
        })

        st.bar_chart(pass_rate)

    st.subheader("Dataset Preview")

    st.dataframe(df.head(20), use_container_width=True)

# PAGE 2: EXPLORATORY ANALYSIS

elif page == "Exploratory Analysis":

    st.title("Exploratory Data Analysis")

    subject = st.selectbox(
        "Select Subject",
        ["Mathematics", "Portuguese"]
    )

    df = df_math if subject == "Mathematics" else df_por

    st.subheader("Descriptive Statistics")

    st.dataframe(df.describe().round(3))

    st.subheader("Explore Relationships")

    numerical = df.select_dtypes(
        include=np.number
    ).columns.tolist()

    feature = st.selectbox(
        "Select Explanatory Variable",
        [c for c in numerical if c != "G3"]
    )

    st.scatter_chart(
        df,
        x=feature,
        y="G3"
    )

    correlation = df[feature].corr(df["G3"])

    st.metric(
        "Pearson Correlation",
        f"{correlation:.4f}"
    )

    st.caption(
        "Correlation does not imply causation."
    )

    st.subheader("Correlation Matrix")

    st.dataframe(
        df[numerical].corr().round(3)
    )

# PAGE 3: STATISTICAL ANALYSIS

elif page == "Statistical Analysis":

    st.title("Statistical Analysis")

    st.markdown(
        "Hypothesis testing and statistical inference."
    )

    results = pd.read_csv(
        BASE / "results/statistical_tests.csv"
    )

    st.dataframe(
        results,
        use_container_width=True
    )

    st.info(
        "Statistical significance should be interpreted "
        "alongside effect sizes, assumptions and "
        "practical relevance."
    )

# PAGE 4: PREDICTIVE ANALYTICS

elif page == "Predictive Analytics":

    st.title("Predictive Analytics")

    performance = pd.read_csv(
        BASE / "results/model_performance.csv"
    )

    best = pd.read_csv(
        BASE / "results/best_models.csv"
    )

    st.subheader("Selected Models")

    st.dataframe(best.round(4))

    metric = st.selectbox(
        "Evaluation Metric",
        ["RMSE", "MAE", "R2"]
    )

    comparison = performance.pivot(
        index="Model",
        columns="Scenario",
        values=metric
    )

    st.bar_chart(comparison)

    st.divider()

    st.subheader("Interactive Grade Prediction")

    scenario = st.selectbox(
        "Prediction Scenario",
        ["Early Prediction", "Later Prediction"]
    )

    model = load_model(scenario)

    features = list(model.feature_names_in_)

    student_id = st.selectbox(
        "Select an Example Student Record",
        df_math.index.tolist()
    )

    input_data = df_math.loc[
        [student_id], features
    ].copy()

    st.caption(
        "Modify selected attributes. Other features "
        "remain fixed at the example record values."
    )

    if "studytime" in features:

        input_data["studytime"] = st.slider(
            "Study Time Category",
            1, 4,
            int(input_data["studytime"].iloc[0])
        )

    if "failures" in features:

        input_data["failures"] = st.slider(
            "Previous Class Failures",
            0, 3,
            int(input_data["failures"].iloc[0])
        )

    for grade in ["G1", "G2"]:

        if grade in features:

            input_data[grade] = st.slider(
                grade + " Grade",
                0, 20,
                int(input_data[grade].iloc[0])
            )

    with st.expander("View Complete Model Input"):
        st.dataframe(input_data)

    if st.button("Predict Final Grade", type="primary"):

        prediction = model.predict(input_data)[0]

        st.metric(
            "Predicted Final Grade",
            f"{prediction:.2f} / 20"
        )

        st.caption(
            "Educational demonstration only. "
            "Predictions may fall outside the grade scale."
        )

    st.divider()

    st.subheader("Feature Importance — Later Prediction")

    importance = pd.read_csv(
        BASE / "results/feature_importance.csv"
    )

    st.bar_chart(
        importance.head(10).set_index("Feature")["Importance"]
    )

# PAGE 5: RESEARCH FINDINGS

elif page == "Research Findings":

    st.title("Research Findings")

    st.subheader("Key Insights")

    st.markdown("""
    - Previous academic grades provide useful
      information for predicting final performance.
    - The second-period grade (G2) is a prominent
      predictive feature in the later prediction model.
    - Academic performance should be interpreted
      using multiple factors rather than a single variable.
    """)

    st.subheader("Limitations")

    st.markdown("""
    - The dataset represents a limited educational context.
    - Statistical associations do not establish causation.
    - Predictive performance may not generalize to
      other student populations.
    - Early prediction requires verifying when each
      explanatory variable becomes available.
    - The application is not intended for high-stakes
      educational decisions.
    """)

    st.subheader("Technical Skills")

    st.markdown("""
    - Python Programming
    - Data Cleaning and Validation
    - Exploratory Data Analysis
    - Statistical Inference
    - Regression Modeling
    - Cross-validation
    - Model Evaluation
    - Interactive Dashboard Development
    """)

# FOOTER

st.divider()

st.caption(
    "Student Performance Analysis | "
    "Applied Statistics Portfolio Project"
)
[theme]
base = "light"
primaryColor = "#344D66"
backgroundColor = "#FCFAF6"
secondaryBackgroundColor = "#EAF1F7"
textColor = "#344D66"
font = "sans serif"
