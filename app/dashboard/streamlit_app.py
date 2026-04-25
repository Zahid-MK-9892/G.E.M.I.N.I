import streamlit as st, requests, time, pandas as pd
st.set_page_config(page_title="G.E.M.I.N.I Dashboard", layout="wide")
st.title("📊 G.E.M.I.N.I Live Control")
if st.button("🔍 Fetch Health"):
    res = requests.get("http://localhost:8000/health")
    st.json(res.json())
