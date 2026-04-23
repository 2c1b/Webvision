import streamlit as st
import requests
import pandas as pd
import plotly.express as px
st.set_page_config(page_title="Infrascope Pro", layout="wide", page_icon="️")
st.title("️ Infrascope Intelligence")
st.caption("Cloud-Native Infrastructure Mapping Tool")
url = st.text_input("Enter target domain", "https://www.wikipedia.org")
if st.button("Initialize Scan", use_container_width=True):
try:
# Execution
res = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'}, timeout=10)
# Metrics
m1, m2, m3 = st.columns(3)
m1.metric("Status", res.status_code)
m2.metric("Server", res.headers.get("Server", "Hidden"))
m3.metric("Type", res.headers.get("Content-Type", "").split(';')[0])
# Analysis Tabs
t1, t2 = st.tabs(["Technical Headers", "Traffic Map"])
t1.json(dict(res.headers))
# Mapping Logic
map_df = pd.DataFrame({'Country': ['USA', 'Germany', 'Japan'], 'Rank': [1, 2, 3]})
fig = px.choropleth(map_df, locations="Country", locationmode='country names',
color="Rank", template="plotly_dark")
t2.plotly_chart(fig, use_container_width=True)
except Exception as e:
st.error(f"Scan failed: {e}")