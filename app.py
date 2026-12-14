import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="Guardian AI", page_icon="🛡️")

routes_data = {
    "Route Name": ["Main Market Road", "School Road", "Station Road", "Park Side Road", "Empty Colony Road"],
    "Lighting": [9, 8, 7, 5, 2],
    "Crowd Level": [9, 8, 7, 4, 1],
    "Police Nearby": [1, 1, 1, 0, 0],
    "Past Incidents": [0, 1, 1, 3, 5]
}

df_routes = pd.DataFrame(routes_data)
df_routes["Safety Score"] = df_routes["Lighting"] * 2 + df_routes["Crowd Level"] * 2 + df_routes["Police Nearby"] * 10 - df_routes["Past Incidents"] * 5
df_routes = df_routes.sort_values("Safety Score", ascending=False)
safest = df_routes.iloc[0]["Route Name"]
unsafe_route = df_routes.iloc[-1]["Route Name"]

st.markdown("<h1 style='text-align:center;color:#FF2D78;'>Best Safety Guardian</h1>", unsafe_allow_html=True)

name = st.text_input("Enter Your Name")
emergency_no = st.text_input("Parents / Emergency Number", value="8194968248")

if st.button("SAVE Number"):
    st.session_state["saved_no"] = emergency_no
    st.success("Saved!")

saved_no = st.session_state.get("saved_no", "8194968248")
st.write("Saved Number:")
st.write(saved_no)

if st.button("Enter GuardianAI"):
    if name:
        st.success("Hello! Welcome To GuardianAI!")

if name:
    st.markdown("---")
    st.markdown("### I AM SAFE")
    st.write("If You Are Safe, Press This Button.")
    safe_link = "https://wa.me/91" + saved_no + "?text=Hi! I am Safe."
    st.link_button("I AM SAFE - Send Message To Parents", safe_link)

    st.markdown("---")
    st.markdown("### UNSAFE - LOCATION + CALL")
    st.write("If You Are Unsafe, Press This Button.")
    html_code = '<button onclick="getLocation()" style="background:#FF2D78;color:white;border:none;padding:20px;border-radius:30px;width:100%;font-size:20px;font-weight:bold;">I AM UNSAFE - SEND LOCATION + CALL</button><p id="loc"></p><script>function getLocation(){if(navigator.geolocation){navigator.geolocation.getCurrentPosition(function(pos){var lat=pos.coords.latitude;var lon=pos.coords.longitude;var mapLink="https://www.google.com/maps?q="+lat+","+lon;var waLink="https://wa.me/918194968248?text=HELP! I AM UNSAFE! My Location: "+mapLink;document.getElementById("loc").innerHTML="<br><a href="+waLink+" target=_blank>CLICK HERE - Send Location</a><br><br><a href=tel:1091>CLICK HERE - Call Women Safety 1091</a>";window.open(waLink,"_blank");});}}</script>'
    st.components.v1.html(html_code, height=180)

    col1, col2 = st.columns(2)
    with col1:
        st.link_button("Women Safety 1091 - Call", "tel:1091")
        st.link_button("Police 112 - Call", "tel:112")
        if st.button("Fake Call"):
            st.info("Incoming Call... Mummy Calling...")
    with col2:
        st.link_button("Share My Location", "https://www.google.com/maps")
        if st.button("ML Safety Score"):
            hour = datetime.now().hour
            if hour >= 6 and hour <= 18:
                score = 95
            else:
                score = 55
            st.metric("Safety Score", score)
            progress_value = score / 100
            st.progress(progress_value)

    st.markdown("---")
    st.markdown("### Which Route Is Safe? - Prediction")
    st.table(df_routes[["Route Name", "Safety Score"]])
    st.success("You Should Go By This Route:")
    st.success(safest)
    st.warning("Do Not Go By This Route:")
    st.warning(unsafe_route)

    st.markdown("---")
    st.markdown("### SAFETY RULES")
    st.write("1. Always Share Live Location At Night")
    st.write("2. Do Not Take Lift From Strangers")
    st.write("3. Keep Your Phone Charged Always")
    st.write("4. If Someone Follows You, Go To A Crowded Place And Press UNSAFE")
    st.write("5. Use Fake Call To Escape Any Bad Situation")
    st.write("6. Helpline: 112 - Police, 1091 - Women Helpline, 181 - Women Helpline")
    if st.button("I Will Follow Rules"):
        st.success("Rules Saved! Stay Safe!")

    st.markdown("---")
    st.markdown("### AI Chat Box")
    st.write("AI: Hello! I am GuardianAI. How can I help you?")
    msg = st.text_input("Type - I am in danger / I am scared / I am sad / How to go home")
    if st.button("Send"):
        m = msg.lower()
        if "danger" in m or "unsafe" in m:
            st.error("AI: Do Not Panic! Press UNSAFE Button! Go To A Crowded Place!")
        elif "scared" in m:
            st.warning("AI: Go To A Crowded Place, Send Your Location To Family, Use Fake Call.")
        elif "sad" in m:
            st.info("AI: You Are Not Alone. You Are Brave And Strong!")
        elif "home" in m:
            st.success("AI: Go By The Safest Route!")
        else:
            st.write("AI: I Am Here For You.")

    st.markdown("---")
    st.write("GUARDIAN AI - Made with Python by Tanya")
