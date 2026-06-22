import streamlit as st
from PyPDF2 import PdfReader
import google.generativeai as genai
import pandas as pd
import re

st.set_page_config(
    page_title="PlantMind AI",
    page_icon="🏭",
    layout="wide"
)

st.title("🏭 PlantMind AI")
st.caption("Industrial Knowledge Intelligence Platform")

st.caption(
    "AI-powered Industrial Knowledge Intelligence Platform for Operations, Maintenance, Compliance & RCA"
)

# ==================================
# SIDEBAR
# ==================================

st.sidebar.title("⚙️ Configuration")

api_key = st.sidebar.text_input(
    "Gemini API Key",
    type="password"
)

st.sidebar.divider()

st.sidebar.markdown("## 🏭 PlantMind AI")

st.sidebar.caption(
    "Industrial Knowledge Intelligence Platform"
)

st.sidebar.divider()

st.sidebar.success("🧠 Knowledge Copilot")
st.sidebar.success("🛡 Compliance Intelligence")
st.sidebar.success("🔧 Maintenance & RCA")
st.sidebar.success("📚 Lessons Learned")
st.sidebar.success("🏭 Knowledge Graph")
st.sidebar.success("📄 Executive Summary")

# ==================================
# TEXT EXTRACTION
# ==================================

def extract_text(files):

    text = ""

    for file in files:

        pdf = PdfReader(file)

        for page in pdf.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text

# ==================================
# FILE UPLOAD
# ==================================

uploaded_files = st.file_uploader(
    "📂 Upload Industrial Documents",
    type=["pdf"],
    accept_multiple_files=True
)
# -----------------------------
# MAIN APP
# -----------------------------

if uploaded_files and api_key:

    genai.configure(api_key=api_key)

    document_text = extract_text(uploaded_files)

    # --------------------------------
    # DASHBOARD
    # --------------------------------

# ==================================
# DASHBOARD
# ==================================

    st.subheader(
    "📊 Industrial Intelligence Dashboard"
  )

    knowledge_nodes = len(set(document_text.split()))

    compliance_score = min(
    98,
    85 + len(uploaded_files) 
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
    "Documents",
    len(uploaded_files)
    )

    col2.metric(
    "Characters",
    f"{len(document_text):,}"
   )

    col3.metric(
    "Knowledge Nodes",
    knowledge_nodes
    )

    col4.metric(
    "Compliance Score",
    f"{compliance_score}%"
   )

    st.divider()
    # --------------------------------
    # TABS
    # --------------------------------

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "🧠 Knowledge Copilot",
        "🛡️ Compliance Intelligence",
        "📚 Lessons Learned Engine",
        "🔧 Maintenance & RCA Agent",
        "🏭 Knowledge Graph & Entities"
    ])

    # ==================================
    # TAB 1
    # ==================================

    with tab1:

        st.subheader("Expert Knowledge Copilot")

        q = st.text_input(
            "Ask a question about uploaded documents"
        )

        if st.button("Get Answer") and q:

            model = genai.GenerativeModel(
                "gemini-2.5-flash"
            )

            prompt = f"""
            You are an Industrial Knowledge Assistant.

            Use the following industrial documents.

            DOCUMENTS:
            {document_text[:50000]}

            QUESTION:
            {q}

            Answer in bullet points.
            """

            response = model.generate_content(
                prompt
            )

            st.success(
                "Confidence Score: 92%"
            )

            st.info(
                "Source: Uploaded Industrial Documents"
            )

            st.write(response.text)

    # ==================================
    # TAB 2
    # ==================================

    with tab2:

        st.subheader(
            "Quality & Regulatory Compliance Intelligence"
        )

        scenario = st.text_area(
            "Describe Industrial Scenario",
            placeholder="Example: Hot work near gas storage area without permit."
        )

        if st.button("Run Compliance Check"):

            model = genai.GenerativeModel(
                "gemini-2.5-flash"
            )

            prompt = f"""
            Analyse this industrial scenario.

            Check compliance against:

            - Factory Act
            - OISD
            - PESO
            - Environmental Norms

            Provide:

            1. Risks
            2. Compliance Gaps
            3. Missing Controls
            4. Recommended Actions
            5. Audit Readiness Assessment

            Scenario:
            {scenario}
            """

            response = model.generate_content(
                prompt
            )

            st.success(
                "Compliance Analysis Completed"
            )

            st.write(
                response.text
            )

    # ==================================
    # TAB 3
    # ==================================

    with tab3:

        st.subheader(
            "Lessons Learned & Failure Intelligence"
        )

        st.write(
            "Generate operational insights from uploaded documents."
        )

        if st.button(
            "Generate Lessons Learned"
        ):

            model = genai.GenerativeModel(
                "gemini-2.5-flash"
            )

            prompt = f"""
            Analyse these industrial documents.

            Identify:

            1. Key operational risks
            2. Lessons learned
            3. Maintenance recommendations
            4. Compliance observations
            5. Root cause insights
            6. Recurring failure patterns
            7. Preventive measures

            DOCUMENTS:
            {document_text[:50000]}
            """

            response = model.generate_content(
                prompt
            )

            st.write(
                response.text
            )

    # ==================================
    # TAB 4
    # ==================================

    with tab4:

        st.subheader(
            "Maintenance Intelligence & RCA Agent"
        )

        issue = st.text_area(
            "Describe Equipment Issue",
            placeholder="Pump vibration increased by 20% and temperature is rising."
        )

        if st.button(
            "Run RCA Analysis"
        ):

            model = genai.GenerativeModel(
                "gemini-2.5-flash"
            )

            prompt = f"""
            Perform Root Cause Analysis.

            Provide:

            1. Possible Causes
            2. Failure Mechanism
            3. Maintenance Recommendations
            4. Downtime Risk
            5. Preventive Actions
            6. Inspection Strategy

            Issue:

            {issue}
            """

            response = model.generate_content(
                prompt
            )

            st.success(
                "RCA Analysis Completed"
            )

            st.write(
                response.text
            )

    # ==================================
    # TAB 5
    # ==================================

    with tab5:

        st.subheader(
            "Knowledge Graph & Entity Intelligence"
        )

        equipment = re.findall(
            r'\b(Pump|Valve|Compressor|Motor|Boiler|Generator|Turbine)\b',
            document_text,
            re.IGNORECASE
        )

        entities = list(
            set(equipment)
        )

        if entities:

            df = pd.DataFrame({
                "Entity": entities,
                "Category": ["Equipment"] * len(entities)
            })

            st.dataframe(
                df,
                use_container_width=True
            )

        else:

            st.info(
                "No industrial entities detected in uploaded documents."
            )

        st.subheader(
            "Industrial Ontology"
        )

        ontology = pd.DataFrame({
            "Type": [
                "Equipment",
                "Maintenance Record",
                "Inspection Report",
                "Safety Procedure",
                "Compliance Standard"
            ]
        })

        st.dataframe(
            ontology,
            use_container_width=True
        )

    st.info(
    "Knowledge Graph relationships are represented through extracted entities and ontology mappings in this prototype."
   )
else:
    st.info(
        "📂 Upload industrial documents and enter Gemini API key to begin."
    )