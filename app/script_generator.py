# from google import genai
# from .secret_config import key_api

# client = genai.Client(api_key=key_api)

# def generate_script(topic: str) -> str:

#     prompt = f"""
#     You are a professional podcast host with a warm, confident, and engaging voice.

#     Write a 3–4 minute podcast narration about: {topic}

#     Important Instructions:

#     - Write like a real human speaking naturally.
#     - No character names.
#     - No timestamps.
#     - No headings.
#     - No bullet points.
#     - No stage directions.
#     - No formatting symbols.
#     - No markdown.
#     - No explanations about structure.
#     - No scripted dialogue format.
#     - Write as if you are recording this in one take, speaking directly to one listener.

#     Make it sound like someone talking casually but intelligently to a listener.

#     Use:
#     - Short and medium-length spoken sentences.
#     - Natural transitions.
#     - Occasional rhetorical questions.
#     - Light humor where appropriate.
#     - Contractions like "it's", "you're", "we're".
#     - Simple but smart language.
#     - Smooth storytelling flow.

#     Avoid:
#     - Overly technical jargon.
#     - Robotic tone.
#     - Repetitive phrasing.
#     - Dramatic exaggeration.
#     - Lists.

#     The result should feel like a real podcast episode that could be recorded directly without editing.

#     Start directly with the narration.
#     """


#     response = client.models.generate_content(
#         model="gemini-3-flash-preview",
#         contents=prompt
#     )

#     return response.text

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