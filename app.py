import streamlit as st
from PIL import Image
import numpy as np

# ---------------------------
# PAGE CONFIG
# ---------------------------
st.set_page_config(
    page_title="Forensic Pattern Identification",
    page_icon="🧬",
    layout="wide"
)

# ---------------------------
# CUSTOM DARK THEME CSS
# ---------------------------
st.markdown("""
<style>
body {
    background-color: #0e1117;
}
.big-card {
    background-color: #1c1f26;
    padding: 25px;
    border-radius: 15px;
    text-align: center;
    box-shadow: 0 0 15px rgba(0,255,255,0.1);
}
.icon {
    font-size: 60px;
}
.title {
    font-size: 22px;
    font-weight: bold;
    color: #ed8032;
}
.subtitle {
    color: #b0bec5;
}
.result-box {
    background-color: #111827;
    padding: 20px;
    font-size: 42px;
    color:#b0bec5;
    border-radius: 12px;
    border-left: 5px solid #00e676;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------
# HEADER
# ---------------------------
st.markdown("<h1 style='color:#ed8032;'>🧬 AI Based Forensic Evidence Analysis Dashboard</h1>", unsafe_allow_html=True)
st.markdown("<p style='color:#b0bec5;'>Tyre Marks • Fingerprints • Forensic Patterns</p>", unsafe_allow_html=True)

st.divider()

# ---------------------------
# MAIN CARDS
# ---------------------------
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="big-card">
        <div class="icon">🚗</div>
        <div class="title">Tyre Mark Analysis</div>
        <div class="subtitle">Upload tyre mark image</div>
    </div>
    """, unsafe_allow_html=True)

    tyre_file = st.file_uploader(
        "Upload Tyre Mark",
        type=["jpg", "png", "jpeg"],
        key="tyre",
        label_visibility="collapsed"
    )

with col2:
    st.markdown("""
    <div class="big-card">
        <div class="icon">🖐️</div>
        <div class="title">Fingerprint Analysis</div>
        <div class="subtitle">Upload fingerprint image</div>
    </div>
    """, unsafe_allow_html=True)

    finger_file = st.file_uploader(
        "Upload Fingerprint",
        type=["jpg", "png", "jpeg"],
        key="finger",
        label_visibility="collapsed"
    )

with col3:
    st.markdown("""
    <div class="big-card">
        <div class="icon">🔬</div>
        <div class="title">Other Forensic Marks</div>
        <div class="subtitle">Upload forensic mark</div>
    </div>
    """, unsafe_allow_html=True)

    other_file = st.file_uploader(
        "Upload Other Mark",
        type=["jpg", "png", "jpeg"],
        key="other",
        label_visibility="collapsed"
    )


st.divider()

# ---------------------------
# EVIDENCE UPLOAD
# ---------------------------
st.subheader("📤 Upload Forensic Evidence")

uploaded_file = None
evidence_type = None

if tyre_file:
    evidence_type = "Tyre Mark"
    uploaded_file = tyre_file

elif finger_file:
    evidence_type = "Fingerprint"
    uploaded_file = finger_file

elif other_file:
    evidence_type = "Other"
    uploaded_file = other_file



if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Evidence", use_container_width=True)

    st.subheader("🧠 AI / Pattern Analysis Result")

    # Placeholder logic (to be replaced by AI later)
    if evidence_type == "Tyre Mark":
        st.markdown("""
        <div class="result-box">
        <b>Predicted Tyre Type:</b> Radial<br>
        <b>Manufacturer:</b> MRF (Sample)<br>
        <b>Pattern:</b> Symmetric Tread<br>
        <b>Confidence:</b> 82%
        </div>
        """, unsafe_allow_html=True)

    elif evidence_type == "Fingerprint":
        st.markdown("""
        <div class="result-box">
        <b>Fingerprint Pattern:</b> Loop<br>
        <b>Minutiae Count:</b> 64<br>
        <b>Core Detected:</b> Yes<br>
        <b>Confidence:</b> 87%
        </div>
        """, unsafe_allow_html=True)

    else:
        st.markdown("""
        <div class="result-box">
        <b>Mark Type:</b> Tool Mark<br>
        <b>Similarity Match:</b> 74%<br>
        <b>Reference ID:</b> TM-1023
        </div>
        """, unsafe_allow_html=True)

else:
    st.info("⬆️ Upload an image to start analysis")

st.divider()

st.caption("⚖️ This system is a decision-support tool for forensic experts")
