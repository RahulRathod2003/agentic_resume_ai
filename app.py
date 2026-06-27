import streamlit as st
import plotly.express as px
from pypdf import PdfReader
from utils.preprocess import clean_resume
from utils.parser import extract_skills, extract_jd_skills
from utils.scoring import calculate_score
from utils.llm_analyzer import analyze_resume_with_llm
from utils.report_generator import generate_report

st.set_page_config(
    page_title="AI Resume Screening Assistant",
    page_icon="📄",
    layout="wide"
)

st.sidebar.title("📌 Dashboard")
st.sidebar.info("""
AI Resume Screening Assistant

Features:
✅ ATS Score
✅ Skill Matching
✅ AI Analysis
✅ Interview Questions
✅ PDF Report
""")

st.title("📄 Agentic AI Resume Screening Assistant")
st.markdown("### Smart Resume Analysis using ATS + AI")

st.subheader("Upload Resume & Job Description")

uploaded_resume = st.file_uploader("Upload Resume", type=["pdf"])
job_description = st.text_area("Paste Job Description Here")


def extract_text_from_pdf(pdf_file):
    reader = PdfReader(pdf_file)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text

    return text


if st.button("Analyze Resume"):
    with st.spinner("Analyzing Resume..."):

        if uploaded_resume is not None and job_description:

            resume_text = extract_text_from_pdf(uploaded_resume)

            llm_analysis = analyze_resume_with_llm(
                resume_text,
                job_description
            )

            cleaned_resume = clean_resume(resume_text)
            cleaned_jd = clean_resume(job_description)

            resume_skills = extract_skills(cleaned_resume)
            jd_skills = extract_jd_skills(cleaned_jd)

            matched_skills, missing_skills, ats_score = calculate_score(
                resume_skills,
                jd_skills
            )

            st.header("📊 Analysis Results")
            st.metric("ATS Score", f"{ats_score:.2f}%")

            st.subheader("✅ Matched Skills")
            for skill in matched_skills:
                st.success(skill)

            st.subheader("❌ Missing Skills")
            for skill in missing_skills:
                st.error(skill)

            st.subheader("📈 Skill Match Chart")

            labels = ["Matched", "Missing"]
            values = [len(matched_skills), len(missing_skills)]

            fig = px.pie(
                names=labels,
                values=values,
                hole=0.4,
                title="Skill Match Overview"
            )

            fig.update_layout(width=500, height=400)

            st.plotly_chart(fig)

            st.subheader("🤖 AI Analysis")
            formatted_analysis = llm_analysis.replace("**", "")
            formatted_analysis = formatted_analysis.replace(
                "Candidate Summary:",
                "\n📌 Candidate Summary\n"
            )
            formatted_analysis = formatted_analysis.replace(
                "Strengths:",
                "\n💪 Strengths\n"
            )

            formatted_analysis = formatted_analysis.replace(
                "Weaknesses:",
                "\n⚠ Weaknesses\n"
            )

            formatted_analysis = formatted_analysis.replace(
                "Skill Gap Analysis:",
                "\n📉 Skill Gap Analysis\n"
            )

            formatted_analysis = formatted_analysis.replace(
                "Interview Questions:",
                "\n🎯 Interview Questions\n"
            )

            st.text(formatted_analysis)
            

            report_file = generate_report(
                ats_score,
                matched_skills,
                missing_skills,
                llm_analysis
            )

            with open(report_file, "rb") as file:
                st.download_button(
                    label="📥 Download Analysis Report",
                    data=file,
                    file_name="resume_analysis_report.pdf",
                    mime="application/pdf"
                )

        else:
            st.warning("Please upload resume and enter job description")