
import streamlit as st

st.set_page_config(
    page_title="HISTORA",
    page_icon="🏛️",
    layout="wide"
)

# Custom styling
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
</style>
""", unsafe_allow_html=True)

# Header
st.title("🏛️ HISTORA")

st.subheader("Discover History Through Every Artifact")

st.write(
    "Explore ancient artifacts, uncover forgotten stories "
    "and experience history in your own language."
)

st.divider()

# Visitor profile
st.header("Who are you?")

visitor = st.selectbox(
    "Select your profile",
    ["Child", "Student", "Tourist", "Researcher"]
)

# Language
st.header("Choose your language")

language = st.selectbox(
    "Select language",
    ["English", "Hindi", "Telugu", "Tamil"]
)

st.divider()

# Artifact upload
st.header("Explore Historical Artifacts")

uploaded_image = st.file_uploader(
    "Upload an artifact image",
    type=["jpg", "jpeg", "png"]
)

camera_image = st.camera_input("Or capture an artifact")

if uploaded_image:
    st.image(uploaded_image, width=400)

elif camera_image:
    st.image(camera_image, width=400)

if st.button("Start Exploring 🚀"):
    st.success("Welcome to HISTORA!")
    st.write("Visitor:", visitor)
    st.write("Language:", language)

    if uploaded_image or camera_image:
        st.success("Your artifact image is ready!")
    else:
        st.info("Upload an artifact image to continue.")
