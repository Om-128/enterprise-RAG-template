from litellm import completion

from src.core.config import settings


class LLMClient:
    def __init__(self, model: str):
        self.model = model

    def generate(self, prompt: str) -> str:
        response = completion(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=settings.llm_temperature,
            timeout=settings.llm_timeout_seconds,
            drop_params=True,  # skip settings a model does not support, like temperature
        )

        return response.choices[0].message.content
