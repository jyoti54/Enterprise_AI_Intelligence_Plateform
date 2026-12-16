
from unittest.mock import AsyncMock

from fastapi.testclient import TestClient

from telecom_ai.api.main import app
from telecom_ai.api.routes import get_llm_dependency

client = TestClient(app)


def test_chat_success():
    mock_llm = AsyncMock()
    mock_llm.generate.return_value = "Agentic AI helps reduce telecom churn."

    app.dependency_overrides[get_llm_dependency] = lambda: mock_llm

    try:
        response = client.post(
            "/api/v1/chat",
            json={
                "message": "How can AI reduce telecom churn?"
            },
        )

        assert response.status_code == 200
        assert response.json()["response"] == (
            "Agentic AI helps reduce telecom churn."
        )
        assert response.json()["model"] == "Phi-4-mini-instruct"

        mock_llm.generate.assert_awaited_once_with(
            "How can AI reduce telecom churn?"
        )

    finally:
        app.dependency_overrides.clear()


def test_chat_empty_message():
    response = client.post(
        "/api/v1/chat",
        json={"message": ""},
    )

    assert response.status_code == 422


def test_chat_llm_failure():
    mock_llm = AsyncMock()
    mock_llm.generate.side_effect = RuntimeError("Simulated model failure")

    app.dependency_overrides[get_llm_dependency] = lambda: mock_llm

    try:
        response = client.post(
            "/api/v1/chat",
            json={"message": "Test model failure"},
        )

        assert response.status_code == 502
        assert response.json()["detail"] == (
            "The AI model could not process your request."
        )

    finally:
        app.dependency_overrides.clear()
