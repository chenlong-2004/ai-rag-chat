"""API 层测试：离线验证路由与全局异常处理（不调用真实 API）。"""
from fastapi.testclient import TestClient

from app.core.prompts import FALLBACK_ANSWER
from app.core.rag import RagEngine
from app.exceptions import LLMServiceError
from app.main import app

client = TestClient(app, raise_server_exceptions=False)


def test_ask_rag_fallback():
    response = client.post("/ask_rag", json={"question": "xyz"})
    assert response.status_code == 200
    assert response.json()["status"] == "success"


def test_ask_returns_retrieved_context(monkeypatch):
    def fake_chat_completion(messages, temperature, settings=None):
        return "根据公司报销规定，出差住宿费上限为400元。"

    monkeypatch.setattr("app.services.chat_service.chat_completion", fake_chat_completion)
    response = client.post("/ask", json={"question": "出差住宿报销多少钱"})
    assert response.status_code == 200
    data = response.json()
    assert "报销" in data["retrieved_context"]
    assert data["answer"] == "根据公司报销规定，出差住宿费上限为400元。"


def test_ask_out_of_scope_fallback_without_llm(monkeypatch):
    def boom(*args, **kwargs):
        raise AssertionError("未命中时不应调用大模型")

    monkeypatch.setattr("app.services.chat_service.chat_completion", boom)
    response = client.post("/ask", json={"question": "公司的老板是谁"})
    assert response.status_code == 200
    data = response.json()
    assert data["retrieved_context"] == ""
    assert data["answer"] == FALLBACK_ANSWER


def test_validation_error_unified():
    response = client.post("/ask_rag", json={})
    assert response.status_code == 422
    assert response.json()["code"] == "INVALID_REQUEST"


def test_business_error_unified(monkeypatch):
    def boom(self, question, mode="chars"):
        raise LLMServiceError("大模型请求失败: 502")

    monkeypatch.setattr(RagEngine, "answer", boom)
    response = client.post("/ask_rag", json={"question": "年假"})
    assert response.status_code == 502
    assert response.json()["code"] == "LLM_SERVICE_ERROR"
