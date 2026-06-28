import os
import json

DB_FILE = "database/tourism_db.json"

def load_db():
    if not os.path.exists(DB_FILE):
        # 如果檔案不存在，初始化預設測試數據
        return [
            {"period": "2025Q4", "market": "臺灣", "visitors": 1250000, "growth_rate": "+12.4%"},
            {"period": "2025Q4", "market": "南韓", "visitors": 1840000, "growth_rate": "+8.1%"}
        ]
    try:
        with open(DB_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

def save_db(data):
    os.makedirs(os.path.dirname(DB_FILE), exist_ok=True)
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)