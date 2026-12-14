import streamlit as st
from ui.home import show_home

st.set_page_config(
    page_title="HISTORA",
    page_icon="🏛️",
    layout="wide"
)

show_home()