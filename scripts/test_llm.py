
import asyncio

from telecom_ai.llm.factory import get_llm


async def main() -> None:
    llm = get_llm()

    try:
        response = await llm.generate(
            "Explain Agentic AI in simple terms in three sentences."
        )

        print("\nModel response:\n")
        print(response)

    finally:
        await llm.close()


if __name__ == "__main__":
    asyncio.run(main())
