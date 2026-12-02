import base64
import json
import html
from pathlib import Path
import streamlit as st
import pandas as pd
import numpy as np
import joblib
import altair as alt

st.set_page_config(page_title='YENOS | Student Performance Analytics', page_icon='☾', layout='wide')
BASE = Path(__file__).resolve().parent
if 'yenos_theme' not in st.session_state:
    st.session_state.yenos_theme = 'day'
DARK = st.session_state.yenos_theme == 'night'
P = dict(bg='#111C2C', side='#17263D', surface='#20344D', text='#E3EDFF', muted='#B5C6DB', border='#394D65', blue='#9DBBE4', sage='#91B7AB', active='#D5E7FF', hover='#293E56', hero='linear-gradient(120deg,#15243C,#101A2C 60%,#203C40)', cards=['#20344D','#233B38','#393044','#293448']) if DARK else dict(bg='#FCFAF6', side='#EAF1F7', surface='#EAF1F7', text='#344D66', muted='#526D85', border='#D6DCE5', blue='#91B5D2', sage='#A8BFA2', active='#FFFFFF', hover='#DCE8F2', hero='linear-gradient(120deg,#E3EDF7,#FCFAF6 60%,#E9EFE5)', cards=['#E7EFF7','#E9EFE5','#F5E9EF','#EEEFF5'])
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
st.html('<style>'+css+'</style>')
svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 220 100"><path d="M116 6 A25 25 0 1 0 135 44 A23 23 0 0 1 116 6Z" fill="#91B5D2"/><g fill="#91B5D2"><path d="M65 12 Q65 23 76 23 Q65 23 65 34 Q65 23 54 23 Q65 23 65 12Z"/><path d="M157 5 Q157 13 165 13 Q157 13 157 21 Q157 13 149 13 Q157 13 157 5Z"/><path d="M174 34 Q174 42 182 42 Q174 42 174 50 Q174 42 166 42 Q174 42 174 34Z"/><circle cx="48" cy="43" r="2"/><circle cx="150" cy="45" r="2"/></g><g fill="#C6DCEC" stroke="#7899B7" stroke-width="1.2"><path d="M110 65 C73 39 70 79 110 65 C147 39 150 79 110 65Z"/><path d="M106 66 Q89 78 90 90 L98 85 L102 90 Q100 77 114 66Z"/><path d="M114 66 Q131 78 130 90 L122 85 L118 90 Q120 77 106 66Z"/><ellipse cx="110" cy="65" rx="5" ry="6"/></g></svg>'''
ornament = '<img alt="Moon, ribbon and stars" src="data:image/svg+xml;base64,'+base64.b64encode(svg.encode()).decode()+'">'
def brand(kind, subtitle=''):
    return f'<div class="yenos-{kind}">{ornament}<div class="yenos-logo">YENOS</div><div class="yenos-kicker">{subtitle}</div><div class="yenos-tag">Small beginnings. Lasting value.</div></div>'
with st.sidebar:
    st.html(brand('brand'))
    st.radio('Appearance', ['day', 'night'],
             format_func=lambda value: '☀ Daylight' if value == 'day' else '☾ Moonlight',
             horizontal=True, key='yenos_theme', label_visibility='visible')
    st.html('<div class="yenos-mood">'+('Luminous by night.' if DARK else 'Elegant by day.')+'</div>')
    st.caption('Applied Statistics & Data Analytics')
    st.divider()
    page=st.radio('THE RESEARCH COLLECTION',['Overview','Exploratory Analysis','Statistical Analysis','Regression Analysis','Robustness Analysis','Predictive Analytics','Research Findings'])
    st.divider()
    st.markdown('**✧ Project 001**')
    st.caption('Student Performance Analytics')
    st.caption('Developed by Yenii Tran · 2026')
st.html(brand('hero','THE RESEARCH COLLECTION · NO. 001'))
