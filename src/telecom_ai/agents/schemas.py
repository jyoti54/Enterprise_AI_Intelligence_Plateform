
from typing import Literal

from pydantic import BaseModel, Field


class SupervisorDecision(BaseModel):
    intent: Literal[
        "churn_analysis",
        "network_analysis",
        "policy_search",
        "comprehensive_analysis",
        "unknown",
    ] = Field(description="Identified business intent")

    region: str | None = Field(
        default=None,
        description="Telecom region mentioned in the request",
    )

    reasoning: str = Field(
        description="Brief explanation for the selected intent"
    )
