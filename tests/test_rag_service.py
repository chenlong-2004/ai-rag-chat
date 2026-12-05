"""RAG 服务层测试：本地知识库加载与用例函数（离线，不调用真实 API）。"""
from app.services.rag_service import COMPANY_DOCUMENTS, ask_rag


def test_company_documents_loaded_from_local_file():
    assert len(COMPANY_DOCUMENTS) >= 4
    assert any("报销" in doc for doc in COMPANY_DOCUMENTS)


def test_ask_rag_returns_fallback_for_irrelevant_question():
    result = ask_rag("xyz")
    assert result["retrieved_context"] == ""
    assert "没有相关规定" in result["answer"]


def test_ask_rag_returns_fallback_for_out_of_scope_question():
    result = ask_rag("公司的老板是谁？")
    assert result["retrieved_context"] == ""
    assert "没有相关规定" in result["answer"]
