import streamlit as st
import pandas as pd
from datetime import datetime
import urllib.parse
import streamlit.components.v1 as components

st.set_page_config(page_title="Guardian AI - Women Safety", page_icon="🛡️", layout="centered")

st.image("https://images.unsplash.com/photo-1517842645767-c639042777db?w=800&q=80")
st.markdown("<h1 style='text-align:center;color:#1A1A2E;'>GUARDIAN AI</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;color:#5A5A5A;font-size:16px;'>Women Safety System | St. Soldier College, Jalandhar</p>", unsafe_allow_html=True)
st.markdown("<hr>", unsafe_allow_html=True)

COLLEGE_TO_ADAMPUR_LINK = "https://www.google.com/maps/dir/" + urllib.parse.quote("St Soldier College, Maksuda, Kartarpur, Jalandhar") + "/" + urllib.parse.quote("Adampur, Jalandhar, Punjab")

name = st.text_input("Enter Your Name", placeholder="Enter your full name")

if name:
    name = name.strip()
    st.success("Welcome " + name + " in Guardian AI")
    st.markdown("<h3 style='text-align:center;color:#1A1A2E;'>Welcome " + name + " in Guardian AI</h3>", unsafe_allow_html=True)

emergency_no = st.text_input("Emergency Contact Number", value="8194968248")

if st.button("💾 Save Number"):
    st.session_state["saved_no"] = emergency_no
    st.success("Number Saved Successfully")

saved_no = st.session_state.get("saved_no", "8194968248")
st.write("Saved Emergency Number: " + saved_no)

if st.button("Enter Guardian AI"):
    if name:
        st.success("Hello " + name + ". Welcome " + name + " in Guardian AI.")

if name:
    st.image("https://images.unsplash.com/photo-1529156069898-49953e39b3ac?w=800&q=80")
    st.markdown("---")
    st.markdown("### 1. I Am Safe")
    st.write("If you are safe, inform your emergency contact.")
    safe_link = "https://wa.me/91" + saved_no + "?text=Hi, I am " + name + ". I am Safe."
    st.markdown('<a href="' + safe_link + '" target="_blank"><button style="background:#0F7A55;color:white;border:none;padding:14px;border-radius:8px;width:100%;font-size:16px;font-weight:600;">I AM SAFE - Send Message</button></a>', unsafe_allow_html=True)

    st.image("https://images.unsplash.com/photo-1557597774-9d273605dfa9?w=800&q=80")
    st.markdown("---")
    st.markdown("### 2. Emergency - 📍 Live Location")
    st.write("Your location is NOT written in the app.")
    st.write("When you press UNSAFE, your current live location will be fetched - wherever you are standing.")
    st.write("For demo: You will be at college, so college location will appear.")
    st.info("📍 Location is always ON. It will never be blocked. If GPS is slow, college location will be used as fallback.")

    wa_number = saved_no
    unsafe_html = """
    <div style="font-family:Arial;">
      <button onclick="getLiveLocation()" style="background:#C81E1E;color:white;border:none;padding:14px;border-radius:8px;width:100%;font-size:16px;font-weight:600;cursor:pointer;">🚨 I AM UNSAFE - Send My Live Location</button>
      <div id="locResult" style="margin-top:12px;padding:12px;background:#F3F4F6;border-radius:8px;display:none;"></div>
      <div id="locBtns" style="margin-top:10px;display:none;">
        <a id="waBtn" href="#" target="_blank"><button style="background:#0F7A55;color:white;border:none;padding:12px;border-radius:8px;width:100%;font-weight:600;margin-top:8px;">Send 📍 Live Location on WhatsApp</button></a>
        <a href="tel:1091"><button style="background:#1A1A2E;color:white;border:none;padding:12px;border-radius:8px;width:100%;font-weight:600;margin-top:8px;">Call 1091 - Women Helpline</button></a>
      </div>
    </div>
    <script>
    function getLiveLocation() {
      var res = document.getElementById("locResult");
      var btns = document.getElementById("locBtns");
      res.style.display = "block";
      res.innerHTML = "Fetching your live location... Please wait...";
      var fallbackLat = 31.3260;
      var fallbackLon = 75.5762;
      var fallbackName = "St. Soldier College, Maksuda, Kartarpur, Jalandhar";
      function showLocation(lat, lon, label) {
        var mapLink = "https://www.google.com/maps?q=" + lat + "," + lon;
        var waMsg = "HELP! I AM UNSAFE! I am """ + name + """. My Live Location: " + mapLink + " (" + label + ") Please Help Me.";
        var waLink = "https://wa.me/91""" + wa_number + """?text=" + encodeURIComponent(waMsg);
        res.innerHTML = "<b>📍 Live Location Found:</b><br>" + label + "<br><a href='" + mapLink + "' target='_blank'>" + mapLink + "</a>";
        document.getElementById("waBtn").href = waLink;
        btns.style.display = "block";
      }
      if (navigator.geolocation) {
        navigator.geolocation.getCurrentPosition(
          function(pos) { showLocation(pos.coords.latitude, pos.coords.longitude, "Your Current Location - Where You Are Standing"); },
          function(err) { showLocation(fallbackLat, fallbackLon, fallbackName + " (Demo Location - College)"); },
          {enableHighAccuracy: true, timeout: 8000, maximumAge: 0}
        );
      } else {
        showLocation(fallbackLat, fallbackLon, fallbackName + " (Demo Location - College)");
      }
    }
    </script>
    """
    components.html(unsafe_html, height=280)

    if st.button("Call 1091 Directly"):
        st.markdown('<a href="tel:1091">CLICK HERE TO CALL 1091</a>', unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 3. Quick Actions")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<a href="tel:1091"><button style="background:#1A1A2E;color:white;border:none;padding:12px;border-radius:8px;width:100%;font-weight:600;">Women Helpline 1091 - Call</button></a>', unsafe_allow_html=True)
        st.markdown('<a href="tel:112"><button style="background:#2B2B2B;color:white;border:none;padding:12px;border-radius:8px;width:100%;font-weight:600;margin-top:10px;">Police 112 - Call</button></a>', unsafe_allow_html=True)
        if st.button("Fake Call"):
            st.info("Incoming Call - Mother Calling...")
    with col2:
        if st.button("📍 Share My Location"):
            st.success("📍 Location will be fetched on UNSAFE click - Where you are standing")
        if st.button("Check Safety Score"):
            hour = datetime.now().hour
            if 6 <= hour <= 18:
                score = 92
            else:
                score = 58
            st.metric("Safety Score", score)
            st.progress(score / 100)

    st.image("https://images.unsplash.com/photo-1477959858617-67f85cf4f1df?w=800&q=80")
    st.markdown("---")
    st.markdown("### 4. Safe Route - St. Soldier College to Adampur")
    st.write("Hello " + name + ". Your safe route from college to your Adampur area.")
    st.write("**From:** St. Soldier College, Maksuda, Kartarpur, Jalandhar")
    st.write("**To:** Adampur, Jalandhar")
    st.success("Recommended Route: St. Soldier College -> Maksuda -> Kartarpur Road -> Adampur (Main Road)")
    st.write("This is the main road route. Avoid isolated shortcuts after dark.")
    st.markdown('<a href="' + COLLEGE_TO_ADAMPUR_LINK + '" target="_blank"><button style="background:#0F7A55;color:white;border:none;padding:14px;border-radius:8px;width:100%;font-size:16px;font-weight:600;">Open Safe Route on Google Maps</button></a>', unsafe_allow_html=True)
    st.write(COLLEGE_TO_ADAMPUR_LINK)
    st.write("Want a different destination?")
    destination = st.text_input("Enter Destination", value="Adampur")
    if st.button("Show Route"):
        if destination:
            dest2 = urllib.parse.quote(destination + ", Jalandhar")
            link2 = "https://www.google.com/maps/dir/" + urllib.parse.quote("St Soldier College Jalandhar, Maksuda Kartarpur") + "/" + dest2
            st.write("Route From College To " + destination)
            st.write(link2)

    st.markdown("---")
    st.markdown("### 5. Safety Analysis")
    st.write("Safety data for College to Adampur route.")
    graph_data = pd.DataFrame({
        "Route": ["College to Adampur (Main Road)", "College to Adampur (Shortcut)", "Maksuda Road", "Kartarpur Road"],
        "Safety Score": [92, 45, 78, 82]
    })
    st.write("Route Safety Graph - Bar Chart")
    st.bar_chart(graph_data.set_index("Route"))
    time_data = pd.DataFrame({
        "Time": ["6 AM", "10 AM", "2 PM", "6 PM", "10 PM", "12 AM"],
        "Safety": [95, 98, 90, 70, 40, 25]
    })
    st.write("Safety By Time Graph - Line Chart")
    st.line_chart(time_data.set_index("Time"))
    col_a, col_b = st.columns(2)
    with col_a:
        st.metric("Day Safety", "92%")
        st.progress(0.92)
    with col_b:
        st.metric("Night Safety", "58%")
        st.progress(0.58)

    st.image("https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?w=800&q=80")
    st.markdown("---")
    st.markdown("### 6. Safety Guidelines")
    st.write("1. Always share live location at night.")
    st.write("2. Use the main road from College to Adampur. Avoid isolated shortcuts.")
    st.write("3. Do not accept lift from strangers.")
    st.write("4. Keep your phone charged.")
    st.write("5. If followed, go to a crowded place and press UNSAFE.")
    st.write("6. Use Fake Call to escape any bad situation.")
    st.write("7. Helpline: 112 - Police, 1091 - Women Helpline, 181 - Women Helpline")
    if st.button("💾 Save Guidelines"):
        st.success("Guidelines Saved. Stay Safe, " + name + ".")

    st.markdown("---")
    st.markdown("### 7. AI Assistant")
    st.write("AI: Hello " + name + ". I am Guardian AI. How can I help you?")
    msg = st.text_input("Type - I am in danger / I am scared / I am sad / How to go to Adampur")
    if st.button("Send Message"):
        m = msg.lower()
        if "danger" in m or "unsafe" in m:
            st.error("Do not panic " + name + ". Press UNSAFE. Go to a crowded place on the main road.")
        elif "scared" in m:
            st.warning("Go to a crowded place. Send your location to family.")
        elif "sad" in m:
            st.info("You are not alone " + name + ". You are brave and strong.")
        elif "adampur" in m or "home" in m:
            st.success(name + ", Use the College to Adampur main road route above. Do not use shortcuts at night.")
        else:
            st.write("I am here for you, " + name + ".")

    st.markdown("---")
    st.markdown("<p style='text-align:center;background:#1A1A2E;color:white;padding:15px;border-radius:8px;'><b>GUARDIAN AI</b><br>Women Safety Project | St. Soldier College, Jalandhar | Made with Python by Taniya</p>", unsafe_allow_html=True)
