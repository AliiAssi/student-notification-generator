from google import genai
from app.settings.gemini_config import GeminiConfig

class Gemini:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.client = genai.Client(api_key=api_key)

    def get_response(self, prompt: str) -> dict:  
        response = self.client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[prompt.strip()],
            config=GeminiConfig().get_generation_config()
        )
        return response.parsed