import streamlit as st
import pandas as pd
import numpy as np
import joblib
import altair as alt
from pathlib import Path

st.set_page_config(page_title='YENOS | Student Performance Analytics', page_icon='☾', layout='wide', initial_sidebar_state='expanded')
BASE = Path(__file__).resolve().parent
BLUE, SAGE, INK = '#91B5D2', '#A8BFA2', '#344D66'

st.markdown('''<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600&family=DM+Sans:wght@400;500;600&display=swap');
.stApp {background:#FCFAF6; color:#344D66;}
[data-testid="stSidebar"] {background:#EAF1F7; border-right:1px solid #D6DCE5;}
[data-testid="stHeader"] {background:rgba(252,250,246,.94);}
h1,h2,h3 {font-family:'Cormorant Garamond',Georgia,serif !important; color:#344D66 !important; font-weight:600 !important;}
.stMarkdown p, .stCaption {color:#344D66;}
[data-testid="stMetric"] {background:#E7EFF7; border:1px solid #D6DCE5; border-radius:16px; padding:18px;}
[data-testid="stMetricValue"] {color:#344D66;}
[data-testid="stHorizontalBlock"] > div:nth-child(2) [data-testid="stMetric"] {background:#E9EFE5;}
[data-testid="stHorizontalBlock"] > div:nth-child(3) [data-testid="stMetric"] {background:#F5E9EF;}
[data-testid="stHorizontalBlock"] > div:nth-child(4) [data-testid="stMetric"] {background:#EEEFF5;}
.yenos-brand {text-align:center; padding:22px 12px;}
.yenos-logo {font-family:'Cormorant Garamond',Georgia,serif; font-size:40px; letter-spacing:9px; color:#344D66;}
.yenos-tag {font-family:'Cormorant Garamond',Georgia,serif; font-size:17px; font-style:italic; color:#526D85;}
.yenos-hero {text-align:center; background:linear-gradient(120deg,#E3EDF7,#FCFAF6 65%,#E9EFE5); border:1px solid #D6DCE5; border-radius:20px; padding:24px 12px; margin-bottom:22px;}
.yenos-kicker {font-size:11px; letter-spacing:3px; color:#526D85;}
.yenos-footer {text-align:center; color:#526D85; padding:20px; font-size:13px; line-height:1.9;}
.stButton button, .stDownloadButton button {border-radius:12px;}
.stButton button[kind="primary"] {background:#344D66;color:white;border:0;}
</style>''', unsafe_allow_html=True)

# Original vector ornament: crescent, stars and silk bow.
ORNAMENT = '''<svg viewBox="0 0 220 92" width="160" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
<path d="M116 6 A25 25 0 1 0 135 44 A23 23 0 0 1 116 6Z" fill="#91B5D2"/>
<g fill="#7899B7"><path d="M65 12 Q65 23 76 23 Q65 23 65 34 Q65 23 54 23 Q65 23 65 12Z"/><path d="M157 5 Q157 13 165 13 Q157 13 157 21 Q157 13 149 13 Q157 13 157 5Z"/><path d="M174 34 Q174 42 182 42 Q174 42 174 50 Q174 42 166 42 Q174 42 174 34Z"/></g>
<g fill="#C6DCEC" stroke="#7899B7" stroke-width="1.2"><path d="M110 65 C73 39 70 79 110 65 C147 39 150 79 110 65Z"/><path d="M106 66 Q89 78 90 90 L98 85 L102 90 Q100 77 114 66Z"/><path d="M114 66 Q131 78 130 90 L122 85 L118 90 Q120 77 106 66Z"/><ellipse cx="110" cy="65" rx="5" ry="6"/></g></svg>'''

@st.cache_data
def load_data():
    return pd.read_csv(BASE/'data/student_math.csv'), pd.read_csv(BASE/'data/student_portuguese.csv')

@st.cache_data
def load_results(filename):
    return pd.read_csv(BASE/'results'/filename)

@st.cache_resource
def load_model(scenario):
    filename = 'early_prediction.joblib' if scenario == 'Early Prediction' else 'later_prediction.joblib'
    return joblib.load(BASE/'models'/filename)

df_math, df_por = load_data()

st.sidebar.markdown(f'''<div class="yenos-brand">{ORNAMENT}<div class="yenos-logo">YENOS</div><div class="yenos-tag">Small beginnings. Lasting value.</div></div>''', unsafe_allow_html=True)
st.sidebar.caption('Applied Statistics & Data Analytics')
st.sidebar.divider()
page = st.sidebar.radio('THE RESEARCH COLLECTION', ['Overview','Exploratory Analysis','Statistical Analysis','Predictive Analytics','Research Findings'])
st.sidebar.divider()
st.sidebar.markdown('**✧ Project 001**')
st.sidebar.caption('Student Performance Analytics')
st.sidebar.caption('Developed by Yenii Tran · 2026')

st.markdown(f'''<div class="yenos-hero">{ORNAMENT}<div class="yenos-logo">YENOS</div><div class="yenos-kicker">THE RESEARCH COLLECTION · NO. 001</div><div class="yenos-tag">Small beginnings. Lasting value.</div></div>''', unsafe_allow_html=True)

def show_chart(chart):
    chart = chart.configure_view(stroke=None).configure_axis(labelColor=INK,titleColor=INK,gridColor='#E3E9EF',domainColor='#D6DCE5').configure_legend(labelColor=INK,titleColor=INK).configure(background='#FCFAF6')
    st.altair_chart(chart, use_container_width=True, theme=None)

def select_subject():
    subject = st.selectbox('Select Subject',['Mathematics','Portuguese'])
    return subject, df_math if subject == 'Mathematics' else df_por

if page == 'Overview':
    st.title('Student Performance Analytics')
    st.markdown('An interactive dashboard exploring academic performance through applied statistics and machine learning.')
    subject, df = select_subject()
    c1,c2,c3,c4 = st.columns(4)
    c1.metric('Student Records',len(df))
    c2.metric('Average Grade',f"{df['G3'].mean():.2f}")
    c3.metric('Pass Rate',f"{(df['G3']>=10).mean()*100:.1f}%")
    c4.metric('Average Absences',f"{df['absences'].mean():.2f}")
    st.divider()
    left,right = st.columns(2)
    with left:
        st.subheader('✧ Final Grade Distribution')
        dist = df.G3.value_counts().reindex(range(21),fill_value=0).rename_axis('Grade').reset_index(name='Students')
        show_chart(alt.Chart(dist).mark_bar(cornerRadiusTopLeft=4,cornerRadiusTopRight=4).encode(x=alt.X('Grade:O',sort='ascending'),y='Students:Q',color=alt.condition(alt.datum.Grade>=10,alt.value(SAGE),alt.value(BLUE)),tooltip=['Grade','Students']).properties(height=310))
    with right:
        st.subheader('✧ Pass Rate by Study Time')
        rates = df.assign(Pass=df.G3>=10).groupby('studytime')['Pass'].mean().mul(100).reset_index(name='Rate')
        labels={1:'<2 hours',2:'2–5 hours',3:'5–10 hours',4:'>10 hours'}
        rates['Study Time']=rates.studytime.map(labels)
        show_chart(alt.Chart(rates).mark_bar(color=BLUE,cornerRadiusTopLeft=4,cornerRadiusTopRight=4).encode(x=alt.X('Study Time:N',sort=list(labels.values()),axis=alt.Axis(labelAngle=0)),y=alt.Y('Rate:Q',title='Pass Rate (%)',scale=alt.Scale(domain=[0,100])),tooltip=['Study Time',alt.Tooltip('Rate:Q',format='.2f')]).properties(height=310))
    st.subheader('Dataset Preview')
    st.dataframe(df.head(20),use_container_width=True)
