import base64
import json
import html
from pathlib import Path
import streamlit as st
import pandas as pd
import numpy as np
import joblib
import altair as alt

st.set_page_config(page_title='YENELUNE | Student Performance Analytics', page_icon='☾', layout='wide')
BASE = Path(__file__).resolve().parent
if 'yenos_theme' not in st.session_state:
    st.session_state.yenos_theme = 'day'
DARK = st.session_state.yenos_theme == 'night'
P = dict(bg='#152840', side='#192E46', surface='#233B53', text='#F8F5EF', muted='#D8CBB9', border='#526579', blue='#F0D5AF', sage='#A5C5C1', active='#F0D5AF', hover='#304B63', hero='linear-gradient(120deg,#192E46,#28445D,#152840)', cards=['#233B53','#25444D','#344153','#20354B']) if DARK else dict(bg='#F8F5EF', side='#F4EFE5', surface='#FFFDF5', text='#152840', muted='#705638', border='#CDBDA5', blue='#344D66', sage='#967447', active='#E8D9C3', hover='#EEE5D8', hero='linear-gradient(120deg,#E8D9C3,#FFFDF5,#EEE5D8)', cards=['#EEE5D8','#F8F5EF','#E8D9C3','#F1E8D9'])
css = '''
:root { --yb: BG; --ys: SURFACE; --yt: TEXT; --ym: MUTED; --yl: BORDER; --ya: BLUE; --yh: HOVER; }
.stApp,[data-testid="stAppViewContainer"],[data-testid="stMain"],[data-testid="stHeader"] {background:var(--yb)!important;color:var(--yt)!important;}
[data-testid="stSidebar"] {background:SIDE!important;border-right:1px solid var(--yl);}
[data-testid="stMainBlockContainer"],.block-container {padding-top:3rem!important;max-width:1450px;}
[data-testid="stSidebarUserContent"] {padding-top:1rem!important;}
[data-testid="stSidebar"] [data-testid="stVerticalBlock"] {gap:.65rem;}
h1,h2,h3 {font-family:Georgia,serif!important;color:var(--yt)!important;}
.stMarkdown p,[data-testid="stWidgetLabel"] p,[data-testid="stRadio"] label p {color:var(--yt)!important;}
[data-testid="stCaptionContainer"] p {color:var(--ym)!important;}
.yenos-brand,.yenos-hero,.yenos-footer {text-align:center;color:var(--yt);padding:16px 8px;}
.yenos-hero {background:HERO;border:1px solid var(--yl);border-radius:20px;padding:22px 12px;margin-bottom:12px;}
.yenos-logo {font:28px Georgia,serif;letter-spacing:4px;margin:8px 0;color:var(--yt);}
.yenos-tag {font:italic 17px Georgia,serif;color:var(--ym);line-height:1.6;}
.yenos-kicker {font-size:10px;letter-spacing:3px;margin:8px 0;color:var(--ym);}
.yenos-mood {text-align:center;font:italic 13px Georgia,serif;color:var(--ym);}
.yenos-brand img,.yenos-hero img,.yenos-footer img {width:125px;max-width:100%;}
[data-testid="stSidebar"] .st-key-yenos_theme [role="radiogroup"] {display:flex;gap:4px;padding:4px;border:1px solid var(--yl);border-radius:999px;background:var(--ys);}
[data-testid="stSidebar"] .st-key-yenos_theme [role="radiogroup"] label {flex:1;justify-content:center;border-radius:999px!important;padding:6px!important;margin:0;}
[data-testid="stSidebar"] .st-key-yenos_theme [role="radiogroup"] label:has(input:checked) {background:ACTIVE!important;}
[data-testid="stSidebar"] .st-key-yenos_theme [role="radiogroup"] label:has(input:checked) p {color:#263B52!important;}
[data-testid="stSidebar"] [data-testid="stRadio"] label {padding:6px 9px;border-radius:10px;}
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover,[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {background:var(--yh);}
[data-testid="stMetric"] {background:var(--ys);border:1px solid var(--yl);border-radius:16px;padding:18px;}
[data-testid="stMetric"] * {color:var(--yt)!important;}
[data-testid="stHorizontalBlock"] > div:nth-child(1) [data-testid="stMetric"] {background:CARD1!important;}
[data-testid="stHorizontalBlock"] > div:nth-child(2) [data-testid="stMetric"] {background:CARD2!important;}
[data-testid="stHorizontalBlock"] > div:nth-child(3) [data-testid="stMetric"] {background:CARD3!important;}
[data-testid="stHorizontalBlock"] > div:nth-child(4) [data-testid="stMetric"] {background:CARD4!important;}
[data-testid="stSelectbox"] [data-baseweb="select"], [data-testid="stSelectbox"] [data-baseweb="select"] > div,[data-testid="stSelectbox"] [data-baseweb="select"] > div > div {background:var(--ys)!important;color:var(--yt)!important;border-color:var(--yl)!important;border-radius:10px!important;}
[data-testid="stSelectbox"] [data-baseweb="select"] * {color:var(--yt)!important;}
[data-testid="stSelectbox"] input {background:transparent!important;}
[data-baseweb="popover"] [role="listbox"],[role="option"],[data-baseweb="menu"] {background:var(--ys)!important;color:var(--yt)!important;}
[role="option"] * {color:var(--yt)!important;}
[role="option"]:hover,[role="option"][aria-selected="true"] {background:var(--yh)!important;}
[data-testid="stSlider"] p,[data-testid="stSlider"] span,[data-testid="stTickBarMin"],[data-testid="stTickBarMax"],[data-testid="stThumbValue"] {color:var(--yt)!important;}
[data-baseweb="slider"] [role="slider"] {background:var(--ya)!important;border-color:var(--ya)!important;}
[data-baseweb="slider"] > div > div {background:var(--yl)!important;}
[data-testid="stExpander"] details,[data-testid="stAlert"] {background:var(--ys)!important;border:1px solid var(--yl)!important;border-radius:12px;}
[data-testid="stExpander"] summary,[data-testid="stExpander"] summary p,[data-testid="stAlert"] p {color:var(--yt)!important;}
.stButton button,.stDownloadButton button {background:var(--ys);color:var(--yt);border:1px solid var(--yl);border-radius:12px;}
.stButton button[kind="primary"] {background:ACTIVE;color:#263B52;}
.stButton button[kind="primary"] p {color:#263B52!important;}
.yenos-table-wrapper {max-height:420px;overflow:auto;border:1px solid var(--yl);border-radius:12px;background:var(--yb);}
.yenos-table {border-collapse:separate;border-spacing:0;width:100%;font-size:13px;color:var(--yt);}
.yenos-table th,.yenos-table td {padding:10px 12px;border-bottom:1px solid var(--yl);white-space:nowrap;text-align:left;color:var(--yt);}
.yenos-table thead th {position:sticky;top:0;background:var(--ys);z-index:1;}
.yenos-table tbody tr:hover {background:var(--yh);}
hr {border-color:var(--yl)!important;}
.stApp,[data-testid="stSidebar"],[data-testid="stMetric"],.yenos-hero,button,h1,h2,h3 {transition:background-color .35s ease,color .35s ease,border-color .35s ease,box-shadow .35s ease;}
button:focus-visible,[role="slider"]:focus-visible {outline:2px solid var(--ya);outline-offset:2px;}
@media(max-width:768px){.yenos-logo{font-size:30px;letter-spacing:6px}.yenos-hero{padding:16px 8px}h1{font-size:30px!important}}
'''
import re
values = {k.upper():v for k,v in P.items() if isinstance(v,str)}
values.update({f'CARD{i+1}':v for i,v in enumerate(P['cards'])})
css = re.sub(r'\b(?:'+'|'.join(values)+r')\b',lambda m:values[m.group()],css)
css += '@media(prefers-reduced-motion:reduce){.stApp *{animation:none!important;transition:none!important;}}'

# YENELUNE CELESTIAL DASHBOARD
css += """
.stApp {
    isolation: isolate;
}

[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stHeader"] {
    background: transparent !important;
}

.yenos-hero {
    box-shadow: 0 10px 35px #15284012;
}

.yenos-logo {
    color: var(--yt);
    letter-spacing: 4px;
}

[data-testid="stMetric"] {
    box-shadow: 0 6px 20px #1528400D;
}

.yenos-table-wrapper {
    background: var(--ys);
}

.yenelune-sky {
    position: fixed;
    inset: 0;
    z-index: -1;
    overflow: hidden;
    pointer-events: none;
}

.yenelune-cloud {
    position: absolute;
    width: 55vw;
    height: 18vh;
    border-radius: 50%;
    background: #FFFFFF;
    filter: blur(45px);
    opacity: .3;
    animation: cloud-drift 25s ease-in-out infinite alternate;
}

@keyframes cloud-drift {
    from {transform: translateX(-8vw);}
    to {transform: translateX(14vw);}
}

.yenelune-star {
    position: absolute;
    border-radius: 50%;
    background: #F0D5AF;
    box-shadow: 0 0 5px #F0D5AF;
    animation: star-twinkle 5s ease-in-out infinite alternate;
}

@keyframes star-twinkle {
    from {opacity: .12;}
    to {opacity: .65;}
}

.yenelune-meteor {
    position: absolute;
    width: 90px;
    height: 1px;
    background: linear-gradient(90deg,transparent,#F0D5AF);
    opacity: 0;
    animation: meteor-flight 16s linear infinite;
}

@keyframes meteor-flight {
    0%, 80% {
        opacity: 0;
        transform: translate(0,0) rotate(-35deg);
    }
    82% {opacity: .7;}
    88%, 100% {
        opacity: 0;
        transform: translate(220px,-154px) rotate(-35deg);
    }
}

@media(max-width:768px) {
    .yenelune-star:nth-child(n+45) {
        display: none;
    }
    .yenos-logo {
        font-size: 23px;
        letter-spacing: 3px;
    }
}

@media(prefers-reduced-motion:reduce) {
    .yenelune-sky * {
        animation: none !important;
    }
    .yenelune-star {
        opacity: .4;
    }
}
"""

if DARK:
    sky_background = (
        "radial-gradient(ellipse at 25% 35%,"
        "#35536B85,transparent 55%),"
        "radial-gradient(ellipse at 85% 75%,"
        "#46617B40,transparent 45%),"
        "linear-gradient(145deg,#102237,#28445D,#152840)"
    )

    sky_elements = []

    for i in range(100):
        x = (i * 73.71 + 13) % 100
        y = (i * 43.29 + 7) % 100
        size = 2.2 if i % 7 == 0 else 1.1
        delay = -(i % 12) * .37

        sky_elements.append(
            f'<span class="yenelune-star" '
            f'style="left:{x}%;top:{y}%;'
            f'width:{size}px;height:{size}px;'
            f'animation-delay:{delay}s"></span>'
        )

    for i in range(2):
        sky_elements.append(
            f'<span class="yenelune-meteor" '
            f'style="left:{25+i*35}%;'
            f'top:{40+i*20}%;'
            f'animation-delay:{-i*8}s"></span>'
        )
else:
    sky_background = (
        "radial-gradient(ellipse at 82% 12%,"
        "#FFF5DFB0,transparent 38%),"
        "radial-gradient(ellipse at 15% 60%,"
        "#D6B98C80,transparent 50%),"
        "linear-gradient(145deg,#FFFDF5,#EEE5D8,#E8D9C3)"
    )

    sky_elements = []

    for i in range(4):
        sky_elements.append(
            f'<div class="yenelune-cloud" '
            f'style="left:{i*25-15}%;'
            f'top:{i*23+8}%;'
            f'animation-delay:{-i*6}s"></div>'
        )

if not st.session_state.get("yenelune_motion", True):
    css += """
    .yenelune-sky * {
        animation-play-state: paused !important;
    }
    .yenelune-meteor {
        display: none;
    }
    """


css += '.stApp {background:'+sky_background+' !important;} .yenos-brand img {width:150px;} .yenos-hero img {width:290px;} .yenos-footer img {width:130px;}'
st.html('<style>'+css+'</style>')
st.html('<div class="yenelune-sky" aria-hidden="true" style="background:'+sky_background+'">'+''.join(sky_elements)+'</div>')
logo_path = BASE / 'assets' / ('yenelune-lockup-gold.png' if DARK else 'yenelune-lockup-navy.png')
ornament = '<img alt="YENELUNE" src="data:image/png;base64,'+base64.b64encode(logo_path.read_bytes()).decode()+'">'
def brand(kind, subtitle=''):
    return f'<div class="yenos-{kind}">{ornament}<div class="yenos-kicker">{subtitle}</div><div class="yenos-tag">Small beginnings. Lasting value.</div></div>'
with st.sidebar:
    st.html(brand('brand'))
    st.radio('Appearance', ['day', 'night'],
             format_func=lambda value: '☀ Daylight' if value == 'day' else '☾ Moonlight',
             horizontal=True, key='yenos_theme', label_visibility='visible')
    st.html('<div class="yenos-mood">'+('Luminous by night.' if DARK else 'Elegant by day.')+'</div>')
    st.toggle("Background effects", value=True, key="yenelune_motion")
    st.caption('Applied Statistics & Data Analytics')
    st.divider()
    page=st.radio('THE RESEARCH COLLECTION',['Overview','Exploratory Analysis','Statistical Analysis','Regression Analysis','Robustness Analysis','Predictive Analytics','Research Findings'])
    st.divider()
    st.markdown('**✧ Project 001**')
    st.caption('Student Performance Analytics')
    st.caption('Developed by Yenii Tran · 2026')
st.html(brand('hero','THE RESEARCH COLLECTION · NO. 001'))

@st.cache_data
def load_data():
    return pd.read_csv(BASE/'data/student_math.csv'),pd.read_csv(BASE/'data/student_portuguese.csv')
@st.cache_resource
def load_model(scenario):
    return joblib.load(BASE/'models'/('early_prediction.joblib' if scenario=='Early Prediction' else 'later_prediction.joblib'))
def result(name):
    return pd.read_csv(BASE/'results'/name)
def show_table(data,hide_index=False):
    st.html('<div class="yenos-table-wrapper" tabindex="0" aria-label="Research data table">'+data.to_html(index=not hide_index,classes='yenos-table',border=0,escape=True)+'</div>')
def show_chart(chart):
    chart=chart.configure(background=P['bg']).configure_view(stroke=None).configure_axis(labelColor=P['text'],titleColor=P['text'],gridColor=P['border'],domainColor=P['border'],tickColor=P['border']).configure_legend(labelColor=P['text'],titleColor=P['text']).configure_title(color=P['text'])
    st.altair_chart(chart,use_container_width=True,theme=None)
def bars(data,x,y):
    show_chart(alt.Chart(data).mark_bar(color=P['blue'],cornerRadiusEnd=3).encode(x=x,y=y,tooltip=list(data.columns)))
df_math,df_por=load_data()
if page=='Overview':
    st.title('Student Performance Analytics')
    st.markdown('An interactive dashboard exploring academic performance through applied statistics, data analytics and machine learning.')
    st.caption('An exploration of education through data.')
    subject=st.selectbox('Select Subject',['Mathematics','Portuguese'])
    df=df_math if subject=='Mathematics' else df_por
    a,b,c,d=st.columns(4)
    a.metric('Student Records',len(df)); b.metric('Average Grade',f"{df.G3.mean():.2f}"); c.metric('Pass Rate',f"{(df.G3>=10).mean()*100:.1f}%"); d.metric('Average Absences',f"{df.absences.mean():.2f}")
    st.divider()
    a,b=st.columns(2)
    with a:
        st.subheader('Final Grade Distribution')
        dist=df.G3.value_counts().reindex(range(21),fill_value=0).rename_axis('Grade').reset_index(name='Count')
        bars(dist,'Grade:O','Count:Q')
    with b:
        st.subheader('Pass Rate by Study Time')
        rate=df.assign(Pass=df.G3>=10).groupby('studytime').Pass.mean().mul(100).reset_index(name='Pass rate (%)')
        rate['Study time']=rate.studytime.map({1:'<2 hours',2:'2–5 hours',3:'5–10 hours',4:'>10 hours'})
        show_chart(alt.Chart(rate).mark_bar(color=P['sage'],cornerRadiusEnd=3).encode(x=alt.X('Study time:N',sort=['<2 hours','2–5 hours','5–10 hours','>10 hours']),y=alt.Y('Pass rate (%):Q',scale=alt.Scale(domain=[0,100])),tooltip=['Study time','Pass rate (%)']))
    st.subheader('Dataset Preview'); show_table(df[['G1','G2','G3','studytime','absences']].head(20))
elif page=='Exploratory Analysis':
    st.title('Exploratory Data Analysis')
    subject=st.selectbox('Select Subject',['Mathematics','Portuguese']); df=df_math if subject=='Mathematics' else df_por
    st.subheader('Descriptive Statistics'); show_table(df.describe().round(3))
    st.subheader('Advanced Grade Statistics'); show_table(result('advanced_descriptive_statistics.csv').round(4),True)
    numerical=df.select_dtypes(include=np.number).columns.tolist()
    feature=st.selectbox('Select Explanatory Variable',[c for c in numerical if c!='G3'])
    show_chart(alt.Chart(df).mark_circle(color=P['blue'],opacity=.65).encode(x=alt.X(feature,type='quantitative'),y='G3:Q',tooltip=[feature,'G3']))
    st.metric('Pearson Correlation',f"{df[feature].corr(df.G3):.4f}"); st.caption('Correlation does not imply causation.')
    st.subheader('Correlation Matrix'); show_table(df[numerical].corr().round(3))
elif page=='Statistical Analysis':
    st.title('Statistical Analysis')
    st.caption('Primary analysis: Mathematics. Exploratory observational research.')
    sections={'Hypotheses and tests':['hypotheses','statistical_tests'],'Effect sizes and confidence intervals':['effect_sizes','welch_confidence_interval'],'Multiple testing correction':['multiple_testing','all_tests_correction','correction_summary'],'Assumption checks':['normality_tests','group_normality_tests','variance_tests','correlation_comparison','chi_square_expected_counts']}
    for tab,(label,names) in zip(st.tabs(list(sections)),sections.items()):
        with tab:
            for name in names:
                st.subheader(name.replace('_',' ').title()); show_table(result(name+'.csv').round(5),True)
    st.markdown('None of the four primary tests rejects its null hypothesis after Holm correction at 0.05. This does not establish absence of association.')
elif page=='Regression Analysis':
    st.title('Regression Analysis')
    st.caption('Mathematics · OLS · HC3 robust standard errors. Associations are not causal.')
    show_table(result('regression_comparison.csv').round(4),True)
    coeff=result('regression_coefficients.csv')
    chosen=st.selectbox('Model',coeff.Model.unique())
    subset=coeff[(coeff.Model==chosen)&(coeff.Variable!='Intercept')]
    show_table(subset.round(5),True)
    base=alt.Chart(subset).encode(y=alt.Y('Variable:N',sort='-x'))
    show_chart(base.mark_rule(color=P['blue']).encode(x='CI Lower:Q',x2='CI Upper:Q')+base.mark_point(color=P['sage'],filled=True).encode(x='Coefficient:Q',tooltip=['Variable','Coefficient','CI Lower','CI Upper']))
    for name in ['nested_model_comparison','regression_diagnostics','vif_results','influence_results']:
        with st.expander(name.replace('_',' ').title()): show_table(result(name+'.csv').round(5),True)
elif page=='Robustness Analysis':
    st.title('Robustness & Sensitivity Analysis')
    st.caption('Alternative specifications are exploratory; the full sample remains primary.')
    sections={'Sample sensitivity':['sensitivity_sample_summary','zero_grade_summary','sensitivity_tests','robustness_summary'],'Regression stability':['sensitivity_regression','coefficient_stability','huber_comparison'],'Quantile regression':['quantile_regression'],'Cross-subject comparison':['cross_subject_tests','cross_subject_regression']}
    for tab,(label,names) in zip(st.tabs(list(sections)),sections.items()):
        with tab:
            for name in names:
                st.subheader(name.replace('_',' ').title()); show_table(result(name+'.csv').round(5),True)
    st.caption('The subjects may share students; this is not independent external validation.')
elif page=='Predictive Analytics':
    st.title('Predictive Analytics')
    performance=result('model_performance.csv'); best=result('best_models.csv')
    st.subheader('Selected Models — Training CV'); show_table(best.round(4),True)
    show_table(result('selected_performance.csv').round(4),True)
    metric=st.selectbox('Evaluation Metric',['RMSE','MAE','R2'])
    show_chart(alt.Chart(performance).mark_bar().encode(x='Model:N',xOffset='Scenario:N',y=alt.Y(metric,type='quantitative'),color=alt.Color('Scenario:N',scale=alt.Scale(range=[P['blue'],P['sage']])),tooltip=['Model','Scenario',metric]))
    for name in ['prediction_improvement','prediction_improvement_ci','cv_results','prediction_error_summary','grade_group_performance','subgroup_performance']:
        with st.expander(name.replace('_',' ').title()): show_table(result(name+'.csv').round(4),True)
    st.divider(); st.subheader('Interactive Grade Prediction')
    scenario=st.selectbox('Prediction Scenario',['Early Prediction','Late Prediction'])
    meta=json.loads((BASE/'model_metadata.json').read_text())
    features=meta['early_features' if scenario=='Early Prediction' else 'late_features']
    st.caption('Synthetic demonstration using typical dataset values; no real student is selected. Other attributes remain fixed.')
    input_data=pd.DataFrame([{c:df_math[c].mode().iloc[0] for c in features}])
    for col,label,lo,hi in [('studytime','Study Time Category',1,4),('failures','Previous Class Failures',0,3),('G1','G1 Grade',0,20),('G2','G2 Grade',0,20)]:
        if col in features: input_data[col]=st.slider(label,lo,hi,int(input_data[col].iloc[0]),key=f'{scenario}_{col}')
    with st.expander('View Complete Model Input'): show_table(input_data,True)
    if st.button('Predict Final Grade',type='primary'):
        try:
            model=load_model(scenario)
            prediction=model.predict(input_data)[0]; st.metric('Predicted Final Grade',f'{prediction:.2f} / 20')
        except Exception as exc: st.error(f'Model unavailable: {exc}')
    st.caption('Educational prototype only. Predictions may fall outside the grade scale.')
    importance=result('feature_importance.csv'); importance=importance[importance.Scenario==scenario].nlargest(10,'Importance')
    st.subheader('Permutation Feature Importance')
    show_chart(alt.Chart(importance).mark_bar(color=P['blue']).encode(x='Importance:Q',y=alt.Y('Feature:N',sort='-x'),tooltip=['Feature','Importance','Importance SD']))
    pred=result('prediction_results.csv'); pred=pred[pred.Scenario==scenario]
    st.subheader('Actual vs Predicted')
    show_chart(alt.Chart(pred).mark_circle(color=P['blue'],opacity=.65).encode(x='Actual:Q',y='Predicted:Q'))
else:
    st.title('Research Findings')
    st.markdown('The four primary hypothesis tests did not reach significance after Holm adjustment. Ridge Regression was selected for early prediction and Lasso Regression for late prediction. The holdout RMSE decreased from 4.149 to 2.092 after adding G1 and G2.')
    show_table(result('prediction_improvement_ci.csv').round(4),True)
    st.subheader('Limitations'); st.markdown('Exploratory observational study; no causal inference or external validation. Predictor availability at the early prediction time is not fully verified. The holdout was drawn from previously explored data. Bootstrap intervals condition on fitted models. Not for high-stakes educational decisions.')
    st.subheader('Data Dictionary'); show_table(result('data_dictionary.csv'),True)
st.divider(); st.html(brand('footer','PROJECT 001 · STUDENT PERFORMANCE ANALYTICS'))
st.caption('© 2026 YENELUNE · Developed by Yenii Tran')
