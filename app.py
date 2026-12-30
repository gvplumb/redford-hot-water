from pathlib import Path
from html import escape
import json
import math
import streamlit as st

root=Path(__file__).resolve().parent
g=json.loads((root/'guide.json').read_text(encoding='utf-8'))
st.set_page_config(page_title=g['title'],layout='wide')
st.title(g['title'])
st.caption(g['desc'])
def show_photo(n):
    file, alt=g['photos_info'][n]
    st.image(str(root/file),caption=alt+' — AI-generated illustration; not a company project photograph.',use_container_width=True)
show_photo(0)
st.subheader('Mixed-water activity worksheet')
st.info('Example inputs are illustrative only. This estimates mixed-water quantities, not hot water drawn from a heater or equipment sizing. Use existing documented values or explicitly labeled assumptions.')
rows=[]
for i, (name,rate,duration) in enumerate([('Shower',1.5,8.0),('Bathroom faucet',1.0,3.0),('Other fixture',0.0,0.0)]):
    st.markdown(f'**{name}**')
    c1,c2,c3=st.columns(3)
    f=c1.number_input('Flow (US gallons/min)',min_value=0.0,max_value=100.0,value=rate,step=0.1,key=f'flow{i}')
    d=c2.number_input('Duration (minutes)',min_value=0.0,max_value=1440.0,value=duration,step=1.0,key=f'dur{i}')
    overlap=c3.checkbox('Include in concurrent example',value=False,key=f'overlap{i}')
    rows.append((name,f,d,overlap))
total=sum(f*d for _,f,d,_ in rows)
simultaneous=sum(f for _,f,_,overlap in rows if overlap)
a,b=st.columns(2)
a.metric('Total mixed water for listed activities',f'{total:,.2f} US gal')
b.metric('Selected simultaneous flow',f'{simultaneous:,.2f} US gal/min')
st.table([{'Activity':n,'Mixed water (US gal)':round(f*d,2)} for n,f,d,_ in rows])
st.caption('The overlap figure assumes selected activities occur together, independent of their durations. Neither result predicts water heater output.')
for j,(h,p) in enumerate(g['sections']):
    st.header(h)
    st.markdown(p)
    if j==3:show_photo(1)
    if j==7:show_photo(2)
st.subheader('Local plumbing resource')
st.markdown(f'For local service information, visit <a rel="nofollow" href="https://gvplumb.com/">{escape(g["anchor"])}</a>. Confirm service scope and availability directly. This is educational information, not a plumbing inspection.',unsafe_allow_html=True)
st.subheader('Sources and further reading')
for t,u in g['sources']:st.markdown(f'- [{t}]({u})')
st.subheader('Social profiles')
st.markdown(' · '.join(f'<a rel="nofollow" href="{escape(u)}">{escape(icon)} {escape(t)}</a>' for t,icon,u in g['profiles']),unsafe_allow_html=True)
st.subheader('Business directories')
st.markdown(' · '.join(f'<a rel="nofollow" href="{escape(u)}">{escape(t)}</a>' for t,u in g['directories']),unsafe_allow_html=True)
