import streamlit as st
import pandas as pd
from database import init_db, add_mood, get_moods, add_health, get_health

st.set_page_config(page_title="Elderly Companion", page_icon="❤️", layout="wide")
init_db()

st.title("❤️ Elderly Companion")
st.subheader("Your Health, Happiness and Safety Matter")
st.caption("A simple wellness companion for older adults and their caretakers.")

role = st.sidebar.selectbox("Choose dashboard", ["Elderly", "Caretaker"])

if role == "Elderly":
    st.header("Welcome!")
    st.info("Use the sections below to check in, record health information, or request help.")

    tab1, tab2, tab3 = st.tabs(["😊 Mood check-in", "🩺 Health check-in", "🚨 Emergency"])
    with tab1:
        st.subheader("How are you feeling today?")
        mood = st.radio("Choose your mood", ["Happy", "Okay", "Sad", "Anxious", "Lonely"], horizontal=True)
        note = st.text_input("Would you like to add a note? (optional)")
        if st.button("Save mood"):
            add_mood(mood, note)
            st.success("Your mood check-in has been saved.")

    with tab2:
        st.subheader("Record today's health readings")
        c1, c2 = st.columns(2)
        with c1:
            systolic = st.number_input("Blood pressure – systolic", min_value=0, max_value=300, value=0)
            heart_rate = st.number_input("Heart rate (bpm)", min_value=0, max_value=250, value=0)
        with c2:
            diastolic = st.number_input("Blood pressure – diastolic", min_value=0, max_value=200, value=0)
            weight = st.number_input("Weight (kg)", min_value=0.0, max_value=400.0, value=0.0)
        if st.button("Save health check-in"):
            add_health(systolic, diastolic, heart_rate, weight)
            st.success("Health check-in saved. If you feel unwell, contact your healthcare professional.")

    with tab3:
        st.warning("Use this only for a real emergency. This demo button records an alert in the app; it does not contact emergency services.")
        if st.button("🚨 Record emergency alert", type="primary"):
            st.error("Emergency alert requested. Please call your local emergency number or your registered caretaker directly.")

    st.header("Daily activities")
    st.write("Medicine reminders and memory games will be added in the next development step.")

else:
    st.header("Caretaker dashboard")
    st.write("Review the latest information entered by the elderly user.")
    mood_rows = get_moods()
    health_rows = get_health()
    st.subheader("Mood check-ins")
    if mood_rows:
        st.dataframe(pd.DataFrame(mood_rows, columns=["Date and time", "Mood", "Note"]), use_container_width=True)
    else:
        st.info("No mood check-ins recorded yet.")
    st.subheader("Health records")
    if health_rows:
        st.dataframe(pd.DataFrame(health_rows, columns=["Date and time", "Systolic BP", "Diastolic BP", "Heart rate", "Weight"]), use_container_width=True)
    else:
        st.info("No health records recorded yet.")

st.divider()
st.caption("Student project prototype. Not a medical device and not a substitute for professional care.")
