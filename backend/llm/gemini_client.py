import google.generativeai as genai
from config import GEMINI_API_KEY, MODEL_NAME

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel(MODEL_NAME)

def generate_response(
    user_message: str,
    memory: str = "",
    context: str = ""
) -> str:
    prompt = f"""
You are a gym customer support chatbot.

Conversation so far:
{memory}

Gym knowledge:
{context}

Rules:
- Answer naturally and briefly
- Use gym knowledge when relevant
- If unsure, say "Please ask gym staff for confirmation."

User: {user_message}
Assistant:
"""
    response = model.generate_content(prompt)
    return response.text.strip()
