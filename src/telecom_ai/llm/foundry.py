
from openai import AsyncOpenAI

from telecom_ai.core.config import settings
from telecom_ai.llm.base import BaseLLM


class FoundryLLM(BaseLLM):

    def __init__(self) -> None:
        self.client = AsyncOpenAI(
            base_url=settings.foundry_endpoint,
            api_key=settings.foundry_api_key.get_secret_value(),
            timeout=30.0,
            max_retries=2,
        )

        self.deployment = settings.foundry_deployment

    async def generate(self, prompt: str) -> str:
        response = await self.client.chat.completions.create(
            model=self.deployment,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
        )

        content = response.choices[0].message.content

        if not content:
            raise RuntimeError("The model returned an empty response.")

        return content

    async def close(self) -> None:
        await self.client.close()
