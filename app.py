import streamlit as st
from analyzer import analyze_resume
from parser import extract_text

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")

st.title("AI Resume Analyzer")
st.caption("A portfolio project for comparing a resume with a job description.")
st.info(
    "This project uses transparent keyword and phrase matching. It is an educational "
    "decision-support tool, not an automated hiring decision or a guarantee of ATS results."
)

with st.sidebar:
    st.header("About this project")
    st.write("Upload a PDF, DOCX or TXT resume, paste a job description, and review matched skills, gaps and suggestions.")
    st.markdown("**Tech:** Python · Streamlit · PyPDF2 · python-docx")

uploaded = st.file_uploader("Upload your resume", type=["pdf", "docx", "txt"])
job_description = st.text_area("Paste the job description", height=230, placeholder="Paste the complete job description here...")

if st.button("Analyze resume", type="primary", use_container_width=True):
    if uploaded is None:
        st.error("Please upload a resume first.")
    elif not job_description.strip():
        st.error("Please paste a job description.")
    else:
        try:
            resume_text = extract_text(uploaded)
            if not resume_text.strip():
                st.error("No readable text was found. Try a text-based PDF or DOCX file.")
            else:
                result = analyze_resume(resume_text, job_description)
                st.subheader("Analysis results")
                c1, c2, c3 = st.columns(3)
                c1.metric("Keyword match", f"{result['match_score']}%")
                c2.metric("Matched skills", len(result["matched"]))
                c3.metric("Skills to review", len(result["missing"]))

                st.progress(result["match_score"] / 100)
                left, right = st.columns(2)
                with left:
                    st.markdown("#### Matched skills")
                    if result["matched"]:
                        st.success(", ".join(result["matched"]))
                    else:
                        st.write("No matches found from the built-in skill list.")
                with right:
                    st.markdown("#### Skills not detected")
                    if result["missing"]:
                        st.warning(", ".join(result["missing"]))
                    else:
                        st.success("All detected job-description skills also appear in the resume.")

                st.markdown("#### Suggestions")
                for suggestion in result["suggestions"]:
                    st.write(f"- {suggestion}")

                st.download_button(
                    "Download analysis report",
                    data=result["report"],
                    file_name="resume_analysis_report.txt",
                    mime="text/plain",
                )
                with st.expander("View extracted resume text"):
                    st.text(resume_text[:12000])
        except Exception as exc:
            st.error(f"Could not analyze this file: {exc}")
