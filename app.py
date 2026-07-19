import streamlit as st
from pdf_reader import extract_text
from analyzer import analyze_resume
from job_matcher import match_resume
from dashboard import create_gauge
from charts import skill_chart
from report_generator import generate_report
from ats_parser import (
    calculate_score,
    extract_skills,
    missing_sections,
)
import os

# -----------------------
# PAGE CONFIG
# -----------------------
st.set_page_config(
    page_title="AI Resume Analyzer Pro",
    page_icon="🤖",
    layout="wide"
)

# -----------------------
# LOAD CSS
# -----------------------
def load_css():
    if os.path.exists("style.css"):
        with open("style.css") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# -----------------------
# HEADER
# -----------------------
st.markdown(
"""
<div class="title">
🤖 AI Resume Analyzer Pro
</div>

<div class="subtitle">
Analyze • Improve • Get Interview Ready
</div>
""",
unsafe_allow_html=True
)

st.divider()

# -----------------------
# SIDEBAR
# -----------------------
with st.sidebar:
    st.header("About")
    st.write(
        """
This AI Resume Analyzer uses Google Gemini
to analyze resumes, estimate ATS compatibility,
identify missing skills, and generate interview
questions.
"""
    )

    st.divider()

    st.success("Tech Stack")
    st.write("""
- Python
- Streamlit
- Gemini AI
- PyPDF2
""")

# -----------------------
# SESSION STATE
# -----------------------
# Streamlit reruns the whole script on every interaction (including the
# "Match Resume" button below), so anything we want to survive a rerun
# has to live in st.session_state rather than a plain local variable.
for key, default in {
    "resume_text": None,
    "skills": None,
    "missing": None,
    "local_score": None,
    "analysis": None,
    "match_result": None,
}.items():
    if key not in st.session_state:
        st.session_state[key] = default

# -----------------------
# FILE UPLOAD
# -----------------------
uploaded_file = st.file_uploader(
    "📄 Upload Resume (PDF)",
    type=["pdf"]
)

if uploaded_file:

    st.success("Resume Uploaded Successfully")

    resume_text = extract_text(uploaded_file)
    skills = extract_skills(resume_text)
    missing = missing_sections(resume_text)
    local_score = calculate_score(resume_text)

    st.session_state.resume_text = resume_text
    st.session_state.skills = skills
    st.session_state.missing = missing
    st.session_state.local_score = local_score

    with st.expander("Preview Resume Text"):
        st.write(resume_text[:2500])

    if st.button("🚀 Analyze Resume"):
        with st.spinner("Analyzing Resume..."):
            st.session_state.analysis = analyze_resume(resume_text)
        # Analyzing a fresh resume invalidates any previous JD match
        st.session_state.match_result = None

else:
    st.info("Upload your resume to begin.")

# -----------------------
# RESULTS (persist across reruns via session_state)
# -----------------------
if st.session_state.analysis is not None:

    analysis = st.session_state.analysis
    skills = st.session_state.skills
    missing = st.session_state.missing
    local_score = st.session_state.local_score
    ats = analysis["ats_score"]

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Skills", len(skills))
    c2.metric("Missing Sections", len(missing))
    c3.metric("AI ATS", ats)
    c4.metric("Resume ATS", local_score)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.plotly_chart(create_gauge(ats), use_container_width=True)

    with col2:
        st.progress(ats / 100)
        st.subheader("🧠 Resume Summary")
        st.info(analysis["summary"])

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("💪 Strengths")
        for item in analysis["strengths"]:
            st.success(item)

    with col2:
        st.subheader("❌ Missing Skills")
        for item in analysis["missing_skills"]:
            st.error(item)

    st.divider()

    st.subheader("📝 Suggestions")
    for s in analysis["suggestions"]:
        st.info(s)

    st.divider()

    st.subheader("🚀 Technologies to Learn")
    cols = st.columns(4)
    for i, tech in enumerate(analysis["technologies"]):
        cols[i % 4].success(tech)

    st.divider()

    st.subheader("🎯 Interview Questions")
    for i, q in enumerate(analysis["interview_questions"], start=1):
        st.write(f"{i}. {q}")

    st.divider()

    st.subheader("🛠 Skills Detected")
    cols = st.columns(4)
    for i, skill in enumerate(skills):
        cols[i % 4].success(skill)

    st.divider()

    st.plotly_chart(skill_chart(skills), use_container_width=True)

    st.subheader("⚠ Missing Resume Sections")
    for section in missing:
        st.warning(section)

    st.divider()

    generate_report(
        "Resume_Report.pdf",
        analysis,
        local_score,
        skills,
        missing
    )

    with open("Resume_Report.pdf", "rb") as pdf:
        st.download_button(
            label="📥 Download PDF Report",
            data=pdf,
            file_name="Resume_Report.pdf",
            mime="application/pdf"
        )

    # -----------------------
    # JOB DESCRIPTION MATCH
    # -----------------------
    st.divider()
    st.header("💼 Job Description Match")

    job_description = st.text_area(
        "Paste Job Description",
        height=250
    )

    if st.button("Match Resume"):
        st.session_state.match_result = match_resume(
            st.session_state.resume_text,
            job_description
        )

    if st.session_state.match_result is not None:
        match_score, missing_keywords = st.session_state.match_result

        st.metric("Resume Match", f"{match_score}%")
        st.progress(match_score / 100)

        st.subheader("Missing Keywords")
        if missing_keywords:
            for word in missing_keywords:
                st.warning(word)
        else:
            st.success("Excellent Match!")