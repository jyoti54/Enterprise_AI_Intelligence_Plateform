
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(
        min_length=1,
        max_length=5000,
        description="User message sent to the AI model",
    )


class ChatResponse(BaseModel):
    response: str
    model: str
