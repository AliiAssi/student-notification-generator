from app.clients.gemini import Gemini

import json
import os
from dotenv import load_dotenv
load_dotenv()

class Notify:
    def __init__(self):
        self.name = "Notify"
        self.description = "This agent is responsible for sending notifications to users."
        self.version = "1.0.0"
        self.llm = Gemini(api_key=os.getenv("GENAI_API_KEY"))

    def query(self, prompt) -> json:
        """
        Process the notification prompt and return a formatted message.
        
        Args:
            prompt (str): The notification prompt to process.
        
        Returns:
            json: structured notification message.
        """
        if not prompt:
            raise ValueError("Prompt cannot be empty")
        
        return self.llm.get_response(prompt)