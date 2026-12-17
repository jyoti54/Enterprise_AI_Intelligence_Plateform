
import operator
from typing import Annotated, Literal, TypedDict


class TelecomState(TypedDict):
    # Original business request
    request: str

    # Extracted business context
    region: str | None
    intent: str

    # Accumulated agent outputs
    analysis_results: Annotated[list[str], operator.add]
    evidence: Annotated[list[str], operator.add]

    # Final workflow output
    final_report: str

    # Workflow execution status
    status: Literal[
        "pending",
        "in_progress",
        "completed",
        "failed",
        "awaiting_approval",
    ]
