import streamlit as st
from utils.analyzer import extract_text_from_pdf, calculate_match_score

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI-Based Resume Analyzer",
    page_icon="🚀",
    layout="wide"
)

# ---------------- HEADER ----------------
st.title("🚀 AI-Based Resume Analyzer")
st.markdown("Upload resume and compare with job description using clean ATS scoring.")

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.header("📂 Upload Resume")
    file = st.file_uploader("Upload PDF Resume", type=["pdf"])
    st.info("PDF only supported")

# ---------------- INPUT ----------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("📄 Job Description")
    job_description = st.text_area("Paste Job Description", height=300)

with col2:
    st.subheader("⚙️ Controls")
    analyze_btn = st.button("🔍 Analyze Resume", use_container_width=True)

# ---------------- PROCESS ----------------
if analyze_btn:

    if file is None:
        st.error("Upload resume first")

    elif not job_description.strip():
        st.error("Enter job description")

    else:

        with st.spinner("Processing..."):

            resume_text = extract_text_from_pdf(file)

            score, matched_keywords = calculate_match_score(
                resume_text,
                job_description
            )

        # ---------------- OUTPUT ----------------
        st.success("Analysis Completed 🎉")

        col3, col4, col5 = st.columns(3)

        with col3:
            st.metric("ATS Score", f"{score}%")

        with col4:
            st.metric("Matched Skills", len(matched_keywords))

        with col5:
            st.metric(
                "Status",
                "Excellent" if score >= 80 else "Good" if score >= 60 else "Needs Improvement"
            )

        # Progress
        st.subheader("📊 Score")
        st.progress(score)

        # Keywords
        st.subheader("✅ Matched Keywords")

        if matched_keywords:
            st.success(", ".join(matched_keywords))
        else:
            st.warning("No matches found")

        # Debug safe view
        with st.expander("📄 Resume Text (Cleaned)"):
            st.write(resume_text)

        with st.expander("📌 Job Description"):
            st.write(job_description)