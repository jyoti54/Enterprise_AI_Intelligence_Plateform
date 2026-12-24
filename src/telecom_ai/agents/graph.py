
from typing import Any, Literal

import structlog
from langgraph.graph import END, START, StateGraph

from telecom_ai.agents.churn import churn_analysis_node
from telecom_ai.agents.state import TelecomState
from telecom_ai.agents.supervisor import supervisor_node

logger = structlog.get_logger()


def route_by_intent(
    state: TelecomState,
) -> Literal[
    "churn_analysis",
    "network_analysis",
    "policy_search", 
    "comprehensive_analysis",
    "unknown",
]:
    intent = state["intent"]

    routes = {
        "churn_analysis": "churn_analysis",
        "network_analysis": "network_analysis",
        "policy_search": "policy_search",
        "comprehensive_analysis": "comprehensive_analysis",
        "unknown": "unknown",
    }

    destination = routes.get(intent, "unknown")

    logger.info(
        "workflow_routing",
        intent=intent,
        destination=destination,
    )

    return destination  # type: ignore[return-value]


async def workflow_placeholder_node(
    state: TelecomState,
) -> dict[str, Any]:
    """Temporary node used to verify conditional routing."""

    intent = state["intent"]

    logger.info(
        "workflow_placeholder_executed",
        intent=intent,
    )

    return {
        "analysis_results": [
            f"Successfully routed request to: {intent}"
        ],
        "status": "in_progress",
    }


def build_telecom_graph():
    workflow = StateGraph(TelecomState)

    # Register nodes.
    workflow.add_node("supervisor", supervisor_node)

    workflow.add_node(
        "churn_analysis",
        churn_analysis_node,
    )

    workflow.add_node(
        "network_analysis",
        workflow_placeholder_node,
    )

    workflow.add_node(
        "policy_search",
        workflow_placeholder_node,
    )

    workflow.add_node(
        "comprehensive_analysis",
        workflow_placeholder_node,
    )

    workflow.add_node(
        "unknown",
        workflow_placeholder_node,
    )

    # Define workflow connections.
    workflow.add_edge(START, "supervisor")

    # Route requests based on supervisor classification.
    workflow.add_conditional_edges(
        "supervisor",
        route_by_intent,
        {
            "churn_analysis": "churn_analysis",
            "network_analysis": "network_analysis",
            "policy_search": "policy_search",
            "comprehensive_analysis": "comprehensive_analysis",
            "unknown": "unknown",
        },
    )

    # End after the selected workflow node.
    workflow.add_edge("churn_analysis", END)
    workflow.add_edge("network_analysis", END)
    workflow.add_edge("policy_search", END)
    workflow.add_edge("comprehensive_analysis", END)
    workflow.add_edge("unknown", END)

    return workflow.compile()
