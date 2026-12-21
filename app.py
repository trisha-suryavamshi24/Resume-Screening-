import re
from io import BytesIO

import fitz
import pandas as pd
import streamlit as st
from docx import Document
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="TalentLens | Resume Screening", page_icon="📄", layout="wide")

SKILLS = [
    "python", "java", "sql", "excel", "machine learning", "deep learning",
    "power bi", "tableau", "pandas", "numpy", "data analysis", "statistics",
    "html", "css", "javascript", "communication", "problem solving"
]

def load_css():
    try:
        with open("style.css", encoding="utf-8") as file:
            st.markdown(f"<style>{file.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        st.info("Keep style.css in the same folder as app.py for the full design.")

def read_resume(uploaded_file):
    name = uploaded_file.name.lower()
    data = uploaded_file.getvalue()
    if name.endswith(".pdf"):
        with fitz.open(stream=data, filetype="pdf") as pdf:
            return " ".join(page.get_text() for page in pdf)
    if name.endswith(".docx"):
        doc = Document(BytesIO(data))
        parts = [p.text for p in doc.paragraphs]
        for table in doc.tables:
            for row in table.rows:
                parts.extend(cell.text for cell in row.cells)
        return " ".join(parts)
    if name.endswith(".txt"):
        return data.decode("utf-8", errors="ignore")
    return ""

def has_skill(text, skill):
    pattern = r"(?<![a-z0-9+#.])" + re.escape(skill) + r"(?![a-z0-9+#.])"
    return re.search(pattern, text.lower()) is not None

def analyse(job_description, files):
    names, texts, skipped = [], [], []
    for file in files:
        try:
            text = read_resume(file)
            if text.strip():
                names.append(file.name)
                texts.append(text)
            else:
                skipped.append(f"{file.name}: no readable text")
        except Exception as exc:
            skipped.append(f"{file.name}: {exc}")

    if not texts:
        raise ValueError("No readable resume text found. Upload text-based PDF, DOCX or TXT files.")

    job_skills = [skill for skill in SKILLS if has_skill(job_description, skill)]
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform([job_description] + texts)
    similarities = cosine_similarity(matrix[0:1], matrix[1:]).flatten()

    rows = []
    for i, resume in enumerate(texts):
        matched = [s for s in job_skills if has_skill(resume, s)]
        missing = [s for s in job_skills if s not in matched]
        skill_score = len(matched) / len(job_skills) * 100 if job_skills else 0
        final_score = similarities[i] * 60 + skill_score * 0.40
        rows.append({
            "Candidate": names[i],
            "Similarity Score (%)": round(similarities[i] * 100, 2),
            "Skill Score (%)": round(skill_score, 2),
            "Final Score (%)": round(final_score, 2),
            "Matched Skills": ", ".join(matched) if matched else "None detected",
            "Missing Skills": ", ".join(missing) if missing else ("None detected" if job_skills else "No skills identified"),
        })

    result = pd.DataFrame(rows).sort_values("Final Score (%)", ascending=False).reset_index(drop=True)
    result.insert(0, "Rank", range(1, len(result) + 1))
    return result, job_skills, skipped

load_css()

st.markdown("""
<div class="hero">
  <div class="eyebrow">RECRUITMENT ANALYTICS · RESUME COMPARISON</div>
  <h1>Make every resume<br><span>easier to review.</span></h1>
  <p>Compare resume content with a job description using TF-IDF similarity and predefined skill matching.</p>
</div>
<div class="notice"><b>Human review matters.</b> Scores are text-based comparison indicators only.
They do not measure a person's ability and must not be used as automatic hiring decisions.</div>
""", unsafe_allow_html=True)

left, right = st.columns([1.08, 0.92], gap="large")
with left:
    st.markdown('<div class="step">01 / JOB REQUIREMENTS</div>', unsafe_allow_html=True)
    st.subheader("Job description")
    job_description = st.text_area(
        "Job description",
        placeholder="Paste the role description, responsibilities and required qualifications here...",
        height=250, label_visibility="collapsed"
    )
    st.caption("The app checks for skills from its built-in skill list.")

with right:
    st.markdown('<div class="step">02 / RESUME FILES</div>', unsafe_allow_html=True)
    st.subheader("Upload candidate resumes")
    uploaded_files = st.file_uploader(
        "Upload PDF, DOCX or TXT files",
        type=["pdf", "docx", "txt"], accept_multiple_files=True
    )
    st.markdown("""
    <div class="format-card">
      <div class="format-symbol">↥</div>
      <b>Supported document formats</b>
      <span>PDF · DOCX · TXT</span>
      <small>Text-based documents work best. Scanned PDFs are not OCR-processed.</small>
    </div>
    """, unsafe_allow_html=True)

if st.button("Analyse resumes  →", type="primary", use_container_width=True):
    if len(job_description.strip()) < 20:
        st.error("Please enter a job description of at least 20 characters.")
    elif not uploaded_files:
        st.error("Please upload at least one resume.")
    else:
        with st.spinner("Extracting resume text and calculating comparison scores..."):
            try:
                result, job_skills, skipped = analyse(job_description, uploaded_files)
                st.session_state["result"] = result
                st.session_state["job_skills"] = job_skills
                st.session_state["skipped"] = skipped
            except ValueError as exc:
                st.error(str(exc))
            except Exception as exc:
                st.error(f"Analysis could not be completed: {exc}")

if "result" in st.session_state:
    result = st.session_state["result"]
    job_skills = st.session_state["job_skills"]
    skipped = st.session_state["skipped"]
    st.markdown("---")
    st.markdown('<div class="step">03 / RESULTS</div>', unsafe_allow_html=True)
    st.header("Resume screening summary")
    a, b, c = st.columns(3)
    a.metric("Resumes analysed", len(result))
    b.metric("Required skills found", len(job_skills))
    c.metric("Highest final score", f"{result.iloc[0]['Final Score (%)']:.2f}%")

    if job_skills:
        st.markdown("**Skills detected in the job description**")
        st.markdown(" ".join(f"`{skill}`" for skill in job_skills))
    else:
        st.warning("No skills from the built-in list were detected. Skill scores are 0%.")
    st.subheader("Candidate comparison")
    st.dataframe(result, use_container_width=True, hide_index=True)
    st.subheader("Candidate Performance Overview")

    chart_data = result[["Candidate", "Final Score (%)"]].copy()

    st.bar_chart(
        chart_data,
        x="Candidate",
        y="Final Score (%)",
        horizontal=True,
        height=400,
        use_container_width=True
    )
    st.download_button(
        "Download screening results (CSV)  ↓",
        data=result.to_csv(index=False).encode("utf-8-sig"),
        file_name="Resume_Screening_Results.csv",
        mime="text/csv", type="primary"
    )
    if skipped:
        with st.expander(f"Files not included ({len(skipped)})"):
            for item in skipped:
                st.write("• " + item)
    st.caption("Formula: Final Score = (Similarity Score × 0.60) + (Skill Score × 0.40). This is a screening aid, not a hiring recommendation.")

st.markdown('<footer class="footer"><b>TALENTLENS</b><span>Resume comparison workspace · Python + Streamlit</span></footer>', unsafe_allow_html=True)
