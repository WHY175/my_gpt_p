from concurrent.futures import ThreadPoolExecutor
from src.core.config import settings
executor = ThreadPoolExecutor(max_workers=settings.THREAD_POOL_MAX_WORKERS)
