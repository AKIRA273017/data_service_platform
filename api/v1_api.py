from fastapi import APIRouter, HTTPException
from utils.jta_crawler import run_jta_crawler
from database.db_handler import load_db, save_db

router = APIRouter(prefix="/api/v1/tourism", tags=["Tourism Data"])

@router.post("/crawl")
async def trigger_crawler():
    """⚡ 執行爬蟲，清洗最新數據並直接覆寫寫入 List[dict]"""
    try:
        scraped_data = run_jta_crawler()
        
        if not scraped_data:
            # 即使爬蟲抓空，也要回傳空列表，防止資料庫變成 None 導致後續崩潰
            save_db([])
            return {"status": "success", "message": "未發現新數據，已清空或初始化資料庫", "count": 0}
            
        save_db(scraped_data)
        return {"status": "success", "message": "日本旅遊景點與行程數據清洗入庫成功！", "count": len(scraped_data)}
    except Exception as e:
        print(f"【Crawl 錯誤】: {str(e)}")
        raise HTTPException(status_code=500, detail=f"數據清洗失敗: {str(e)}")

@router.get("/data")
def get_stored_data():
    """📊 讀取清洗後的本地庫資料"""
    try:
        data = load_db()
        # 【關鍵防錯】確保撈出來的一定是 list，如果是 dict 或者是空的就丟空 list，防止前端渲染崩潰
        if not isinstance(data, list):
            data = []
        return {"status": "success", "result": data}
    except Exception as e:
        print(f"【Get Data 錯誤】: {str(e)}")
        return {"status": "success", "result": []}