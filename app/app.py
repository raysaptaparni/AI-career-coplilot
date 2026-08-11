import streamlit as st
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import sys
import os
import sqlite3

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from src.database import create_database, save_analysis

create_database()


def extract_resume_text(uploaded_file):
    reader = PdfReader(uploaded_file)

    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text


def analyze_resume(resume, job_description):
    vectorizer = TfidfVectorizer(stop_words="english")

    vectors = vectorizer.fit_transform(
        [resume, job_description]
    )

    score = cosine_similarity(
        vectors[0],
        vectors[1]
    )[0][0] * 100

    feature_names = vectorizer.get_feature_names_out()

    resume_words = {
        feature_names[i]
        for i, value in enumerate(vectors[0].toarray()[0])
        if value > 0
    }

    job_words = {
        feature_names[i]
        for i, value in enumerate(vectors[1].toarray()[0])
        if value > 0
    }

    matched = sorted(resume_words.intersection(job_words))
    missing = sorted(job_words - resume_words)

    return score, matched, missing


st.set_page_config(
    page_title="AI Career Copilot",
    page_icon="💼",
    layout="wide"
)

st.title("💼 AI Career Copilot")
st.subheader("Resume–Job Matching & Skill Gap Analyzer")

uploaded_file = st.file_uploader(
    "Upload your resume",
    type=["pdf"]
)

job_description = st.text_area(
    "Paste the Job Description",
    height=250
)

if st.button("🚀 Analyze Resume"):

    if uploaded_file is None:
        st.warning("Please upload a resume PDF.")

    elif not job_description.strip():
        st.warning("Please enter a job description.")

    else:
        resume_text = extract_resume_text(uploaded_file)

        score, matched, missing = analyze_resume(
            resume_text,
            job_description
        )

        save_analysis(
            uploaded_file.name,
            "Job Analysis",
            score,
            matched,
            missing
        )

        st.divider()

        st.metric(
            "Resume Match Score",
            f"{score:.2f}%"
        )

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("✅ Matched Skills")

            for skill in matched:
                st.write(f"✓ {skill}")

        with col2:
            st.subheader("⚠️ Missing Skills")

            for skill in missing:
                st.write(f"✗ {skill}")

        st.success("Analysis saved to database!")

        st.divider()

st.subheader("📊 Analysis History")

conn = sqlite3.connect("career_copilot.db")

history = conn.execute("""
    SELECT
        job_title,
        match_score,
        created_at
    FROM analyses
    ORDER BY id DESC
    LIMIT 10
""").fetchall()

conn.close()

if history:
    for job_title, score, created_at in history:
        st.write(
            f"**{job_title}** — "
            f"{score:.2f}% — {created_at}"
        )
else:
    st.info("No previous analyses yet.")