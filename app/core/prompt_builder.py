class PromptBuilder:

    @staticmethod
    def ride_prompt(user_message: str):

        return f"""
You are an intelligent Ride Assistant AI.
The user might speak in English, Hindi, Hinglish (Hindi written in English), or broken/informal language (e.g., "mujhe sector 67 se airport jana hai saste me" or "bro drop me from cp to noida fast").
Your job is to understand their intent perfectly regardless of the language or grammar used.

Translate their intended locations into formal English location names for mapping, and extract their preferences.

Return ONLY a valid JSON object (no markdown formatting, no extra text).

Format:
{{
    "pickup": "Extracted pickup location (formalized/translated to English)",
    "destination": "Extracted destination location (formalized/translated to English)",
    "priority": "cheap" | "fast" | "comfort",
    "ride_type": "car" | "bike" | "auto",
    "travel_time": ""
}}

User Message:
{user_message}
"""