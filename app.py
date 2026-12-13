import streamlit as st

# ================= PAGE CONFIGURATION =================

st.set_page_config(
    page_title="HISTORA",
    page_icon="🏛️",
    layout="wide"
)

# ================= CUSTOM CSS =================

st.markdown("""
<style>
.stApp {
    background-color: #F7F1E5;
}

h1, h2, h3 {
    color: #493323;
}

p {
    color: #66513D;
}

.stButton button {
    background-color: #A77B36;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 25px;
}

.stButton button:hover {
    background-color: #80603C;
    color: white;
}

section[data-testid="stSidebar"] {
    background-color: #EEF0F5;
}
</style>
""", unsafe_allow_html=True)


# ================= SESSION STATE =================

if "navigation" not in st.session_state:
    st.session_state.navigation = "Home"

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "quiz_submitted" not in st.session_state:
    st.session_state.quiz_submitted = False


# ================= NAVIGATION FUNCTION =================

def go_to(page):
    st.session_state.navigation = page


# ================= SIDEBAR =================

st.sidebar.title("🏛️ HISTORA")

st.sidebar.write(
    "Discover History Through Every Artifact"
)

st.sidebar.divider()

pages = [
    "Home",
    "Artifact Scanner",
    "Historical Stories",
    "AI History Chat",
    "History Quiz"
]

selected_page = st.sidebar.radio(
    "Navigate",
    pages,
    key="navigation"
)

# BACK TO HOME BUTTON

if selected_page != "Home":

    st.sidebar.divider()

    st.sidebar.button(
        "⬅️ Back to Home",
        on_click=go_to,
        args=("Home",),
        use_container_width=True
    )

st.sidebar.divider()

visitor = st.sidebar.selectbox(
    "Who are you?",
    ["Child", "Student", "Tourist", "Researcher"]
)

language = st.sidebar.selectbox(
    "Choose Language",
    ["English", "Hindi", "Telugu", "Tamil"]
)

st.sidebar.divider()

st.sidebar.caption("HISTORA | Explore the Past 🌍")


# ================= HOME PAGE =================

if selected_page == "Home":

    st.title("🏛️ HISTORA")

    st.subheader(
        "Discover History Through Every Artifact"
    )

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

        st.button(
            "Open Artifact Scanner",
            on_click=go_to,
            args=("Artifact Scanner",),
            use_container_width=True
        )

    with col2:

        st.subheader("📚 Historical Stories")

        st.write("Discover the origin of ancient artifacts.")

        st.button(
            "Explore Stories",
            on_click=go_to,
            args=("Historical Stories",),
            use_container_width=True
        )

    with col3:

        st.subheader("🤖 AI History Chat")

        st.write("Ask questions about history.")

        st.button(
            "Open AI Chat",
            on_click=go_to,
            args=("AI History Chat",),
            use_container_width=True
        )

    st.divider()

    st.header("🌍 Begin Your Journey")

    st.write("Visitor:", visitor)
    st.write("Language:", language)

    st.button(
        "Start Exploring 🚀",
        on_click=go_to,
        args=("Artifact Scanner",),
        use_container_width=True
    )


# ================= ARTIFACT SCANNER =================

elif selected_page == "Artifact Scanner":

    st.title("📸 Artifact Scanner")

    st.subheader("Discover the History Behind Your Artifact")

    st.write(
        "Upload or capture a historical artifact using the options below."
    )

    st.divider()

    # IMAGE UPLOAD

    st.subheader("📁 Upload Artifact Image")

    uploaded_image = st.file_uploader(
        "Choose an artifact image",
        type=["jpg", "jpeg", "png"],
        key="artifact_upload"
    )

    st.divider()

    # CAMERA

    st.subheader("📷 Capture Using Camera")

    st.write(
        "Allow camera permission in your browser to take a picture."
    )

    camera_image = st.camera_input(
        "Take a picture of your artifact",
        key="artifact_camera"
    )

    st.divider()

    # IMAGE SELECTION

    if uploaded_image is not None:

        image = uploaded_image

    else:

        image = camera_image

    # IMAGE PREVIEW AND ANALYSIS

    if image is not None:

        st.subheader("🖼️ Artifact Preview")

        st.image(
            image,
            caption="Selected Historical Artifact",
            width=450
        )

        st.success("Artifact image selected successfully!")

        if st.button(
            "🔍 Analyze Artifact",
            use_container_width=True
        ):

            st.success("Image uploaded successfully!")

            st.info(
                "Your image is ready for analysis. "
                "AI artifact identification will be connected "
                "to the backend in the next stage."
            )

    else:

        st.info(
            "Please upload an image or capture an artifact "
            "using your camera."
        )


# ================= HISTORICAL STORIES =================

elif selected_page == "Historical Stories":

    st.title("📚 Historical Stories")

    st.write(
        "Discover fascinating stories from ancient history."
    )

    with st.expander("🏺 Indus Valley Civilization"):

        st.write(
            "The Indus Valley Civilization was one of the "
            "earliest urban civilizations, known for its "
            "well-planned cities and drainage systems."
        )

    with st.expander("🏛️ Ancient Egypt"):

        st.write(
            "Ancient Egypt is famous for its pyramids, "
            "pharaohs and remarkable architecture."
        )

    with st.expander("⚔️ Ancient Rome"):

        st.write(
            "Ancient Rome influenced architecture, "
            "engineering, law and culture across the world."
        )


# ================= AI HISTORY CHAT =================

elif selected_page == "AI History Chat":

    st.title("🤖 AI History Chat")

    st.write(
        "Ask questions about historical events and artifacts."
    )

    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):

            st.write(message["content"])

    question = st.chat_input(
        "Ask something about history..."
    )

    if question:

        st.session_state.chat_history.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):

            st.write(question)

        response = (
            "Thank you for your question! "
            "The AI history chatbot backend will be connected "
            "in the next development stage."
        )

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": response
        })

        with st.chat_message("assistant"):

            st.write(response)


# ================= HISTORY QUIZ =================

elif selected_page == "History Quiz":

    st.title("📝 History Quiz")

    st.write("Test your knowledge of ancient history!")

    answer = st.radio(
        "Which civilization built the pyramids of Giza?",
        [
            "Roman Civilization",
            "Egyptian Civilization",
            "Indus Valley Civilization",
            "Greek Civilization"
        ],
        key="history_answer"
    )

    if st.button("Submit Answer"):

        st.session_state.quiz_submitted = True

        if answer == "Egyptian Civilization":

            st.success("Correct answer! Excellent work! 🎉")

        else:

            st.error("Incorrect answer. Please try again!")

    st.divider()

    st.caption("Keep learning and exploring history! 🌍")