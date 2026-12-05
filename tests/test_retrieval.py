"""检索器单元测试：文件加载、字符计分与关键词两种算法。"""
import pytest

from app.core.retrieval import load_documents, retrieve_best_match, retrieve_by_keywords
from app.exceptions import RetrievalError

DOCS = [
    "公司的年假规定：员工入职满一年后，每年享有 5 天带薪年假。",
    "公司的报销规定：单次出差餐费补贴上限为 100 元，需保留发票。",
    "公司的打卡规定：每天上午 9 点前打卡，迟到超过 3 次扣除当月全勤奖。",
]


def test_retrieve_best_match_hits_annual_leave():
    assert "年假" in retrieve_best_match("公司年假有几天？", DOCS)


def test_retrieve_best_match_returns_empty_for_no_overlap():
    assert retrieve_best_match("xyz", DOCS) == ""


def test_retrieve_best_match_below_threshold_returns_empty():
    assert retrieve_best_match("老板是谁", DOCS) == ""


def test_retrieve_best_match_ignores_chars_in_all_docs():
    assert retrieve_best_match("公司的老板是谁", DOCS) == ""


def test_retrieve_by_keywords_concatenates_matches():
    result = retrieve_by_keywords("报销", DOCS)
    assert "报销" in result
    assert "年假" not in result


def test_retrieve_by_keywords_empty_for_no_match():
    assert retrieve_by_keywords("xyz", DOCS) == ""


def test_retrieve_by_keywords_ignores_chars_in_all_docs():
    assert retrieve_by_keywords("公司的老板是谁", DOCS) == ""


def test_load_documents_reads_file(tmp_path):
    file = tmp_path / "rules.txt"
    file.write_text("第一条\n\n第二条\n", encoding="utf-8")
    assert load_documents(file) == ["第一条", "第二条"]


def test_load_documents_missing_file_raises(tmp_path):
    with pytest.raises(RetrievalError):
        load_documents(tmp_path / "nope.txt")


def test_load_documents_empty_file_raises(tmp_path):
    file = tmp_path / "empty.txt"
    file.write_text("\n  \n", encoding="utf-8")
    with pytest.raises(RetrievalError):
        load_documents(file)
