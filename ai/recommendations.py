import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv(override=True)


def generate_recommendations(audit_results):
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        return "Groq API key not found. Check your .env file."

    client = Groq(api_key=api_key)

    audit_data = {
        "website": audit_results["website"],
        "overall_score": audit_results["overall_seo_score"],
        "pages_crawled": audit_results["pages_crawled"],
        "page_results": audit_results["page_results"]
    }

    prompt = f"""
    You are an experienced SEO consultant.

    Analyze these website SEO audit results:

    {json.dumps(audit_data, indent=2)}

    Create a practical SEO action plan for the next 7 days.

    Requirements:
    1. Identify the most important SEO problems.
    2. Prioritize actions as High, Medium, or Low.
    3. Explain why each action matters.
    4. Give clear steps to fix each problem.
    5. Do not invent problems that are not in the audit.
    6. If information is missing, mention that clearly.
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content