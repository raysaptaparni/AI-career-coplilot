import streamlit as st
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import sqlite3
import sys
import os

# Allow imports from project root
sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from src.database import create_database, save_analysis
from src.ai_recommendations import generate_recommendations


# Create database
create_database()


# -----------------------------
# Skill vocabulary
# -----------------------------

SKILL_VOCABULARY = [
    "python",
    "sql",
    "machine learning",
    "deep learning",
    "nlp",
    "natural language processing",
    "api",
    "api keys",
    "rest api",
    "scikit-learn",
    "pandas",
    "numpy",
    "streamlit",
    "tensorflow",
    "pytorch",
    "git",
    "github",
    "docker",
    "postgresql",
    "mongodb",
    "data science",
    "data analysis",
]


def extract_resume_text(uploaded_file):
    reader = PdfReader(uploaded_file)

    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text


def analyze_resume(resume, job_description):

    # -----------------------------
    # ML document similarity
    # -----------------------------

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    vectors = vectorizer.fit_transform(
        [resume, job_description]
    )

    score = cosine_similarity(
        vectors[0],
        vectors[1]
    )[0][0] * 100


    # -----------------------------
    # Skill extraction
    # -----------------------------

    resume_lower = resume.lower()
    job_lower = job_description.lower()

    matched = []
    missing = []

    for skill in SKILL_VOCABULARY:

        skill_lower = skill.lower()

        in_resume = skill_lower in resume_lower
        in_job = skill_lower in job_lower

        if in_resume and in_job:
            matched.append(skill)

        elif in_job and not in_resume:
            missing.append(skill)

    return score, matched, missing


# -----------------------------
# Streamlit UI
# -----------------------------

st.set_page_config(
    page_title="AI Career Copilot",
    page_icon="💼",
    layout="wide"
)

st.title("💼 AI Career Copilot")

st.subheader(
    "Resume–Job Matching & Skill Gap Analyzer"
)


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

        st.warning(
            "Please upload a resume PDF."
        )

    elif not job_description.strip():

        st.warning(
            "Please enter a job description."
        )

    else:

        # -----------------------------
        # Extract resume
        # -----------------------------

        resume_text = extract_resume_text(
            uploaded_file
        )


        # -----------------------------
        # NLP / ML analysis
        # -----------------------------

        score, matched, missing = analyze_resume(
            resume_text,
            job_description
        )


        # -----------------------------
        # Save to SQLite
        # -----------------------------

        save_analysis(
            uploaded_file.name,
            "Job Analysis",
            score,
            matched,
            missing
        )


        # -----------------------------
        # AI recommendations
        # -----------------------------

        recommendations = generate_recommendations(
            matched,
            missing,
            score
        )


        # -----------------------------
        # Display score
        # -----------------------------

        st.divider()

        st.metric(
            "Resume Match Score",
            f"{score:.2f}%"
        )


        # -----------------------------
        # Skills
        # -----------------------------

        col1, col2 = st.columns(2)


        with col1:

            st.subheader(
                "✅ Matched Skills"
            )

            if matched:

                for skill in matched:
                    st.write(
                        f"✓ {skill}"
                    )

            else:

                st.info(
                    "No matching skills detected."
                )


        with col2:

            st.subheader(
                "⚠️ Missing Skills"
            )

            if missing:

                for skill in missing:
                    st.write(
                        f"✗ {skill}"
                    )

            else:

                st.success(
                    "No obvious skill gaps detected!"
                )


        # -----------------------------
        # AI recommendations
        # -----------------------------

        st.divider()

        st.subheader(
            "🤖 AI Career Recommendations"
        )

        st.write(
            recommendations
        )


# -----------------------------
# Analysis history
# -----------------------------

st.divider()

st.subheader(
    "📊 Analysis History"
)


conn = sqlite3.connect(
    "career_copilot.db"
)


history = conn.execute(
    """
    SELECT
        job_title,
        match_score,
        created_at
    FROM analyses
    ORDER BY id DESC
    LIMIT 10
    """
).fetchall()


conn.close()


if history:

    for job_title, score, created_at in history:

        st.write(
            f"**{job_title}** — "
            f"{score:.2f}% — "
            f"{created_at}"
        )

else:

    st.info(
        "No previous analyses yet."
    )