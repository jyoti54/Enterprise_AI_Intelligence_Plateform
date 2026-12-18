
import asyncio

from telecom_ai.agents.state import TelecomState
from telecom_ai.agents.supervisor import supervisor_node


async def main() -> None:
    state: TelecomState = {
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

    result = await supervisor_node(state)

    print("\nSupervisor Agent Result")
    print("-----------------------")
    print(f"Intent: {result['intent']}")
    print(f"Region: {result['region']}")
    print(f"Status: {result['status']}")


if __name__ == "__main__":
    asyncio.run(main())
