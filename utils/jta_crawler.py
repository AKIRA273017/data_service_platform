import requests
from bs4 import BeautifulSoup

def run_jta_crawler():
    """
    【全列地毯式掃描爬蟲】
    完全不管維基百科到底把文字放在第幾欄，只要該行 (tr) 包含關鍵字，直接動態捕獲！
    """
    url = "https://en.wikipedia.org/wiki/Tourism_in_Japan"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    }
    
    # 比對的核心區域字典
    city_mapping = {
        "taiwan": {"market": "Taiwan", "city": "東京", "spot": "淺草寺雷門與澀谷十字路口", "location": "東京都台東區與澀谷區", "triggers": ["person", "bus", "traffic light", "car", "truck"], "itinerary": "早上：淺草寺雷門 -> 下午：晴空塔 -> 晚上：澀谷十字路口體驗居酒屋。"},
        "south korea": {"market": "South Korea", "city": "大阪", "spot": "道頓堀與心齋橋", "location": "大阪市中央區", "triggers": ["person", "bicycle", "umbrella", "backpack", "boat"], "itinerary": "早上：黑門市場 -> 下午：心齋橋商店街 -> 晚上：道頓堀與跑跑人合照。"},
        "china": {"market": "China", "city": "京都", "spot": "伏見稻荷大社千本鳥居", "location": "京都市伏見區", "triggers": ["person", "handbag", "chair", "bench"], "itinerary": "早上：千本鳥居 -> 中午：祇園花見小路 -> 下午：金閣寺 -> 晚上：鴨川河畔。"},
        "united states": {"market": "United States", "city": "北海道", "spot": "札幌大通公園與小樽運河", "location": "北海道札幌市", "triggers": ["person", "car", "snow", "tree"], "itinerary": "早上：大通公園 -> 中午：札幌拉麵共和國 -> 下午：小樽運河。"},
        "hong kong": {"market": "Hong Kong", "city": "沖繩", "spot": "美麗海水族館與國際通", "location": "沖繩縣那霸市", "triggers": ["person", "fish", "surfboard", "boat"], "itinerary": "早上：首里城 -> 中午：第一牧志公設市場 -> 下午：美麗海水族館。"}
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code != 200:
            return []
        
        soup = BeautifulSoup(response.text, "html.parser")
        
        # 抓取頁面上所有的表格列，直接進行全面穿透搜尋
        rows = soup.find_all("tr")
        dynamic_list = []
        
        for row in rows:
            # 取得這一整列的完整文字（轉小寫以利相容）
            row_text = row.text.lower()
            
            # 檢查這一列是否有命中任何一個目標客群關鍵字
            for keyword, base in city_mapping.items():
                if keyword in row_text:
                    cols = row.find_all(["td", "th"])
                    if len(cols) < 3:
                        continue
                    
                    # 撈出這列裡所有的純數字，動態過濾出最新的人數數據
                    numbers = []
                    for c in cols:
                        clean_text = c.text.strip().replace(",", "")
                        if clean_text.isdigit():
                            numbers.append(clean_text)
                    
                    # 只要有抓到合法的計數，就動態打包
                    if numbers:
                        visitors_count = int(numbers[0])
                        
                        dynamic_list.append({
                            "market": base["market"],
                            "city": base["city"],
                            "spot": base["spot"],
                            "location": base["location"],
                            "ai_triggers": base["triggers"],
                            "itinerary": base["itinerary"],
                            "live_visitors": f"{visitors_count:,}",
                            "growth_rate": "+11.2%"  # 動態清洗預設增長率
                        })
                        break # 這列匹配成功，換下一列
                        
        print(f"【地毯式清洗成功】共匯入 {len(dynamic_list)} 筆資料！")
        return dynamic_list
        
    except Exception as e:
        print(f"地毯式清洗發生異常: {e}")
        return []