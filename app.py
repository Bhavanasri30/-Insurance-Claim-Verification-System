import streamlit as st
import pandas as pd
import plotly.express as px
from PIL import Image
import os
import json
from dotenv import load_dotenv
import google.generativeai as genai

dotenv_path = os.path.join(os.path.dirname(__file__), ".env")
load_dotenv(dotenv_path)
st.write("KEY =", os.getenv("GEMINI_API_KEY"))

gemini_api_key = os.getenv("GEMINI_API_KEY")
st.write("API Key Found:", gemini_api_key is not None)
model = None

if gemini_api_key:
    genai.configure(api_key=gemini_api_key)
    model = genai.GenerativeModel("gemini-2.5-flash")


def generate_analysis(prompt, uploaded_image):
    if model is None:
        st.warning(
            "GEMINI_API_KEY is not configured. Using offline sample analysis output."
        )
        return {
            "issue_type": "broken_part",
            "object_part": "rear bumper",
            "severity": "high",
            "valid_image": True,
            "claim_status": "supported",
            "reason": "Sample analysis is shown because GEMINI_API_KEY is not configured.",
        }

    response = model.generate_content([prompt, uploaded_image])
    text = response.text.strip()
    text = text.replace("```json", "")
    text = text.replace("```", "")
    text = text.strip()

    start = text.find("{")
    end = text.rfind("}") + 1
    text = text[start:end]

    return json.loads(text)

# -----------------------------

# PAGE CONFIG

# -----------------------------

st.set_page_config(
page_title="Insurance Claim Verification System",
page_icon="🛡️",
layout="wide"
)

# -----------------------------

# DARK THEME CSS

# -----------------------------

st.markdown("""

<style>

.main {
    background-color: #0E1117;
}

.block-container {
    padding-top: 1rem;
}

.metric-card {
    background-color: #1A1F2B;
    padding: 20px;
    border-radius: 15px;
    text-align: center;
    border: 1px solid #2D3748;
}

.metric-title {
    font-size: 14px;
    color: #B0B0B0;
}

.metric-value {
    font-size: 28px;
    font-weight: bold;
    color: white;
}

.dashboard-title {
    font-size: 34px;
    font-weight: bold;
    color: white;
}

.section-title {
    font-size: 22px;
    font-weight: bold;
    color: white;
    margin-top: 20px;
}

</style>

""", unsafe_allow_html=True)

# -----------------------------

# SIDEBAR

# -----------------------------

st.sidebar.title("🛡️ Insurance Dashboard")

menu = st.sidebar.radio(
"Navigation",
[
"Dashboard",
"Claims Data",
"Image Analysis",
"Analytics"
]
)

# -----------------------------

# DASHBOARD PAGE

# -----------------------------

if menu == "Dashboard":
    st.markdown(
        '<p class="dashboard-title">Insurance Claim Verification System</p>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-title">Total Claims</div>
            <div class="metric-value">44</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-title">Supported</div>
            <div class="metric-value">31</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-title">High Risk</div>
            <div class="metric-value">8</div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-title">Manual Review</div>
            <div class="metric-value">5</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.subheader("Project Overview")

    st.info(
        "This dashboard analyzes insurance claims using image evidence, "
        "claim information, and historical user data."
    )


# -----------------------------

# CLAIMS DATA PAGE

# -----------------------------

elif menu == "Claims Data":
    st.markdown(
        '<p class="section-title">Claims Dataset</p>',
        unsafe_allow_html=True
    )

    csv_file = st.file_uploader(
        "Upload Claims CSV",
        type=["csv"]
    )

    if csv_file:

        df = pd.read_csv(csv_file)

        st.success("CSV Loaded Successfully")

        st.dataframe(
            df,
            use_container_width=True
        )

        st.write("Total Records:", len(df))


# -----------------------------

# IMAGE ANALYSIS PAGE

# -----------------------------

elif menu == "Image Analysis":
    st.markdown(
        '<p class="section-title">Claim Image Analysis</p>',
        unsafe_allow_html=True
    )

    uploaded_image = st.file_uploader(
        "Upload Claim Image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_image:

        image = Image.open(uploaded_image)

        st.image(
            image,
            caption="Uploaded Claim Image",
            use_container_width=True
        )

        if st.button("Analyze Claim"):
            prompt = """
You are an insurance claim assistant.

Analyze the image.

Return ONLY JSON.

{
  "issue_type":"",
  "object_part":"",
  "severity":"",
  "valid_image": true,
  "claim_status":"",
  "reason":""
}

Rules:
* severity = low, medium, high, unknown
* claim_status = supported, contradicted, not_enough_information
* issue_type = dent, crack, scratch, broken_part, water_damage, stain, other

Return JSON only.
"""

            try:
                data = generate_analysis(prompt, image)

                st.success("Analysis Completed")

                col1, col2 = st.columns(2)

                with col1:
                    st.metric("Issue Type", data.get("issue_type", ""))
                    st.metric("Severity", data.get("severity", ""))

                with col2:
                    st.metric("Object Part", data.get("object_part", ""))
                    st.metric("Claim Status", data.get("claim_status", ""))

                st.text_area(
                    "Reason",
                    value=data.get("reason", ""),
                    height=120
                )

                st.json(data)
            except Exception as e:
                st.error(f"Error: {e}")


# -----------------------------

# ANALYTICS PAGE

# -----------------------------

elif menu == "Analytics":
    st.markdown(
        '<p class="section-title">Claim Analytics</p>',
        unsafe_allow_html=True
    )

    severity_df = pd.DataFrame({
        "Severity": ["Low", "Medium", "High"],
        "Count": [10, 18, 16]
    })

    fig1 = px.bar(
        severity_df,
        x="Severity",
        y="Count",
        title="Severity Distribution"
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

    status_df = pd.DataFrame({
        "Status": ["Supported", "Review", "Rejected"],
        "Count": [31, 5, 8]
    })

    fig2 = px.pie(
        status_df,
        names="Status",
        values="Count",
        title="Claim Status Distribution"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

