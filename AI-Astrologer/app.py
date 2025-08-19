import streamlit as st
from datetime import date, time
from utils import get_zodiac_sign, life_path_number, give_traits, answer_question

st.title("AI Astrologer")

# Collect user inputs
name = st.text_input("Enter your Name")
dob = st.date_input("Date of Birth", value=date(2000,1,1))
tob = st.time_input("Time of Birth", value=time(12,0))
pob = st.text_input("Place of Birth")
question = st.text_area("Ask a Question (Optional)")

if st.button("Get Reading"):
    
    sign = get_zodiac_sign(dob)
    lpn = life_path_number(dob)
    traits = give_traits(sign)

    st.subheader("Your Astrology Reading")
    st.write(f"Hello {name}, based on your birth details:")

    st.write(f"- Sun Sign: {sign}")
    st.write(f"- Life Path Number: {lpn}")

    st.subheader("Personality Traits")
    st.write(traits)

    # If user asks a question
    if question:
        st.subheader("Your Question")
        st.write(question)
        response = answer_question(question, sign, lpn)
        st.write("Astrology says:")
        st.write(response)
