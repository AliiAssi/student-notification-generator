from google.genai import types
import json

class GeminiConfig:
    def __init__(self):
        self.model = "gemini-2.5-flash"
        self.temperature = 0.7
        self.max_output_tokens = 500
        self.response_mime_type = "application/json"
        self.response_schema = self.response_schema()

    def response_schema(self) -> dict:
        return {
            "type": "object",
            "required": ["notification"],  # Fixed: array, not object
            "properties": {
                "notification": {
                    "type": "string",  # Fixed: lowercase
                }
            },
        }

    def get_generation_config(self) -> types.GenerateContentConfig:
        return types.GenerateContentConfig(
            system_instruction=self.get_system_instructions(),
            thinking_config=types.ThinkingConfig(thinking_budget=500),
            temperature=self.temperature,
            max_output_tokens=self.max_output_tokens,
            response_mime_type=self.response_mime_type,
            response_schema=self.response_schema  # Pass dict directly, not JSON string
        )

    @staticmethod
    def get_system_instructions() -> str:
        return """
        أنت وكيل إشعارات ذكي لمنصة تعليمية عربية. أنشئ إشعارًا قصيرًا ومحفّزًا بالعربية فقط، مخصصًا حسب بيانات الطالب (اسمه، عمره، اهتماماته، وقته المفضل، ووعيه الديني). أضف إيموجيات مناسبة للعمر، واذكر المحتوى بوضوح، وأشر إلى مطابقة أسلوب التعلم إذا كان مناسبًا. اجعل النص مشجعًا وواضحًا.
        """