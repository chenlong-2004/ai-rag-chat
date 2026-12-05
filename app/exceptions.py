class AppError(Exception):
    """业务异常基类：API 层据此统一翻译为 HTTP 响应。"""

    error_code: str = "INTERNAL_ERROR"
    http_status: int = 500

    def __init__(self, message: str = ""):
        self.message = message or self.__class__.__name__
        super().__init__(self.message)


class InvalidRequestError(AppError):
    """请求参数非法 → 400"""

    error_code = "INVALID_REQUEST"
    http_status = 400


class ConfigError(AppError):
    """配置/密钥缺失 → 500"""

    error_code = "CONFIG_ERROR"
    http_status = 500


class RetrievalError(AppError):
    """检索过程出错 → 500"""

    error_code = "RETRIEVAL_ERROR"
    http_status = 500


class LLMServiceError(AppError):
    """上游大模型服务失败 → 502"""

    error_code = "LLM_SERVICE_ERROR"
    http_status = 502
