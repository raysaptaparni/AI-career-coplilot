import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")


def generate_recommendations(matched_skills, missing_skills, match_score):

    if not api_key:
        return "AI recommendations unavailable: API key not configured."

    try:
        client = OpenAI(api_key=api_key)

        prompt = f"""
You are a professional career coach.

Resume match score: {match_score:.2f}%

Matched skills:
{", ".join(matched_skills)}

Missing skills:
{", ".join(missing_skills)}

Give concise recommendations:
1. Top skills to improve
2. Resume improvements
3. A short action plan

Keep the response under 200 words.
"""

        response = client.responses.create(
            model="gpt-5-mini",
            input=prompt
        )

        return response.output_text

    except Exception as e:
        return (
            "AI recommendations are temporarily unavailable. "
            "The resume analysis and skill-gap analysis are still working."
        )