# 💼 AI Career Copilot

I built **AI Career Copilot** around a problem I kept coming back to while working on resumes: *how do you quickly figure out whether your resume actually matches a job description?*

The app lets you upload a resume and paste a job description. It then calculates a match score, shows which skills overlap, points out missing skills, and keeps a history of previous analyses.

I also added an OpenAI API layer to turn that analysis into more practical career recommendations.

## What it does

 📄 Reads text from PDF resumes
 🧠 Uses **TF-IDF + cosine similarity** to compare resumes with job descriptions
 🎯 Finds matched and missing skills
 📊 Calculates a resume match score
 🤖 Generates career recommendations through the OpenAI API
 🗄️ Saves analysis history with SQLite
 🌐 Runs through a simple Streamlit interface

## How it works

```text
Resume + Job Description
          ↓
    Extract Resume Text
          ↓
       TF-IDF
          ↓
  Cosine Similarity
          ↓
      Match Score
          ↓
    Skill Gap Analysis
          ↓
  AI Recommendations
```

The actual matching happens locally using the ML pipeline. The OpenAI API is used on top of those results to provide additional recommendations.

## Tech Stack

* **Python**
* **Scikit-learn** — TF-IDF and cosine similarity
* **PyPDF** — PDF text extraction
* **Streamlit** — application interface
* **SQLite** — analysis history
* **OpenAI API** — career recommendations
* **Git & GitHub**

## Run it locally

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI-Career-Copilot
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

On Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root and add your API key:

```text
OPENAI_API_KEY=your_api_key_here
```

Then start the app:

```bash
streamlit run app/app.py
```

## A small note about the API

The OpenAI API is an optional recommendation layer. The core resume matching and skill-gap analysis don't depend on it, so the application can still perform its main job if the API is unavailable.

The API key is kept in `.env` and excluded from Git using `.gitignore`.
