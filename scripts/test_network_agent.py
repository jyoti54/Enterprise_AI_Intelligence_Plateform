import asyncio

from telecom_ai.agents.network import network_analysis_node
from telecom_ai.agents.state import TelecomState


async def main() -> None:
    initial_state: TelecomState = {
        "request": "Analyze network performance across all regions.",
        "region": None,
        "intent": "network_analysis",
        "analysis_results": [],
        "evidence": [],
        "final_report": "",
        "status": "pending",
    }

    result = await network_analysis_node(initial_state)

    print("\n========== NETWORK ANALYSIS RESULTS ==========")

    for item in result["analysis_results"]:
        print(f"- {item}")

    print("\n========== EVIDENCE ==========")

    for item in result["evidence"]:
        print(f"- {item}")

    print("\n========== AGENT STATUS ==========")
    print(result["status"])


if __name__ == "__main__":
    asyncio.run(main())