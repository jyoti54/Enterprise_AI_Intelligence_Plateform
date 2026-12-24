import asyncio

from telecom_ai.agents.graph import build_telecom_graph
from telecom_ai.agents.state import TelecomState


async def main() -> None:
    graph = build_telecom_graph()

    initial_state: TelecomState = {
        "request": "Analyze customer churn risk across the dataset.",
        "region": None,
        "intent": "unknown",
        "analysis_results": [],
        "evidence": [],
        "final_report": "",
        "status": "pending",
    }

    result = await graph.ainvoke(initial_state)

    print("\n========== GRAPH RESULT ==========")
    print(f"Intent: {result['intent']}")
    print(f"Region: {result['region']}")
    print(f"Status: {result['status']}")

    print("\n========== ANALYSIS RESULTS ==========")
    for item in result["analysis_results"]:
        print(f"- {item}")

    print("\n========== EVIDENCE ==========")
    for item in result["evidence"]:
        print(f"- {item}")


if __name__ == "__main__":
    asyncio.run(main())