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
    color: #00e5ff;
}
.subtitle {
    color: #b0bec5;
}
.result-box {
    background-color: #111827;
    padding: 20px;
    color:#b0bec5;
    border-radius: 12px;
    border-left: 5px solid #00e676;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------
# HEADER
# ---------------------------
st.markdown("<h1 style='color:#00e5ff;'>🧬 Forensic Evidence Analysis Dashboard</h1>", unsafe_allow_html=True)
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
        <div class="subtitle">Identify tyre type & manufacturer</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="big-card">
        <div class="icon">🖐️</div>
        <div class="title">Fingerprint Analysis</div>
        <div class="subtitle">Minutiae & pattern classification</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="big-card">
        <div class="icon">🔬</div>
        <div class="title">Other Forensic Marks</div>
        <div class="subtitle">Tool marks, shoe prints</div>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# ---------------------------
# EVIDENCE UPLOAD
# ---------------------------
st.subheader("📤 Upload Forensic Evidence")

evidence_type = st.selectbox(
    "Select Evidence Type",
    ["Tyre Mark", "Fingerprint", "Other"]
)

uploaded_file = st.file_uploader(
    "Upload Image",
    type=["jpg", "png", "jpeg"]
)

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
