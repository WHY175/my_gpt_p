import logging
import time
from starlette.middleware.base import BaseHTTPMiddleware

logger = logging.getLogger("http.access")

class RequestLoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        start = time.perf_counter()
        response = await call_next(request)
        elapsed_ms = round((time.perf_counter() - start) * 1000, 2)
        ip = request.client.host if request.client else "unknown"
        logger.info(
            "request method=%s path=%s status=%s ip=%s elapsed_ms=%s",
            request.method,
            request.url.path,
            response.status_code,
            ip,
            elapsed_ms,
        )
        response.headers["X-Process-Time-Ms"] = str(elapsed_ms)
        return response
