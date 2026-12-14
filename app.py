import streamlit as st
import pandas as pd

st.set_page_config(page_title="GuardianAI - Women Safety", page_icon="🛡️")

st.title("🛡️ GuardianAI")
st.write("Women Safety App - Made By Taniya")
st.write("Batala, Punjab")

st.header("Apni Location Chuno")

area = st.selectbox("Area Chuno", ["Batala - Bus Stand", "Batala - Station Road", "Batala - Model Town", "Batala - Civil Lines", "Batala - Kahnuwan Road"])

time = st.selectbox("Time Chuno", ["Morning (6-12)", "Afternoon (12-5)", "Evening (5-9)", "Night (9-12)"])

if st.button("Safety Check Karo"):
    if "Bus Stand" in area and "Night" in time:
        score = 45
        msg = "⚠️ Risky Hai - Akele Mat Jao"
    elif "Night" in time:
        score = 60
        msg = "⚠️ Thoda Dhyaan Rakho"
    elif "Model Town" in area or "Civil Lines" in area:
        score = 90
        msg = "✅ Bilkul Safe Hai"
    else:
        score = 78
        msg = "✅ Safe Hai"

    st.metric("Safety Score", f"{score}%")
    st.write(msg)
    st.progress(score/100)

    st.subheader("Safety Tips")
    st.write("1. Location Apne Ghar Walo Ko Bhejo")
    st.write("2. Well-Lit Raste Se Jao")
    st.write("3. Emergency Me 112 Dial Karo")

st.write("---")
st.write("College Project - GuardianAI - Taniya Heer")
