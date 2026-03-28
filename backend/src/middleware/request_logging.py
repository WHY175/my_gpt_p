import logging
import time
import uuid
from starlette.middleware.base import BaseHTTPMiddleware

logger = logging.getLogger("http.access")

class RequestLoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        trace_id = request.headers.get("X-Trace-Id") or str(uuid.uuid4())
        request.state.trace_id = trace_id

        start = time.perf_counter()
        response = await call_next(request)
        elapsed_ms = round((time.perf_counter() - start) * 1000, 2)
        ip = request.client.host if request.client else "unknown"

        logger.info(
            "trace_id=%s method=%s path=%s status=%s ip=%s elapsed_ms=%s user_agent=%s",
            trace_id,
            request.method,
            request.url.path,
            response.status_code,
            ip,
            elapsed_ms,
            request.headers.get("user-agent", "-"),
        )

        response.headers["X-Process-Time-Ms"] = str(elapsed_ms)
        response.headers["X-Trace-Id"] = trace_id
        return response
