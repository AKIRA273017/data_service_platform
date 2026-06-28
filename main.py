from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import multiprocessing

from api.v1_api import router as api_v1_router
from api.auth import router as auth_router
from api.chat import router as chat_router
from api.vision import router as vision_router

app = FastAPI(title="DataNova - 綜合資料服務平台")

app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

app.include_router(api_v1_router)
app.include_router(auth_router)
app.include_router(chat_router)
app.include_router(vision_router)

@app.get("/", response_class=HTMLResponse)
def login_page(request: Request):
    """【前台】使用者登入入口"""
    # 【關鍵修復】顯式宣告 context=，強制破除 Jinja2 的參數位址誤判
    return templates.TemplateResponse(request=request, name="index.html")

@app.get("/dashboard", response_class=HTMLResponse)
def dashboard_page(request: Request):
    """【後台】核心工作台"""
    # 【關鍵修復】顯式宣告 context=
    return templates.TemplateResponse(request=request, name="dashboard.html")

if __name__ == "__main__":
    import uvicorn
    multiprocessing.freeze_support()
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=False)