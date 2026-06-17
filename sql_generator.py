import google.generativeai as genai
from src.prompts import create_prompt

genai.configure(
    api_key="YOUR_GEMINI_API_KEY"
)

model = genai.GenerativeModel(
    "gemini-1.5-flash"
)

def generate_sql(query, database):

    prompt = create_prompt(
        query,
        database
    )

    response = model.generate_content(
        prompt
    )

    return response.text