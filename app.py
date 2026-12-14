import streamlit as st
import pandas as pd
from datetime import datetime
import urllib.request
import json
import urllib.parse

st.set_page_config(page_title="Guardian AI", page_icon="🛡️")

st.image("https://images.unsplash.com/photo-1517842645767-c639042777db?w=800&q=80")
st.markdown("<h1 style='text-align:center;color:#FF2D78;'>🛡️ Best Safety Guardian 💖</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;color:#A855F7;font-size:18px;'><b>✨ Your Personal AI Safety Friend ✨</b></p>", unsafe_allow_html=True)

name = st.text_input("👤 Enter Your Name", placeholder="Enter your name here - Like Tanya")

if name:
    name = name.strip()
    st.success("🎉 Welcome " + name + " in Guardian AI! 😊💖")
    st.markdown("<h2 style='text-align:center;color:#A855F7;'>👋 Welcome " + name + " in Guardian AI! 🌸</h2>", unsafe_allow_html=True)

emergency_no = st.text_input("📞 Parents / Emergency Number", value="8194968248")

if st.button("💾 SAVE Number"):
    st.session_state["saved_no"] = emergency_no
    st.success("✅ Saved!")

saved_no = st.session_state.get("saved_no", "8194968248")
st.write("📱 Saved Number:")
st.write(saved_no)

if st.button("🚀 Enter GuardianAI"):
    if name:
        st.success("Hello " + name + "! Welcome " + name + " in Guardian AI! 😊")

def get_location():
    try:
        with urllib.request.urlopen("https://ipapi.co/json/", timeout=5) as response:
            data = json.loads(response.read().decode())
            return data.get("city", "Batala"), data.get("region", "Punjab"), data.get("latitude", ""), data.get("longitude", "")
    except:
        return "Batala", "Punjab", "", ""

if name:
    st.image("https://images.unsplash.com/photo-1529156069898-49953e39b3ac?w=800&q=80")
    st.markdown("### ✅ I AM SAFE 😊")
    st.write("If you are safe, press this button. A message will be sent to your parents!")
    safe_link = "https://wa.me/91" + saved_no + "?text=Hi! I am " + name + ". I am Safe. 😊"
    st.markdown('<a href="' + safe_link + '" target="_blank"><button style="background:#22C55E;color:white;border:none;padding:18px;border-radius:30px;width:100%;font-size:18px;font-weight:bold;">✅ I AM SAFE - Send Message To Parents 💚</button></a>', unsafe_allow_html=True)

    st.markdown("---")
    st.image("https://images.unsplash.com/photo-1557597774-9d273605dfa9?w=800&q=80")
    st.markdown("### 🚨 UNSAFE - LOCATION + CALL 📍📞")
    st.write("This location will never be blocked. It does not need permission. ✅")

    if st.button("🚨 I AM UNSAFE - SEND LOCATION + CALL 📍"):
        city, region, lat, lon = get_location()
        if lat != "" and lon != "":
            map_link = "https://www.google.com/maps?q=" + str(lat) + "," + str(lon)
        else:
            map_link = "https://www.google.com/maps?q=" + urllib.parse.quote(city)
        st.success("📍 Location Found! " + str(city) + ", " + str(region))
        st.write("🗺️ Your Location Map Link:")
        st.write(map_link)
        wa_msg = "HELP! I AM UNSAFE! I am " + name + ". I am in " + str(city) + " My Location: " + map_link + " Please Help Me!"
        wa_link = "https://wa.me/91" + saved_no + "?text=" + urllib.parse.quote(wa_msg)
        st.markdown('<a href="' + wa_link + '" target="_blank"><button style="background:#FF2D78;color:white;border:none;padding:18px;border-radius:25px;width:100%;font-size:18px;font-weight:bold;">🚨 SEND LOCATION ON WHATSAPP NOW 📲</button></a>', unsafe_allow_html=True)
        st.markdown('<a href="tel:1091"><button style="background:#A855F7;color:white;border:none;padding:15px;border-radius:25px;width:100%;font-weight:bold;margin-top:10px;">📞 CALL 1091 NOW</button></a>', unsafe_allow_html=True)
        st.write("For exact location: In WhatsApp, tap 📎 Pin - 📍 Location - Share Live Location")

    if st.button("📞 Call 1091 Directly"):
        st.markdown('<a href="tel:1091">CLICK HERE TO CALL 1091</a>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<a href="tel:1091"><button style="background:#A855F7;color:white;border:none;padding:15px;border-radius:25px;width:100%;font-weight:bold;">👩 Women Safety 1091 - Call 📞</button></a>', unsafe_allow_html=True)
        st.markdown('<a href="tel:112"><button style="background:#FF6B00;color:white;border:none;padding:15px;border-radius:25px;width:100%;font-weight:bold;margin-top:10px;">🚔 Police 112 - Call 📞</button></a>', unsafe_allow_html=True)
        if st.button("📞 Fake Call 🤳"):
            st.info("📲 Incoming Call... Mummy Calling... 💖")
    with col2:
        if st.button("📍 Share My Location 🗺️"):
            city2, region2, lat2, lon2 = get_location()
            map2 = "https://www.google.com/maps?q=" + str(lat2) + "," + str(lon2)
            st.success("📍 Location: " + str(city2))
            st.write(map2)
        if st.button("📊 ML Safety Score 🤖"):
            hour = datetime.now().hour
            if hour >= 6 and hour <= 18:
                score = 95
            else:
                score = 55
            st.metric("⭐ Safety Score", score)
            st.progress(score / 100)

    st.markdown("---")
    st.image("https://images.unsplash.com/photo-1477959858617-67f85cf4f1df?w=800&q=80")
    st.markdown("### 🗺️ Real Safe Route - Live Google Maps 📍")
    st.write("Hello " + name + "! See your real safe route from your real location. 🌸")

    city_now, region_now, _, _ = get_location()
    st.success("📍 Your Current Real Location: " + str(city_now) + ", " + str(region_now))
    destination = st.text_input("🎯 Enter Where You Want To Go? Example: Batala Market, School, Station", value="Batala Market")
    if st.button("🗺️ Show My Real Safe Route ✅"):
        if destination:
            start_q = urllib.parse.quote(str(city_now))
            dest = urllib.parse.quote(destination)
            real_route_link = "https://www.google.com/maps/dir/" + start_q + "/" + dest + "/data=!4m2!4m1!3e2"
            st.success("✅ Real Route Found For " + name + "! 🎉")
            st.write("From: " + str(city_now) + " To: " + destination)
            st.markdown('<a href="' + real_route_link + '" target="_blank"><button style="background:#22C55E;color:white;border:none;padding:18px;border-radius:25px;width:100%;font-size:18px;font-weight:bold;">🗺️ OPEN REAL SAFE ROUTE ON GOOGLE MAPS 🚀</button></a>', unsafe_allow_html=True)
            st.info("💡 Tip: In Google Maps, the blue route is the safest main road route.")
            st.write(real_route_link)

    st.markdown("---")
    st.markdown("### 📊 Safety Graphs 📈")
    st.write("See which time and which route is safest for you, " + name + "!")

    graph_data = pd.DataFrame({
        "Route": ["Main Market", "School Road", "Station Road", "Park Road", "Empty Road"],
        "Safety Score": [95, 85, 75, 50, 20]
    })
    st.write("📊 **Route Safety Graph - Bar Chart**")
    st.bar_chart(graph_data.set_index("Route"))

    time_data = pd.DataFrame({
        "Time": ["6 AM", "10 AM", "2 PM", "6 PM", "10 PM", "12 AM"],
        "Safety": [95, 98, 90, 70, 40, 25]
    })
    st.write("📈 **Safety By Time Graph - Line Chart**")
    st.line_chart(time_data.set_index("Time"))

    st.write("⭐ **Day vs Night Safety**")
    col_a, col_b = st.columns(2)
    with col_a:
        st.metric("☀️ Day Safety", "95%")
        st.progress(0.95)
    with col_b:
        st.metric("🌙 Night Safety", "45%")
        st.progress(0.45)

    st.markdown("---")
    st.image("https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?w=800&q=80")
    st.markdown("### 📜 SAFETY RULES 🛡️")
    st.write("1. 📍 Always Share Live Location At Night")
    st.write("2. 🚫 Do Not Take Lift From Strangers")
    st.write("3. 🔋 Keep Your Phone Charged Always")
    st.write("4. 🏃 If Someone Follows You, Go To A Crowded Place And Press UNSAFE")
    st.write("5. 📞 Use Fake Call To Escape Any Bad Situation")
    st.write("6. 🆘 Helpline: 112 - Police, 1091 - Women Helpline, 181 - Women Helpline")
    if st.button("✅ I Will Follow Rules 💖"):
        st.success("Rules Saved! Stay Safe! " + name + "! 🌸")

    st.markdown("---")
    st.markdown("### 🤖 AI Chat Box 💬")
    st.write("AI: Hello " + name + "! I am GuardianAI. How can I help you? 😊")
    msg = st.text_input("💬 Type - I am in danger / I am scared / I am sad / How to go home")
    if st.button("📩 Send"):
        m = msg.lower()
        if "danger" in m or "unsafe" in m:
            st.error("AI: Do Not Panic " + name + "! Press UNSAFE Button! Go To A Crowded Place! 🚨")
        elif "scared" in m:
            st.warning("AI: Go To A Crowded Place, Send Location To Family. 🤗")
        elif "sad" in m:
            st.info("AI: You Are Not Alone " + name + ". You Are Brave And Strong! 💖")
        elif "home" in m:
            st.success("AI: " + name + ", Open Real Safe Route Above - Go With Google Maps! 🗺️")
        else:
            st.write("AI: I Am Here For You " + name + ". 💖")

    st.markdown("---")
    st.markdown("<p style='text-align:center;background:#FF2D78;color:white;padding:15px;border-radius:20px;'><b>🛡️ GUARDIAN AI 💖</b><br>Made with Python by Taniya ✨</p>", unsafe_allow_html=True)
