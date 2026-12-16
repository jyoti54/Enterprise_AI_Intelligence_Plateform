
from typing import Annotated

import structlog
from fastapi import APIRouter, Depends, HTTPException, status

from telecom_ai.api.schemas import ChatRequest, ChatResponse
from telecom_ai.llm.base import BaseLLM
from telecom_ai.llm.factory import get_llm

logger = structlog.get_logger()

router = APIRouter(prefix="/api/v1", tags=["AI Chat"])


def get_llm_dependency() -> BaseLLM:
    return get_llm()


LLMDependency = Annotated[BaseLLM, Depends(get_llm_dependency)]


@router.post(
    "/chat",
    response_model=ChatResponse,
    summary="Generate an AI response",
)
async def chat(
    request: ChatRequest,
    llm: LLMDependency,
) -> ChatResponse:
    try:
        response = await llm.generate(request.message)

        logger.info("chat_request_completed")

        return ChatResponse(
            response=response,
            model="Phi-4-mini-instruct",
        )

    except Exception:
        logger.exception("chat_request_failed")

        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="The AI model could not process your request.",
        ) from None
