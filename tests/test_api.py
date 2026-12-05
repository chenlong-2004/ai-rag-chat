"""API 层测试：离线验证路由与全局异常处理（不调用真实 API）。"""
from fastapi.testclient import TestClient

from app.core.rag import RagEngine
from app.exceptions import LLMServiceError
from app.main import app

client = TestClient(app, raise_server_exceptions=False)


def test_ask_rag_fallback():
    response = client.post("/ask_rag", json={"question": "xyz"})
    assert response.status_code == 200
    assert response.json()["status"] == "success"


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
