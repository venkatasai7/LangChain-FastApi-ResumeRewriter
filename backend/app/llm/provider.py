from app.llm.openai_provider import OpenAIProvider

class LLMRouter:
    def __init__(self):
        # later you can switch this with config/env variable
        self.provider = OpenAIProvider()

    def generate(self, prompt: str) -> str:
        return self.provider.generate(prompt)