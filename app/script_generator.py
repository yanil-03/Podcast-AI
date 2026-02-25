from google import genai
from .secret_config import key_api

client = genai.Client(api_key=key_api)


def generate_script(topic: str, language: str = "en") -> str:

    language_map = {
        "en": "English",
        "hi": "Hindi",
        "es": "Spanish",
        "fr": "French"
    }

    selected_language = language_map.get(language, "English")

    prompt = f"""
    You are a professional podcast host.

    Write a 3–4 minute podcast narration in {selected_language}
    about: {topic}

    Rules:
    - Natural spoken tone
    - No timestamps
    - No headings
    - No bullet points
    - No markdown
    - No character names
    - Sound like one real human speaking

    Start directly with narration.
    """

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=prompt
    )

    return response.text.strip()