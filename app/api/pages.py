from fastapi import APIRouter
from fastapi.responses import HTMLResponse
router=APIRouter()
@router.get('/',response_class=HTMLResponse)
async def index(): return '<h1>menu</h1><iframe src="https://www.baidu.com" width="100%" height="600"></iframe>'
