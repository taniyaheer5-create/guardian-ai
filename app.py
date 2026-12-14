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
st.markdown("### 👨‍👩‍👧 Emergency Number Save Karo")
# Tera Number Pehle Se Daal Diya Hai
emergency_no = st.text_input("Parents / Emergency Number", value="8194968248")

if st.button("💾 SAVE Number"):
    st.session_state["saved_no"] = emergency_no
    st.success(f"Saved! Ab Saari Location Aur Msg Is No. Pe Jayega: {emergency_no}")

saved_no = st.session_state.get("saved_no", "8194968248")
st.write(f"Saved Number: **{saved_no}**")

if st.button("Enter GuardianAI 💖"):
    if name:
        st.success(f"Hello, {name}! Welcome To GuardianAI!")

if name:
    st.markdown("---")
    st.markdown("### 💚 I AM SAFE")
    st.write("Safe Ho To Ye Dabao - Parents Ko Msg Chala Jayega!")
    # I AM SAFE - WhatsApp Msg
    safe_link = f"https://wa.me/91{saved_no}?text=Hi! I am {name}. I AM SAFE 💚. Don't Worry! My Location Is Safe."
    st.markdown(f'<a href="{safe_link}" target="_blank"><button style="background:#22C55E;color:white;border:none;padding:18px;border-radius:30px;width:100%;font-size:18px;font-weight:bold;">💚 I AM SAFE - Send Msg To Parents</button></a>', unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 🚨 UNSAFE - LOCATION + CALL")
    st.write("Unsafe Ho To Ye Dabao - Location Usi No. Pe Jayegi + Women Safety Pe Call Jayegi!")

    # UNSAFE - Auto Location + WhatsApp + Call
    st.components.v1.html(f"""
    <button onclick="getLocation()" style="background:#FF2D78;color:white;border:none;padding:20px;border-radius:30px;width:100%;font-size:20px;font-weight:bold;">🚨 I AM UNSAFE - SEND LOCATION + CALL</button>
    <p id="loc" style="text-align:center;margin-top:10px;"></p>
    <script>
    function getLocation(){{
      if(navigator.geolocation){{
        navigator.geolocation.getCurrentPosition(function(pos){{
          var lat = pos.coords.latitude;
          var lon = pos.coords.longitude;
          var mapLink = "https://www.google.com/maps?q=" + lat + "," + lon;
          var waLink = "https://wa.me/91{saved_no}?text=🚨 HELP! I AM UNSAFE! I am " + "{name}" + ". My Current Location: " + mapLink + " Please Help Me!";
          document.getElementById("loc").innerHTML = "📍 Location Found! <br><a href='" + waLink + "' target='_blank' style='font-size:18px;font-weight:bold;color:#FF2D78;'>📲 CLICK HERE - Location Bhejo {saved_no} Pe</a><br><br><a href='tel:1091' style='font-size:18px;font-weight:bold;'>📞 CLICK HERE - Women Safety 1091 Pe Call Karo</a>";
          window.open(waLink, '_blank');
          window.location.href = "tel:1091";
        }});
      }} else {{ alert("Location Not Supported"); }}
    }}
    </script>
    """, height=220)

    st.info("👆 UNSAFE Dabate Hi - Pehle Location Permission Allow Karo - Fir WhatsApp Pe Location + 1091 Pe Call - Dono Khul Jayega!")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<a href="tel:1091"><button style="background:#A855F7;color:white;border:none;padding:15px;border-radius:25px;width:100%;font-weight:bold;">📞 Women Safety 1091 - Call</button></a>', unsafe_allow_html=True)
        st.markdown('<a href="tel:112"><button style="background:#FF6B00;color:white;border:none;padding:15px;border-radius:25px;width:100%;font-weight:bold;margin-top:10px;">📞 Police 112 - Call</button></a>', unsafe_allow_html=True)
        if st.button("📞 Fake Call"):
            st.info("📞 Incoming Call... Mummy Calling... Uthao Aur Nikal Jao!")
    with col2:
        if st.button("📍 Share My Location"):
            st.markdown(f'[📍 Location Share Karo - {saved_no} Pe](https://wa.me/91{saved_no}?text=My Location)', unsafe_allow_html=True)
        if st.button("📊 ML Safety Score"):
            hour = datetime.now().hour
            score = 95 if 6 <= hour <= 18 else 55
            st.metric("Safety Score", f"{score}/100")
            st.progress(score/100)

    st.markdown("---")
    st.markdown("### 🗺️ Kaunsa Rasta Safe Hai? - Prediction")
    st.table(df_routes[["Route Name", "Safety Score"]])
    st.success(f"✅ Tumhe Is Raste Se Jana Chahiye: **{safest}** - Sabse Safe Hai!")
    st.warning(f"❌ Is Raste Se Mat Jana: **{df_routes.iloc[-1]['Route Name']}** - Unsafe Hai!")

    st.markdown("---")
    st.markdown("### 🛡️ SAFETY RULES")
    st.write("1. Always Share Live Location At Night")
    st.write("2. Do Not Take Lift From Strangers")
    st.write("3. Keep Your Phone Charged Always")
    st.write("4. If Someone Follows You, Go To Crowded Place And Press UNSAFE")
    st.write("5. Use Fake Call To Escape Any Bad Situation")
    st.write("6. Helpline: 112 - Police, 1091 - Women Helpline, 181 - Women Helpline")
    if st.button("I Will Follow Rules 💖"):
        st.success("Rules Saved! Stay Safe!")

    st.markdown("---")
    st.markdown("### 🤖 AI Chat Box")
    st.write("AI: Hello! I am GuardianAI. How can I help you?")
    msg = st.text_input("Type - I am in danger / I am scared / I am sad / How to go home")
    if st.button("Send"):
        m = msg.lower()
        if "danger" in m or "unsafe" in m:
            st.error(f"AI: Do Not Panic! UNSAFE Button Dabao - Location {saved_no} Pe Jayegi + 1091 Pe Call Lag Jayegi! Crowded Place Me Jao!")
        elif "scared" in m:
            st.warning("AI: Crowded Place Me Jao, Family Ko Location Bhejo, Fake Call Use Karo.")
        elif "sad" in m:
            st.info("AI: You Are Not Alone. You Are Brave And Strong! 💖")
        elif "home" in m:
            st.success(f"AI: {safest} Se Jao - Ye Sabse Safe Rasta Hai!")
        else:
            st.write("AI: I Am Here For You.")

    st.markdown("<p style='text-align:center;background:#1E293B;color:white;padding:15px;'>GUARDIAN AI<br>Made with Python by Tanya</p>", unsafe_allow_html=True)
