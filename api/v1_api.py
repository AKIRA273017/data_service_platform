from fastapi import APIRouter
from utils.jta_crawler import fetch_jta_inbound_data

router = APIRouter()

@router.get("/api/v1/tourism/inbound")
def get_jta_data():
    """
    提供給外部系統或前端使用的 JSON 資料 API
    """
    data = fetch_jta_inbound_data()
    return {
        "status": "success",
        "agency": "Japan Tourism Agency (JTA)",
        "data": data
    }