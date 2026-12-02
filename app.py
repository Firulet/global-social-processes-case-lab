from pathlib import Path

import streamlit as st

st.set_page_config(
    page_title="Global Social Processes | Case Lab",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.iframe(Path(__file__).with_name("case_lab.html"), height="content")
