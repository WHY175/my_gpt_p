from fastapi import FastAPI
from app.api.router import api_router
import logging,datetime

filename = datetime.datetime.now().strftime('%Y-%m-%d')+'.log'
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    filename=f"logs/app{filename}",
    encoding='utf-8'
)
logger = logging.getLogger(__name__)

app = FastAPI()
app.include_router(api_router)
