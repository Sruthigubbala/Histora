
import streamlit as st


def show_home():

    st.title("🏛️ HISTORA")

    st.subheader("Discover History Through Every Artifact")

    st.write(
        "Explore ancient artifacts, uncover forgotten stories "
        "and experience history in your own language."
    )

    st.divider()

    st.header("✨ Explore HISTORA")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("📸 Artifact Scanner")
        st.write("Upload or capture historical artifacts.")

    with col2:
        st.subheader("📚 Historical Stories")
        st.write("Discover the origin of ancient artifacts.")

    with col3:
        st.subheader("🤖 AI History Chat")
        st.write("Ask questions about history.")

    st.divider()

    st.header("🌍 Begin Your Journey")

    if st.button("Start Exploring 🚀"):
        st.session_state["page"] = "camera"
        st.success("Welcome to HISTORA!")
