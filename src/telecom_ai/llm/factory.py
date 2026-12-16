
from functools import lru_cache

from telecom_ai.llm.base import BaseLLM
from telecom_ai.llm.foundry import FoundryLLM


@lru_cache
def get_llm() -> BaseLLM:
    return FoundryLLM()
