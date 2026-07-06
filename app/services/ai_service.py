from openai import OpenAI
from app.config import settings


class AIService:

    def __init__(self):

        self.client = OpenAI(
            api_key=settings.GROK_API_KEY,
            base_url="https://api.groq.com/openai/v1"
        )

    def chat(self, prompt: str):

        response = self.client.chat.completions.create(

            model="llama-3.3-70b-versatile",

            messages=[
                {
                    "role": "system",
                    "content": """
You are Ride AI Assistant.

Your job is:

1. Understand user ride requests.

2. Extract pickup.

3. Extract destination.

4. Detect travel priority.

Return natural response.
"""
                },

                {
                    "role": "user",
                    "content": prompt
                }

            ],

            temperature=0.5,
            max_tokens=500

        )

        return response.choices[0].message.content


ai_service = AIService()