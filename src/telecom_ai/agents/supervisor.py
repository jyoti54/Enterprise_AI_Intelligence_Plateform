
from typing import Any

import structlog
from langchain_openai import ChatOpenAI

from telecom_ai.agents.prompts import SUPERVISOR_SYSTEM_PROMPT
from telecom_ai.agents.schemas import SupervisorDecision
from telecom_ai.agents.state import TelecomState
from telecom_ai.core.config import settings

logger = structlog.get_logger()


def get_supervisor_model() -> ChatOpenAI:
    return ChatOpenAI(
        model=settings.foundry_deployment,
        base_url=settings.foundry_endpoint,
        api_key=settings.foundry_api_key,
        temperature=0,
        timeout=30,
        max_retries=2,
    )


async def supervisor_node(state: TelecomState) -> dict[str, Any]:
    model = get_supervisor_model()

    response = await model.ainvoke(
    [
        {
            "role": "user",
            "content": (
                f"{SUPERVISOR_SYSTEM_PROMPT}\n\n"
                "IMPORTANT: You are a classification engine, "
                "not a telecom analyst.\n"
                "Do not answer or analyze the business question.\n"
                "Return ONLY one valid JSON object with the "
                "required fields. No explanations outside JSON.\n\n"
                f"BUSINESS REQUEST:\n{state['request']}"
            ),
        }
    ],
    config={"tags": ["supervisor-agent"]},
)

    if not isinstance(response.content, str):
        raise TypeError("Supervisor returned a non-text response.")

    content = response.content.strip()

    # Handle JSON wrapped in Markdown code fences.
    if content.startswith("```"):
        content = content.removeprefix("```json").removeprefix("```")
        content = content.removesuffix("```").strip()

    try:
        decision = SupervisorDecision.model_validate_json(content)
    except Exception as exc:
        logger.error(
            "supervisor_invalid_response",
            response=content,
            error=str(exc),
        )
        raise ValueError("Supervisor returned invalid JSON.") from exc

    logger.info(
        "supervisor_decision",
        intent=decision.intent,
        region=decision.region,
    )

    return {
        "intent": decision.intent,
        "region": decision.region,
        "status": "in_progress",
    }
