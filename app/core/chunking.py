"""文本切分：LangChain 标准切分，供 RAG 引擎与演示脚本使用。"""
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_text(text: str, chunk_size: int = 50, chunk_overlap: int = 10) -> list[Document]:
    """用 RecursiveCharacterTextSplitter 把长文本切成 Document 片段。"""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n"],
    )
    return splitter.create_documents([text])
