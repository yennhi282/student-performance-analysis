import base64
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
P = dict(
    bg='#292B38',
    side='#343644',
    surface='#3D3E4D',
    text='#F5F1F8',
    muted='#DDD6E5',
    border='#5C586C',
    blue='#B9A8D0',
    sage='#A9C4AF',
    active='#D6C5E4',
    hover='#484456',
    hero='linear-gradient(120deg,#343644,#423A50,#35433E)',
    cards=['#3C3547','#35433E','#453842','#343E4C']
) if DARK else dict(
    bg='#E9E6E3',
    side='#F1EEEB',
    surface='#E3DFE4',
    text='#302A38',
    muted='#49424F',
    border='#BFB6C4',
    blue='#A99ABC',
    sage='#91AA98',
    active='#FFFFFF',
    hover='#DED5E5',
    hero='linear-gradient(120deg,#E1D9E7,#F1EEEB,#DCE3DA)',
    cards=['#E1D9E7','#DCE3DA','#E7DADD','#D8DFE5']
)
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
.yenos-logo {font:38px Georgia,serif;letter-spacing:9px;margin:8px 0;color:var(--yt);}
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
if DARK:
    css += '''.yenos-logo{text-shadow:0 0 9px #c7ddfb99,0 0 25px #9dbbe455;}.yenos-brand img,.yenos-hero img,.yenos-footer img{filter:brightness(1.3) drop-shadow(0 0 9px #d5e7ffbb);animation:lunar 6s ease-in-out infinite;}@keyframes lunar{50%{filter:brightness(1.45) drop-shadow(0 0 14px #d5e7ffdd);}}'''
css += '@media(prefers-reduced-motion:reduce){.stApp *{animation:none!important;transition:none!important;}}'

# CELESTIAL V1

css += """
.stApp {
    isolation: isolate;
}

[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stHeader"] {
    background: transparent !important;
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
    background: white;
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
    background: #F5EAFB;
    box-shadow: 0 0 5px #DECDED;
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
    background: linear-gradient(90deg,transparent,#F5EAFB);
    opacity: 0;
    animation: meteor-flight 16s linear infinite;
}

@keyframes meteor-flight {
    0%,80% {
        opacity: 0;
        transform: translate(0,0) rotate(-35deg);
    }
    82% {opacity: .7;}
    88%,100% {
        opacity: 0;
        transform: translate(220px,-154px) rotate(-35deg);
    }
}

.yenos-hero {
    box-shadow: 0 10px 35px #51415F12;
}

[data-testid="stMetric"] {
    box-shadow: 0 6px 20px #51415F0D;
}

@media(max-width:768px) {
    .yenelune-star:nth-child(n+45) {
        display: none;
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

sky_elements = []

if DARK:
    sky_background = (
        "radial-gradient(ellipse at 25% 35%,"
        "#68547765,transparent 55%),"
        "radial-gradient(ellipse at 85% 75%,"
        "#71688B40,transparent 45%),"
        "linear-gradient(145deg,#252735,#343344,#292B38)"
    )

    for i in range(100):
        x = (i * 73.71 + 13) % 100
        y = (i * 43.29 + 7) % 100
        size = 2.2 if i % 7 == 0 else 1.1

        sky_elements.append(
            f'<span class="yenelune-star" '
            f'style="left:{x}%;top:{y}%;'
            f'width:{size}px;height:{size}px;'
            f'animation-delay:{-(i%12)*.37}s"></span>'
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
        "#D6C8E480,transparent 50%),"
        "linear-gradient(145deg,#E9E6E3,#E4DCE8,#E9E6E3)"
    )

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


st.html('<style>'+css+'</style>')
st.html('<div class="yenelune-sky" aria-hidden="true" style="background:'+sky_background+'">'+''.join(sky_elements)+'</div>')
svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 220 100"><path d="M116 6 A25 25 0 1 0 135 44 A23 23 0 0 1 116 6Z" fill="#A99ABC"/><g fill="#A99ABC"><path d="M65 12 Q65 23 76 23 Q65 23 65 34 Q65 23 54 23 Q65 23 65 12Z"/><path d="M157 5 Q157 13 165 13 Q157 13 157 21 Q157 13 149 13 Q157 13 157 5Z"/><path d="M174 34 Q174 42 182 42 Q174 42 174 50 Q174 42 166 42 Q174 42 174 34Z"/><circle cx="48" cy="43" r="2"/><circle cx="150" cy="45" r="2"/></g><g fill="#DED5E5" stroke="#756383" stroke-width="1.2"><path d="M110 65 C73 39 70 79 110 65 C147 39 150 79 110 65Z"/><path d="M106 66 Q89 78 90 90 L98 85 L102 90 Q100 77 114 66Z"/><path d="M114 66 Q131 78 130 90 L122 85 L118 90 Q120 77 106 66Z"/><ellipse cx="110" cy="65" rx="5" ry="6"/></g></svg>'''
ornament = '<img alt="Moon, ribbon and stars" src="data:image/svg+xml;base64,'+base64.b64encode(svg.encode()).decode()+'">'
def brand(kind, subtitle=''):
    return f'<div class="yenos-{kind}">{ornament}<div class="yenos-logo">YENELUNE</div><div class="yenos-kicker">{subtitle}</div><div class="yenos-tag">Small beginnings. Lasting value.</div></div>'
with st.sidebar:
    st.html(brand('brand'))
    st.radio('Appearance', ['day', 'night'],
             format_func=lambda value: '☀ Daylight' if value == 'day' else '☾ Moonlight',
             horizontal=True, key='yenos_theme', label_visibility='visible')
    st.html('<div class="yenos-mood">'+('Luminous by night.' if DARK else 'Elegant by day.')+'</div>')
    st.toggle("Background effects", value=True, key="yenelune_motion")
    st.caption('Applied Statistics & Data Analytics')
    st.divider()
    page=st.radio('THE RESEARCH COLLECTION',['Overview','Exploratory Analysis','Statistical Analysis','Predictive Analytics','Research Findings'])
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
    st.subheader('Dataset Preview'); show_table(df.head(20))
elif page=='Exploratory Analysis':
    st.title('Exploratory Data Analysis')
    subject=st.selectbox('Select Subject',['Mathematics','Portuguese']); df=df_math if subject=='Mathematics' else df_por
    st.subheader('Descriptive Statistics'); show_table(df.describe().round(3))
    numerical=df.select_dtypes(include=np.number).columns.tolist()
    feature=st.selectbox('Select Explanatory Variable',[c for c in numerical if c!='G3'])
    show_chart(alt.Chart(df).mark_circle(color=P['blue'],opacity=.65).encode(x=alt.X(feature,type='quantitative'),y='G3:Q',tooltip=[feature,'G3']))
    st.metric('Pearson Correlation',f"{df[feature].corr(df.G3):.4f}"); st.caption('Correlation does not imply causation.')
    st.subheader('Correlation Matrix'); show_table(df[numerical].corr().round(3))
elif page=='Statistical Analysis':
    st.title('Statistical Analysis'); st.markdown('Hypothesis testing and statistical inference.')
    show_table(result('statistical_tests.csv'),True)
   
    is_moonlight = (
        DARK
    )

    note_bg = P["surface"]
    note_text = P["text"]
    note_border = P["border"]

    st.html(f"""
    <div style="
        background-color: {note_bg};
        border: 1px solid {note_border};
        border-radius: 12px;
        padding: 16px 20px;
        font-size: 14px;
        line-height: 1.7;
    ">
        <div style="color: {note_text} !important;">
            <strong>✧ Statistical Interpretation</strong>
            <div style="margin-top: 6px;">
                Interpret statistical significance alongside
                effect sizes, assumptions and practical relevance.
            </div>
        </div>
    </div>
    """)

elif page=='Predictive Analytics':
    st.title('Predictive Analytics')
    performance=result('model_performance.csv'); best=result('best_models.csv')
    st.subheader('Selected Models'); show_table(best.round(4),True)
    metric=st.selectbox('Evaluation Metric',['RMSE','MAE','R2'])
    show_chart(alt.Chart(performance).mark_bar().encode(x='Model:N',xOffset='Scenario:N',y=alt.Y(metric,type='quantitative'),color=alt.Color('Scenario:N',scale=alt.Scale(range=[P['blue'],P['sage']])),tooltip=['Model','Scenario',metric]))
    st.divider(); st.subheader('Interactive Grade Prediction')
    scenario=st.selectbox('Prediction Scenario',['Early Prediction','Later Prediction'])
    model=load_model(scenario); features=list(model.feature_names_in_)
    student_id=st.selectbox('Select an Example Student Record',df_math.index.tolist())
    input_data=df_math.loc[[student_id],features].copy()
    st.caption('Modify selected attributes. Other features remain fixed at the example record values.')
    for col,label,lo,hi in [('studytime','Study Time Category',1,4),('failures','Previous Class Failures',0,3),('G1','G1 Grade',0,20),('G2','G2 Grade',0,20)]:
        if col in features:
            input_data[col]=st.slider(label,lo,hi,int(input_data[col].iloc[0]),key=f'{scenario}_{student_id}_{col}')
    with st.expander('View Complete Model Input'): show_table(input_data)
   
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

# ==================================================
# YENELUNE — QUIET LUXURY REFINEMENT
# ==================================================

st.html("""
<style>

/* SIDEBAR LOGO */

[data-testid="stSidebar"] .yenos-brand img {
    width: 100px !important;
    max-width: 100px !important;
}

[data-testid="stSidebar"] .yenos-logo {
    font-size: 30px !important;
    font-weight: 400 !important;
    letter-spacing: 3px !important;
    line-height: 1.3 !important;
}

[data-testid="stSidebar"] .yenos-tag {
    font-size: 14px !important;
    font-weight: 400 !important;
    line-height: 1.5 !important;
}

.yenos-brand {
    padding: 4px 0 8px !important;
    margin-bottom: 0 !important;
}


/* SIDEBAR SPACING */

[data-testid="stSidebarUserContent"] {
    padding-top: 0.5rem !important;
}

[data-testid="stSidebar"]
[data-testid="stVerticalBlock"] {
    gap: 0.5rem !important;
}

[data-testid="stSidebar"] hr {
    margin: 12px 0 !important;
}


/* COMPACT THEME SWITCH */

[data-testid="stSidebar"]
.st-key-yenos_theme
[data-testid="stWidgetLabel"] {
    display: none !important;
}

[data-testid="stSidebar"]
.st-key-yenos_theme label {
    padding: 4px 8px !important;
    min-height: 30px !important;
    border-radius: 999px !important;
}

[data-testid="stSidebar"]
.st-key-yenos_theme label p {
    font-size: 12px !important;
    font-weight: 400 !important;
}

.yenos-mood {
    font-size: 12px !important;
    font-weight: 400 !important;
    padding: 0 0 5px !important;
    margin: 0 !important;
}


/* MAIN BANNER */

.yenos-hero {
    padding: 18px 14px !important;
    margin-bottom: 4px !important;
    border-radius: 16px !important;
}

.yenos-hero img {
    width: 115px !important;
    max-width: 115px !important;
}

.yenos-hero .yenos-logo {
    font-size: 34px !important;
    font-weight: 400 !important;
    letter-spacing: 5px !important;
    line-height: 1.3 !important;
}

.yenos-hero .yenos-tag {
    font-size: 14px !important;
    font-weight: 400 !important;
}

.yenos-kicker {
    font-size: 10px !important;
    letter-spacing: 2px !important;
}


/* ACADEMIC TYPOGRAPHY */

h1 {
    font-size: 36px !important;
    font-weight: 500 !important;
    line-height: 1.25 !important;
}

h2 {
    font-size: 27px !important;
    font-weight: 500 !important;
}

h3 {
    font-size: 24px !important;
    font-weight: 500 !important;
}


/* METRIC CARDS */

[data-testid="stMetric"] {
    padding: 14px 16px !important;
    border-radius: 12px !important;
}

[data-testid="stMetricValue"] {
    font-size: 28px !important;
    font-weight: 500 !important;
}

[data-testid="stMetricLabel"] p {
    font-size: 12px !important;
}


/* MOBILE RESPONSIVENESS */

@media (max-width: 768px) {

    h1 {
        font-size: 28px !important;
    }

    .yenos-hero .yenos-logo {
        font-size: 28px !important;
    }

    [data-testid="stMetricValue"] {
        font-size: 24px !important;
    }

}

</style>
""")

# Softer moonlight glow

if DARK:
    st.html("""
    <style>

    .yenos-logo {
        animation: none !important;
        text-shadow:
            0 0 6px rgba(199,221,251,.4),
            0 0 16px rgba(157,187,228,.18)
            !important;
    }

    .yenos-brand img,
    .yenos-hero img,
    .yenos-footer img {
        animation: none !important;
        filter:
            brightness(1.15)
            drop-shadow(
                0 0 6px rgba(213,231,255,.5)
            ) !important;
    }

    </style>
    """)

# ==================================================
# YENELUNE — COMPACT SIDEBAR ONLY
# ==================================================

st.html("""
<style>

/* Move sidebar content upward */

[data-testid="stSidebarUserContent"] {
    padding-top: 0 !important;
    margin-top: -12px !important;
}

[data-testid="stSidebar"]
[data-testid="stVerticalBlock"] {
    gap: 0.5rem !important;
}


/* Smaller sidebar brand */

[data-testid="stSidebar"] .yenos-brand {
    padding: 0 4px 6px !important;
    margin: 0 !important;
}


/* Smaller moon, stars and ribbon */

[data-testid="stSidebar"] .yenos-brand img,
[data-testid="stSidebar"] .yenos-brand svg {
    width: 85px !important;
    max-width: 85px !important;
    height: auto !important;
}


/* Smaller YENELUNE wordmark */

[data-testid="stSidebar"] .yenos-logo {
    font-size: 30px !important;
    letter-spacing: 3px !important;
    font-weight: 400 !important;
    line-height: 1.2 !important;
    margin: 4px 0 !important;
}


/* Smaller slogan */

[data-testid="stSidebar"] .yenos-tag {
    font-size: 13px !important;
    font-weight: 400 !important;
    line-height: 1.5 !important;
    margin: 4px 0 !important;
}


/* Compact appearance switch */

[data-testid="stSidebar"]
.st-key-yenos_theme label {
    padding: 4px 7px !important;
    min-height: 28px !important;
}

[data-testid="stSidebar"]
.st-key-yenos_theme label p {
    font-size: 12px !important;
}


/* Daylight and Moonlight caption */

[data-testid="stSidebar"] .yenos-mood {
    font-size: 12px !important;
    padding: 2px 0 !important;
    margin: 0 !important;
}


/* Reduce divider spacing */

[data-testid="stSidebar"] hr {
    margin: 10px 0 !important;
}


/* Compact navigation */

[data-testid="stSidebar"]
[data-testid="stRadio"] label p {
    font-size: 13px !important;
}

[data-testid="stSidebar"]
[data-testid="stRadio"] label {
    margin-top: 1px !important;
    margin-bottom: 1px !important;
}


/* Sidebar captions */

[data-testid="stSidebar"]
[data-testid="stCaptionContainer"] p {
    font-size: 12px !important;
    line-height: 1.5 !important;
}

</style>
""")

# ==================================================
# YENELUNE — ALERT COLOR FIX
# ==================================================

if DARK:
    st.html("""
    <style>

    [data-testid="stAlert"],
    [data-testid="stAlert"] [data-baseweb="notification"] {
        background: #3D3E4D !important;
        border: 1px solid #5C586C !important;
        border-radius: 12px !important;
        color: #DECDED !important;
    }

    [data-testid="stAlert"] p,
    [data-testid="stAlert"] span,
    [data-testid="stAlert"] div {
        color: #DECDED !important;
    }

    </style>
    """)
