from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from typing import List
import asyncio
from database.db_handler import load_db

router = APIRouter(tags=["Live Chat"])

class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, web_socket: WebSocket):
        await web_socket.accept()
        self.active_connections.append(web_socket)

    def disconnect(self, web_socket: WebSocket):
        if web_socket in self.active_connections:
            self.active_connections.remove(web_socket)

    async def broadcast(self, message: str):
        for connection in self.active_connections:
            try: await connection.send_text(message)
            except: pass

manager = ConnectionManager()

def generate_dynamic_reply(user_message: str) -> str:
    user_query = user_message.strip().lower()
    db_data = load_db() # 讀取 List[dict] 結構
    
    if not db_data:
        return "🤖 智能客服：目前本地旅遊關聯庫為空。請先在右側點擊『⚡ 開始爬取與清洗旅遊資料』！"

    # 【核心修復：正確迭代 List[dict]】
    for info in db_data:
        city_name = info.get("city", "").lower()
        market_name = info.get("market", "").lower() # 相容前端原本的 market 欄位
        
        # 只要使用者輸入的關鍵字出現在城市名、國家名中
        if user_query in city_name or user_query in market_name:
            return f"🗺️ <b>AI 數據庫動態匹配成功！</b><br>" \
                   f"📊 <b>即時抓取熱度：</b> {info.get('live_visitors', '未統計')}<br>" \
                   f"📍 <b>推薦核心景點：</b> {info.get('spot', '未知')}<br>" \
                   f"🧭 <b>詳細地址：</b> {info.get('location', '未知')}<br>" \
                   f"📋 <b>網頁清洗出的一日行程：</b> {info.get('itinerary', '無行程資料')}"

    if any(k in user_query for k in ["嗨", "hello", "你好"]):
        return "🤖 智能客服：您好！請輸入您想查詢的日本城市（例如：東京、大阪、京都）。我會直接從爬蟲剛剛清洗完的資料庫中撈出數據回覆您！"

    return f"🤖 智能客服：在目前的動態資料庫中找不到關於『{user_message}』的資料。請嘗試查詢其他城市（如：東京、大阪、京都）！"

@router.websocket("/ws/chat/{username}")
async def websocket_endpoint(websocket: WebSocket, username: str):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            await manager.broadcast(f"💬 [{username}]: {data}")
            await asyncio.sleep(0.2)
            ai_reply = generate_dynamic_reply(data)
            await manager.broadcast(ai_reply)
    except WebSocketDisconnect:
        manager.disconnect(websocket)