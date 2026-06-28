import requests
from bs4 import BeautifulSoup

def fetch_jta_inbound_data():
    """
    爬取或串接日本觀光廳 (JTA) 的訪日外國客統計開放資料原型
    """
    # 範例 URL：日本觀光廳統計數據首頁
    url = "https://www.mlit.go.jp/kankocho/siryou/toukei/inbound.html"
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
    
    try:
        # 實際開發時，JTA 許多資料是以 Excel/CSV 釋出，此處先做網頁結構解析
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            # 這裡先模擬清洗後的 JSON 資料結構，符合 Week 1 基礎運作
            mock_data = [
                {"year": 2025, "month": 12, "visitors": 2500000, "source": "JTA"},
                {"year": 2026, "month": 1, "visitors": 2680000, "source": "JTA"}
            ]
            return mock_data
        return []
    except Exception as e:
        print(f"Error fetching JTA data: {e}")
        return []