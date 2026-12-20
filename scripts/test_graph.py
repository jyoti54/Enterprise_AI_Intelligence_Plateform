
import asyncio

from telecom_ai.agents.graph import build_telecom_graph
from telecom_ai.agents.state import TelecomState


async def main() -> None:
    app = build_telecom_graph()

    initial_state: TelecomState = {
        "request": (
            "Why has customer churn increased in the North region? "
            "Analyze customer retention risk and network complaints."
        ),
        "region": None,
        "intent": "",
        "analysis_results": [],
        "evidence": [],
        "final_report": "",
        "status": "pending",
    }

    result = await app.ainvoke(initial_state)

    print("\nLangGraph Execution Result")
    print("--------------------------")
    print(f"Intent: {result['intent']}")
    print(f"Region: {result['region']}")
    print(f"Analysis: {result['analysis_results']}")
    print(f"Status: {result['status']}")


if __name__ == "__main__":
    asyncio.run(main())
