"""RAG 引擎编排：检索 → 组装 Prompt → 生成回答。"""
from langchain_core.output_parsers import StrOutputParser

from app.core.llm import get_llm
from app.core.prompts import FALLBACK_ANSWER, get_rag_chat_prompt
from app.core.retrieval import retrieve_best_match, retrieve_by_keywords
from app.exceptions import AppError, LLMServiceError


class RagEngine:
    """企业客服 RAG 引擎：持有知识库文档，负责检索与生成。"""

    def __init__(self, documents: list[str]):
        self.documents = documents
        self._chain = None

    @property
    def chain(self):
        """懒加载 LCEL 链：首次调用时才构建，便于测试且避免构造时校验密钥。"""
        if self._chain is None:
            self._chain = get_rag_chat_prompt() | get_llm() | StrOutputParser()
        return self._chain

    def retrieve(self, query: str, mode: str = "chars") -> str:
        """mode="chars" 字符计分；mode="keywords" 关键词拼接。"""
        if mode == "keywords":
            return retrieve_by_keywords(query, self.documents)
        return retrieve_best_match(query, self.documents)

    def answer(self, question: str, mode: str = "chars") -> dict:
        """执行完整 RAG 流程，返回 {retrieved_context, answer}。"""
        context = self.retrieve(question, mode).strip()
        if not context:
            return {"retrieved_context": "", "answer": FALLBACK_ANSWER}
        try:
            answer = self.chain.invoke({"context": context, "question": question})
        except AppError:
            raise
        except Exception as exc:
            raise LLMServiceError(f"大模型调用失败: {exc}") from exc
        return {"retrieved_context": context.strip(), "answer": answer}
