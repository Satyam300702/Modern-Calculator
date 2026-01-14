# -*- coding: utf-8 -*-
"""
Created on Wed Jan 14 10:20:09 2026

@author: HP
"""

import streamlit as st
from time import sleep

st.set_page_config(page_title="Modern Calculator")

st.title("Modern Calculator")
st.caption("Developed by Nasa Scienstist")

a = st.number_input("Enter value of a ",step=1)
operation = st.selectbox(
    "Select operation",
    ["+","-","*","%","Power","log"])
b = st.number_input("Enter value of b ",step=1)

message_box = st.empty()

if st.button("Calculate the result"):
    messages = [
        "Initializing ultra-advanced calculator 🚀",
        "Downloading more RAM...",
        "Consulting ancient mathematicians 📜",
        "Calling ChatGPT’s cousin 🤙",
        "Error detected: User too lazy 😴",
        "Trying to fix laziness...",
        "Fix failed ❌",
        "Restarting the universe 🌍",
        "Still restarting...",
        "Enough drama.",
        "Final answer ready 🎉",
        "Don't be lazy — calculate it manually using pen and copy 📓✏️"
    ]

    for msg in messages:
        message_box.markdown(f"## {msg}")
        sleep(1)