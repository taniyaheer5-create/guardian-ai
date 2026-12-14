import streamlit as st
import pandas as pd

st.set_page_config(page_title="Guardian AI", page_icon="🛡️")

st.title("🛡️ Guardian AI")
st.write("Your Personal Safety Assistant")

name = st.text_input("Enter Your Name")
age = st.number_input("Enter Your Age", min_value=1, max_value=100)

if st.button("Check Safety"):
    if name:
        st.success(f"Hello {name}, You Are Safe!")
        st.balloons()
    else:
        st.warning("Please Enter Your Name First!")

st.subheader("Safety Tips")
st.write("1. Always share your live location with family")
st.write("2. Keep your phone charged")
st.write("3. Trust your instincts")

st.subheader("Emergency Contacts")
data = {
    "Service": ["Police", "Ambulance", "Women Helpline"],
    "Number": ["112", "108", "1091"]
}
df = pd.DataFrame(data)
st.table(df)

st.write("Made with ❤️ for Safety")
