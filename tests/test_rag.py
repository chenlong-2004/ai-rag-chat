"""RagEngine 测试：兜底、检索模式、语义异常翻译（不调用真实 API）。"""
from unittest.mock import MagicMock

import pytest

from app.core.rag import RagEngine
from app.exceptions import LLMServiceError

DOCS = [
    "公司的年假规定：员工入职满一年后，每年享有 5 天带薪年假。",
    "公司的报销规定：单次出差餐费补贴上限为 100 元，需保留发票。",
]


def test_answer_returns_fallback_without_calling_llm():
    engine = RagEngine(DOCS)
    engine._chain = MagicMock()
    result = engine.answer("xyz")
    assert result["answer"] == "抱歉，公司的资料库中没有相关规定。"
    engine._chain.invoke.assert_not_called()


def test_answer_uses_fake_chain():
    engine = RagEngine(DOCS)
    fake_chain = MagicMock()
    fake_chain.invoke.return_value = "测试回答"
    engine._chain = fake_chain
    result = engine.answer("年假有几天？")
    assert result["answer"] == "测试回答"
    args, _ = fake_chain.invoke.call_args
    assert args[0]["question"] == "年假有几天？"
    assert "年假" in args[0]["context"]


def test_answer_wraps_unexpected_error_as_llm_service_error():
    engine = RagEngine(DOCS)
    fake_chain = MagicMock()
    fake_chain.invoke.side_effect = RuntimeError("boom")
    engine._chain = fake_chain
    with pytest.raises(LLMServiceError):
        engine.answer("年假有几天？")


def test_retrieve_modes():
    engine = RagEngine(DOCS)
    assert "年假" in engine.retrieve("年假", mode="chars")
    assert engine.retrieve("xyz", mode="keywords") == ""
