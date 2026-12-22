import streamlit as st
from ui.home import show_home

st.set_page_config(
    page_title="Histora",
    page_icon="🏛️",
    layout="wide"
)

if "page" not in st.session_state:
    st.session_state.page = "home"

if st.session_state.page == "home":
    show_home()

elif st.session_state.page == "camera":
    st.title("📷 Artifact Scanner")
    st.write("Camera and artifact recognition will be added in future development.")

    if st.button("Back to Home"):
        st.session_state.page = "home"
        st.rerun()