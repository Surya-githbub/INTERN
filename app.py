"""
Clinical Document Intelligence Assistant

Prototype developed for the Cotiviti AI Internship Assessment.

Author: Surya Teja Tatakula

"""




import streamlit as st
import json
import time

# -------------------------------------------------
# Page Configuration
# -------------------------------------------------

st.set_page_config(
    page_title="Clinical Document Intelligence Assistant",
    page_icon="🏥",
    layout="wide"
)

# -------------------------------------------------
# Session State
# -------------------------------------------------

if "clinical_note" not in st.session_state:
    st.session_state.clinical_note = ""

# -------------------------------------------------
# Functions
# -------------------------------------------------

def load_sample_note():
    with open("sample_note.txt", "r", encoding="utf-8") as file:
        st.session_state.clinical_note = file.read()


def load_sample_output():
    with open("sample_output.json", "r", encoding="utf-8") as file:
        return json.load(file)

# -------------------------------------------------
# Header
# -------------------------------------------------

st.title("🏥 Clinical Document Intelligence Assistant")

st.subheader("Transform Clinical Notes into Actionable Intelligence")

st.info(
    """
### Clinical Intelligence Review Dashboard

This prototype demonstrates how Artificial Intelligence assists healthcare reviewers by converting
unstructured clinical documentation into structured, review-ready clinical intelligence.

⚠ AI-generated results are intended to assist reviewers and should always be validated before
clinical or coding decisions.
"""
)

st.divider()

# -------------------------------------------------
# Load Sample Note
# -------------------------------------------------

col1, col2 = st.columns([1,2])

with col1:

    if st.button("📄 Load Sample Note"):

        load_sample_note()

with col2:

    st.caption(
        "Load a realistic emergency department note for demonstration."
    )

# -------------------------------------------------
# Clinical Note Input
# -------------------------------------------------

st.subheader("📋 Step 1 — Clinical Documentation Input")

st.caption(
    "Paste your clinical documentation below or load the sample note."
)

st.text_area(
    "Clinical Note",
    key="clinical_note",
    height=320
)

st.success("✅ Clinical note is ready for analysis.")

st.divider()

# -------------------------------------------------
# Generate Button
# -------------------------------------------------

generate = st.button(
    "🚀 Generate Clinical Intelligence",
    use_container_width=True
)

# -------------------------------------------------
# Dashboard
# -------------------------------------------------

if generate:

    # Simulate AI Processing
    with st.spinner("🔍 AI is analyzing the clinical documentation..."):
        time.sleep(2)
        result = load_sample_output()

    st.divider()

    # -------------------------------------------------
    # Review Status
    # -------------------------------------------------

    st.subheader("🟡 Review Status")

    status = result["review_status"]

    if "Human" in status:
        st.warning(status)
    else:
        st.success(status)

    # -------------------------------------------------
    # Executive Summary
    # -------------------------------------------------

    st.subheader("📋 Executive Summary")

    st.info(result["executive_summary"])

    st.divider()

    # -------------------------------------------------
# Clinical Findings
# -------------------------------------------------

    st.subheader("🩺 Clinical Findings")

    col1, col2 = st.columns(2)

# ---------------- Left Column ---------------- #

    with col1:

        with st.expander("🩺 Diagnoses", expanded=True):

            for diagnosis in result["diagnoses"]:
                st.success(diagnosis)

        with st.expander("💊 Medications", expanded=True):

            for med in result["medications"]:
                st.write(f"💊 {med}")

# ---------------- Right Column ---------------- #

    with col2:

        with st.expander("🏥 Procedures", expanded=True):

            for procedure in result["procedures"]:
                st.write(f"🏥 {procedure}")

        with st.expander("🧪 Laboratory Tests", expanded=True):

            for test in result["laboratory_tests"]:
                st.write(f"🧪 {test}")

    st.divider()

# -------------------------------------------------
# Suggested ICD-10 Codes
# -------------------------------------------------

    st.subheader("📄 Suggested ICD-10 Codes")

    with st.expander("View Suggested ICD-10 Codes", expanded=True):

        for code in result["icd10_codes"]:
            st.write(f"✅ {code}")

    st.divider()

# -------------------------------------------------
# Clinical Risk Flags
# -------------------------------------------------

    st.subheader("🚩 Clinical Risk Flags")

    if result["risk_flags"]:

        for flag in result["risk_flags"]:
            st.error(flag)

    else:
        st.success("No significant clinical risk flags detected.")

    st.divider()

# -------------------------------------------------
# Documentation Completeness Review
# -------------------------------------------------

    st.subheader("⚠ Documentation Completeness Review")

    for item in result["documentation_review"]:
        st.warning(item)

    st.divider()

# -------------------------------------------------
# Reviewer Checklist
# -------------------------------------------------

    st.subheader("✅ Reviewer Checklist")

    check1 = st.checkbox("Validate extracted diagnoses")
    check2 = st.checkbox("Verify medications")
    check3 = st.checkbox("Review suggested ICD-10 codes")
    check4 = st.checkbox("Confirm documentation completeness")
    check5 = st.checkbox("Ready for final review")

    if check1 and check2 and check3 and check4 and check5:
        st.success("✅ Review completed successfully!")

    st.divider()

# -------------------------------------------------
# Footer
# -------------------------------------------------

    st.caption(
        "Clinical Intelligence Review Dashboard v1.0 | "
        "Prototype developed for Cotiviti AI Internship Assessment"
    )