import streamlit as st


def show_home():
    st.title("🏛️ Histora")
    st.caption("AI-Powered Smart Museum Guide")

    st.write(
        "Point your camera at any artifact and discover its story."
    )

    if st.button("Start Exploring"):
        st.session_state.page = "camera"
        st.info("Artifact Scanner will be available here.")