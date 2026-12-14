import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="Guardian AI", page_icon="🛡️")

# Dataset For Safe Route Prediction
routes_data = {
    "Route Name": ["Main Market Road", "School Road", "Station Road", "Park Side Road", "Empty Colony Road"],
    "Lighting": [9, 8, 7, 5, 2],
    "Crowd Level": [9, 8, 7, 4, 1],
    "Police Nearby": [1, 1, 1, 0, 0],
    "Past Incidents": [0, 1, 1, 3, 5]
}
df_routes = pd.DataFrame(routes_data)
df_routes["Safety Score"] = (df_routes["Lighting"]*2 + df_routes["Crowd Level"]*2 + df_routes["Police Nearby"]*10 - df_routes["Past Incidents"]*5)
df_routes = df_routes.sort_values("Safety Score", ascending=False)
safest = df_routes.iloc[0]["Route Name"]

st.markdown("<h1 style='text-align:center;color:#FF2D78;'>🛡️ Best Safety Guardian</h1>", unsafe_allow_html=True)

name = st.text_input("Enter Your Name")

# --- SAVE EMERGENCY NUMBER ---
st.markdown("### 👨‍👩‍👧 Save Emergency Number")
emergency_no = st.text_input("Parents / Emergency Number", value="8194968248")

if st.button("💾 SAVE Number"):
    st.session_state["saved_no"] = emergency_no
    st.success(f"Saved! All Locations And Messages Will Go To This Number: {emergency_no}")

saved_no = st.session_state.get("saved_no", "8194968248")
st.write(f"Saved Number: **{saved_no}**")

if st.button("Enter GuardianAI 💖"):
    if name:
        st.success(f"Hello, {name}! Welcome To GuardianAI!")

if name:
    st.markdown("---")
    st.markdown("### 💚 I AM SAFE")
    st.write("If You Are Safe, Press This Button - A Message Will Be Sent To Your Parents!")
    safe_link = f"https://wa.me/91{saved_no}?text=Hi! I am {name}. I AM SAFE. Do Not Worry! I Am Safe."
    st.markdown(f'<a href="{safe_link}" target="_blank"><button style="background:#22C55E;color:white;border:none;padding:18px;border-radius:30px;width:100%;font-size:18px;font-weight:bold;">💚 I AM SAFE - Send Message To Parents</button></a>', unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 🚨 UNSAFE - LOCATION + CALL")
    st.write("If You Are Unsafe, Press This Button - Your Location Will Be Sent To The Saved Number And A Call Will Go To Women Safety!")

    st.components.v1.html(f"""
    <button onclick="getLocation()" style="background:#FF2D78;color:white;border:none;padding:20px;border-radius:30px;width:100%;font-size:20px;font-weight:bold;">🚨 I AM UNSAFE - SEND LOCATION + CALL</button>
    <p id="loc" style="text-align:center;margin-top:10px;"></p>
    <script>
    function getLocation(){{
      if(navigator.geolocation){{
        navigator.geolocation.getCurrentPosition(function(pos){{
          var lat = pos.coords.latitude;
          var lon = pos.coords.longitude;
          var map
