from abc import ABC, abstractmethod
from openai import OpenAI


class BaseAIModel(ABC):
    @abstractmethod
    def get_response(self, prompt: str) -> str:
        pass


class OpenAIModel(BaseAIModel):
    def __init__(self, api_key: str = "", model: str = "gpt-4o"):
        if not api_key:
            self.api_key="chat_gpt_api_ky"
        self.client = OpenAI(api_key=self.api_key)
        self.model = model

    def get_response(self, prompt: str) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content


class DeepSeekModel(BaseAIModel):
    def __init__(self, api_key: str, model: str = "deepseek-chat"):
        self.client = OpenAI(
            api_key=api_key,
            base_url="https://api.deepseek.com",
        )
        self.model = model

    def get_response(self, prompt: str) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt},
            ],
            stream=False,
        )
        return response.choices[0].message.content
