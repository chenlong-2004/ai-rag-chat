"""LLM 客户端封装：DeepSeek 调用的唯一入口。"""
import requests
from langchain_openai import ChatOpenAI

from app.core.config import Settings, get_settings
from app.exceptions import LLMServiceError


def get_llm(settings: Settings | None = None) -> ChatOpenAI:
    """工厂函数：返回配置好的 LangChain ChatOpenAI 实例（供 LCEL 链使用）。"""
    s = settings or get_settings()
    return ChatOpenAI(
        api_key=s.deepseek_api_key,
        base_url=s.deepseek_base_url,
        model=s.deepseek_model,
        temperature=s.deepseek_temperature,
    )


def chat_completion(
    messages: list[dict],
    temperature: float | None = None,
    settings: Settings | None = None,
) -> str:
    """直接请求 chat/completions 并返回回复文本；失败一律抛 LLMServiceError。"""
    s = settings or get_settings()
    payload = {
        "model": s.deepseek_model,
        "messages": messages,
        "temperature": s.deepseek_temperature if temperature is None else temperature,
    }
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {s.deepseek_api_key}",
    }
    try:
        response = requests.post(s.chat_completions_url, headers=headers, json=payload, timeout=60)
    except requests.RequestException as exc:
        raise LLMServiceError(f"调用大模型失败: {exc}") from exc

    if response.status_code != 200:
        raise LLMServiceError(f"大模型请求失败: {response.status_code}")

    try:
        return response.json()["choices"][0]["message"]["content"]
    except (KeyError, IndexError, ValueError) as exc:
        raise LLMServiceError(f"解析大模型响应失败: {exc}") from exc
