# 企业智能客服 RAG（FastAPI + LangChain + DeepSeek）

基于 DeepSeek 大模型与 LangChain 的企业智能客服问答系统，支持 RAG（检索增强生成）。
同时是 FastAPI + LangChain + RAG 的分层架构教学项目。

## 架构

```text
HTTP 请求
   │
   ▼
app/api/routes       ① API 层：参数校验、依赖注入、返回响应
   │
   ▼
app/services         ② 业务层：编排 core 完成用例
   │
   ▼
app/core             ③ 引擎层：LLM 客户端、检索、切分、RAG 编排（零 HTTP 依赖）
   │
   ▼
DeepSeek API

异常统一出口：core 抛语义异常（AppError 子类）→ main.py 全局处理器 → 统一 JSON
```

依赖方向自上而下，**禁止反向 import**（core 永远不知道 HTTP 的存在）。

## 目录结构

```text
app/
├── main.py               # 入口：应用装配、路由注册、全局异常处理
├── exceptions.py         # 自定义异常层级 + 错误码
├── api/                  # ① API 层
│   ├── routes/           #   chat.py → POST /ask
│   │                     #   rag.py  → POST /ask_rag、/ask_rag_langchain
│   ├── schemas.py        #   Pydantic 请求/响应模型
│   └── deps.py           #   Depends 依赖装配点
├── core/                 # ② 核心引擎层（可独立测试）
│   ├── config.py         #   pydantic-settings 配置中心
│   ├── llm.py            #   DeepSeek 调用唯一入口（失败抛 LLMServiceError）
│   ├── prompts.py        #   Prompt 集中管理
│   ├── chunking.py       #   LangChain 文本切分
│   ├── retrieval.py      #   检索器（字符计分 / 关键词）
│   └── rag.py            #   RagEngine：检索 → Prompt → 生成
├── services/             # ③ 业务服务层
│   ├── chat_service.py   #   基础问答用例
│   └── rag_service.py    #   企业知识库数据 + 引擎单例
└── utils/
    └── logger.py         #   统一日志

data/
└── company_rules.txt     # 本地知识库（每行一条规定，可自行扩充）

scripts/                  # 演示脚本（教学/调试）
tests/                    # pytest 测试（离线，不消耗 API 额度）
```

## 快速开始

### 1. 安装依赖

```bash
python -m venv .venv
.venv\Scripts\activate      # Windows（PowerShell: .venv\Scripts\Activate.ps1）
pip install -r requirements.txt
```

### 2. 配置密钥

```bash
cp .env.example .env        # 然后编辑 .env，填入真实的 DEEPSEEK_API_KEY
```

`.env` 已被 .gitignore 忽略，不会提交到仓库。

知识库文档位于 `data/company_rules.txt`（每行一条规定），服务启动时自动加载，可自行编辑增删；文件缺失或为空时启动会直接报错。

### 3. 启动服务

```bash
uvicorn app.main:app --reload
# 或（不激活虚拟环境时）
.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

- 接口文档（Swagger UI）：http://127.0.0.1:8000/docs
- 启动时会校验配置，密钥缺失会立即报错

### 4. 接口一览

| 接口 | 说明 | 请求体 |
|---|---|---|
| POST /ask | RAG 问答（先检索本地资料），可指定语气 | `{"question": "...", "tone": "专业严谨"}` |
| POST /ask_rag | RAG 问答（字符计分检索） | `{"question": "..."}` |
| POST /ask_rag_langchain | RAG 问答（关键词检索 + LangChain 链） | `{"question": "..."}` |

三个接口的响应都包含 `retrieved_context`（本次实际引用的资料原文；未命中时为空串）与 `answer`（未命中时为兜底话术）。

```bash
curl -X POST http://127.0.0.1:8000/ask_rag \
  -H "Content-Type: application/json" \
  -d "{\"question\": \"出差住宿能报销多少钱？\"}"
```

### 5. 演示脚本与测试

```bash
python -m scripts.demo_deepseek_api    # 直接 HTTP 调用 DeepSeek
python -m scripts.demo_langchain       # LangChain 链 + JSON 结构化输出
python -m scripts.demo_langchain_rag   # 命令行版 RAG 问答
python -m scripts.demo_chunking        # 纯 Python 手动切分（教学）

python -m pytest tests/ -v             # 运行测试（离线）
```

## 异常处理规范

- 语义异常定义在 `app/exceptions.py`：`AppError` 基类 + `InvalidRequestError`(400)、`ConfigError`(500)、`LLMServiceError`(502) 等，带字符串错误码
- core 层只抛语义异常，不带任何 HTTP 概念
- `app/main.py` 注册全局处理器，统一翻译为：

```json
{"status": "error", "code": "LLM_SERVICE_ERROR", "message": "大模型请求失败: 502"}
```

- 参数校验失败 → 422 `INVALID_REQUEST`；未预期异常 → 500 `INTERNAL_ERROR`（不泄漏内部细节）
