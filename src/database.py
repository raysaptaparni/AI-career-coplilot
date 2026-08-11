import sqlite3
from datetime import datetime

DB_NAME = "career_copilot.db"


def create_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS analyses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            resume_name TEXT,
            job_title TEXT,
            match_score REAL,
            matched_skills TEXT,
            missing_skills TEXT,
            created_at TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_analysis(
    resume_name,
    job_title,
    match_score,
    matched_skills,
    missing_skills
):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO analyses (
            resume_name,
            job_title,
            match_score,
            matched_skills,
            missing_skills,
            created_at
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        resume_name,
        job_title,
        match_score,
        ", ".join(matched_skills),
        ", ".join(missing_skills),
        datetime.now().isoformat()
    ))

    conn.commit()
    conn.close()