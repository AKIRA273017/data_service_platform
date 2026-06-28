from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from api.v1_api import router as api_router

app = FastAPI(title="DataNova - JTA Tourism Data Platform")

# 註冊 API 路由
app.include_router(api_router)

@app.get("/", response_class=HTMLResponse)
def index():
    """
    前端首頁：呈現日本旅遊資料儀表板
    """
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>JTA 觀光資料平台</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; background: #f4f6f9; }
            .card { background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
            h1 { color: #2c3e50; }
        </style>
    </head>
    <body>
        <div class="card">
            <h1>🇯🇵 日本政府観光庁 (JTA) 開放資料平台</h1>
            <p>歡迎來到 DataNova Tech 核心資料服務系統。</p>
            <button onclick="loadData()">立即獲取最新訪日遊客數據 (呼叫 API)</button>
            <div id="result" style="margin-top: 20px; white-space: pre-wrap; background: #eee; padding: 10px;"></div>
        </div>

        <script>
            async function loadData() {
                const res = await fetch('/api/v1/tourism/inbound');
                const data = await res.json();
                document.getElementById('result').innerText = JSON.stringify(data, null, 2);
            }
        </script>
    </body>
    </html>
    """

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)