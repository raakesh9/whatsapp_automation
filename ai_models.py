import os
from abc import ABC, abstractmethod
from typing import Optional

from openai import OpenAI


class BaseAIModel(ABC):
    @abstractmethod
    def get_response(self, prompt: str) -> str:
        pass


def _resolve_api_key(candidate: Optional[str], env_var: str) -> str:
    """
    Return an explicit API key or fall back to the named environment variable.
    """
    key = candidate or os.getenv(env_var)
    if not key:
        raise RuntimeError(f"Set the {env_var} environment variable or pass api_key explicitly.")
    return key


class OpenAIModel(BaseAIModel):
    def __init__(self, api_key: Optional[str] = None, model: str = "gpt-4o"):
        self.api_key = _resolve_api_key(api_key, "OPENAI_API_KEY")
        self.client = OpenAI(api_key=self.api_key)
        self.model = model

    def get_response(self, prompt: str) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content


class DeepSeekModel(BaseAIModel):
    def __init__(self, api_key: Optional[str] = None, model: str = "deepseek-chat"):
        resolved_api_key = _resolve_api_key(api_key, "DEEPSEEK_API_KEY")
        self.client = OpenAI(
            api_key=resolved_api_key,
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
