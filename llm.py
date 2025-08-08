from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
)

class LLM:
    ROLE_SYSTEM = "system"
    ROLE_USER = "user"
    ROLE_ASSISTANT = "assistant"

    def __init__(self, model, temperature=0.7):
        self.model = model
        self.temperature = temperature
        self.messages = []

    def add_message(self, role, content):
        self.messages.append({"role": role, "content": content})

    def generate(self):
        response = client.chat.completions.create(
            model=self.model,
            temperature=self.temperature,
            messages=self.messages
        )
        return response.choices[0].message.content

    def generate_structured(self, schema):
        response = client.beta.chat.completions.parse(
            model=self.model,
            temperature=self.temperature,
            messages=self.messages,
            response_format=schema
        )
        return response.choices[0].message.parsed
