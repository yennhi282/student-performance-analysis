
# Student Performance Analysis

An Applied Statistics & Data Analytics Project

## 1. Project Overview

This project investigates factors associated with students' academic performance using statistical analysis and data-driven methods.

The objective is to identify meaningful patterns, examine relationships between variables, and develop insights that may support educational decision-making.

## 2. Research Objectives

- Explore the distribution of academic performance.
- Identify factors associated with student achievement.
- Examine relationships between explanatory variables and academic outcomes.
- Develop and evaluate statistical models.

## 3. Research Methodology

Planned methods include:

- Data Cleaning and Preprocessing
- Exploratory Data Analysis (EDA)
- Descriptive Statistics
- Confidence Intervals
- Hypothesis Testing
- Correlation Analysis
- Regression Analysis
- Model Evaluation

## 4. Tools & Technologies

- Python
- Pandas
- NumPy
- SciPy
- Matplotlib
- Seaborn
- Jupyter Notebook
- Streamlit
- GitHub

## 5. Expected Deliverables

- Cleaned dataset
- Statistical analysis notebook
- Data visualizations
- Statistical research report
- Interactive dashboard
- Key findings and recommendations

## 6. Project Status

Work in progress.

## 7. About the Author

Applied Statistics student at International University,
Vietnam National University Ho Chi Minh City.

Research interests:
- Applied Statistics
- Business Analytics
- Marketing Analytics
- Data-driven Decision Making

<div align="center">

# ☾ Y E N O S

### THE RESEARCH COLLECTION · NO. 001

# Student Performance Analytics

Statistical Inference & Predictive Modeling

*Small beginnings. Lasting value.*

![Python](https://img.shields.io/badge/Python-3.13-8CAAC4)
![Statistics](https://img.shields.io/badge/Applied-Statistics-A8BBA3)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-C5B5D5)
![Version](https://img.shields.io/badge/Version-2.0-7899B7)

[Explore the Interactive Dashboard](https://yenos-student-analytics-v2.streamlit.app)

</div>

---

## 01. Project Overview

YENOS Research Project No. 001 is an independent 
applied statistics and data analytics project 
investigating student academic performance.

The project integrates statistical inference, 
multivariable regression, sensitivity analysis, 
predictive modeling, and interactive data visualization 
within a reproducible analytical workflow.

### Research Objectives

- Investigate factors associated with academic performance.
- Quantify statistical uncertainty and effect sizes.
- Evaluate associations after adjusting for covariates.
- Assess the robustness of statistical findings.
- Compare early-stage and later-stage prediction models.
- Communicate research findings through an interactive dashboard.

---

## 02. Dataset

The project uses the Student Performance dataset 
from the UCI Machine Learning Repository.

| Dataset | Observations | Role |
|---|---:|---|
| Mathematics | 395 | Primary analysis |
| Portuguese | 649 | Cross-subject comparison |

The datasets contain academic, demographic, 
behavioral, family, and socioeconomic variables.

Target variable: final academic grade (G3), 
measured on a scale from 0 to 20.

Source:
[UCI Student Performance Dataset](https://archive.ics.uci.edu/dataset/320/student+performance)

---

## 03. Research Questions

| ID | Research Question |
|---|---|
| RQ1 | Are absences associated with final grades? |
| RQ2 | Do academic grades differ between sex groups? |
| RQ3 | Does academic performance differ across study-time groups? |
| RQ4 | Is study time associated with passing outcomes? |
| RQ5 | Which associations remain after covariate adjustment? |
| RQ6 | How accurately can grades be predicted using survey-only information? |
| RQ7 | How much does predictive performance improve when prior grades are included? |

---

## 04. Statistical Methodology

### Descriptive and Exploratory Analysis

- Data validation and preprocessing
- Measures of central tendency and dispersion
- Distribution analysis
- Correlation analysis
- Group-level comparisons
- Exploratory data visualization

### Statistical Inference

- Pearson and Spearman correlation
- Welch's independent samples t-test
- One-way ANOVA
- Kruskal-Wallis test
- Chi-square test of independence
- Effect size estimation
- Bootstrap confidence intervals
- Holm multiple-testing correction

### Multivariable Regression

- Ordinary Least Squares regression
- HC3 heteroskedasticity-robust standard errors
- Nested model comparison
- Variance Inflation Factor
- Residual and influence diagnostics

### Robustness and Sensitivity

- Zero-grade sensitivity analysis
- Outlier sensitivity analysis
- Cook's distance
- Huber robust regression
- Quantile regression
- Cross-subject comparison

---

## 05. Predictive Analytics

The predictive framework compares two information scenarios.

**Early Prediction**

Uses survey-based characteristics without prior 
academic grades or cumulative absences.

**Late Prediction**

Includes prior academic grades to evaluate the 
additional predictive value of academic history.

### Candidate Models

- Dummy Regressor
- Linear Regression
- Ridge Regression
- Lasso Regression
- Elastic Net
- Random Forest
- Gradient Boosting

Model selection is based on cross-validation RMSE, 
with final performance evaluated on held-out data.

---

## 06. Key Findings

### Statistical Inference

None of the four primary hypothesis tests remained 
statistically significant after Holm correction.

This does not establish the absence of associations. 
Effect sizes, confidence intervals, statistical power, 
and model assumptions remain important for interpretation.

### Predictive Performance

| Metric | Early Prediction | Late Prediction |
|---|---:|---:|
| Selected Model | Ridge | Lasso |
| RMSE | 4.1491 | 2.0920 |
| MAE | 3.3387 | 1.2368 |
| R² | 0.1604 | 0.7866 |

The inclusion of prior academic grades reduced 
held-out RMSE by approximately 49.58%.

Predictive associations should not be interpreted 
as causal effects.

---

## 07. Interactive Dashboard

The YENOS V2 dashboard provides seven analytical modules:

1. Overview
2. Exploratory Analysis
3. Statistical Analysis
4. Regression Analysis
5. Robustness Analysis
6. Predictive Analytics
7. Research Findings

The application includes interactive prediction tools 
and two visual themes:

- Daylight Mode
- Moonlight Mode

**Live application:**

https://yenos-student-analytics-v2.streamlit.app

---

## 08. Technology Stack

| Category | Tools |
|---|---|
| Programming | Python |
| Data Processing | Pandas, NumPy |
| Statistical Analysis | SciPy, Statsmodels |
| Machine Learning | Scikit-learn |
| Visualization | Altair, Matplotlib |
| Deployment | Streamlit |
| Version Control | Git, GitHub |
| Research Environment | Google Colab |
| Academic Documentation | LaTeX, Overleaf |
| Presentation | LaTeX Beamer |

---

## 09. Repository Structure

```text
student-performance-analysis/
├── app.py
├── data/
│   ├── student_math.csv
│   └── student_portuguese.csv
├── models/
│   ├── early_prediction.joblib
│   └── later_prediction.joblib
├── results/
├── model_metadata.json
├── research_metadata.json
├── research_export_manifest.csv
├── python_version.txt
├── requirements.txt
└── README.md
```

---

## 10. Local Installation

Clone the V2 branch:

```bash
git clone --branch yenos-v2 https://github.com/yennhi282/student-performance-analysis.git
cd student-performance-analysis
```

Create a Python 3.13 virtual environment and install 
the project dependencies:

```bash
python3.13 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Launch the dashboard:

```bash
streamlit run app.py
```

---

## 11. Research Deliverables

| Deliverable | Status |
|---|---|
| Statistical Research | Completed |
| Predictive Modeling | Completed |
| Interactive Dashboard V2 | Completed |
| Academic Research Paper | Completed |
| Executive Summary | Completed |
| Research Presentation | Completed |
| Portfolio Case Study | In Progress |

Academic documentation is prepared using LaTeX 
and LaTeX Beamer.

---

## 12. Limitations and Responsible Use

- The dataset is observational.
- Statistical associations do not establish causality.
- Findings may not generalize to other educational settings.
- Predictive performance depends on available information.
- Independent external validation is required.
- The models are intended for research and demonstration,
  not automated high-stakes educational decisions.

---

## 13. About the Researcher

**Yenii Tran**

Applied Statistics Student

International University — Vietnam National University,
Ho Chi Minh City

Research interests:

- Applied Statistics
- Business Analytics
- Data Analytics
- Statistical Modeling
- Predictive Analytics
- Data-Driven Decision Making

---

## 14. References

Cortez, P., & Silva, A. M. G. (2008).
Using data mining to predict secondary school 
student performance.

UCI Machine Learning Repository.
Student Performance Dataset.

---

<div align="center">

### ☾ Y E N O S

**Research · Analytics · Intelligence**

THE RESEARCH COLLECTION · NO. 001

*Small beginnings. Lasting value.*

© 2026 YENOS

</div>
