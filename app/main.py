"""FastAPI 入口：应用装配、路由注册、全局异常处理。"""
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.api.routes import chat, rag
from app.core.config import get_settings
from app.exceptions import AppError
from app.utils.logger import logger


@asynccontextmanager
async def lifespan(app: FastAPI):
    """启动时校验配置：密钥缺失会立即报错，而不是等请求时才暴露。"""
    get_settings()
    logger.info("配置校验通过，应用启动")
    yield


app = FastAPI(title="基于 LangChain 的企业智能客服", lifespan=lifespan)

app.include_router(chat.router)
app.include_router(rag.router)


@app.exception_handler(AppError)
async def app_error_handler(request: Request, exc: AppError) -> JSONResponse:
    """业务异常统一出口：语义异常 → 统一 JSON 响应。"""
    logger.error("业务异常 code=%s: %s", exc.error_code, exc.message)
    return JSONResponse(
        status_code=exc.http_status,
        content={"status": "error", "code": exc.error_code, "message": exc.message},
    )


@app.exception_handler(RequestValidationError)
async def validation_error_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
    """参数校验失败 → 422 统一错误格式。"""
    return JSONResponse(
        status_code=422,
        content={"status": "error", "code": "INVALID_REQUEST", "message": str(exc.errors())},
    )


@app.exception_handler(Exception)
async def unhandled_error_handler(request: Request, exc: Exception) -> JSONResponse:
    """兜底：任何未预期异常都返回统一 500，不泄漏内部细节。"""
    logger.exception("未处理异常")
    return JSONResponse(
        status_code=500,
        content={"status": "error", "code": "INTERNAL_ERROR", "message": "服务器内部错误"},
    )
