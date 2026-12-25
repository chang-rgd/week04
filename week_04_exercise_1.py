# week_04_exercise_1.py - 課堂練習 1：爬取 Countries of the World 中的 Taiwan 資訊
# 來源：https://www.scrapethissite.com/pages/simple/
# 重點：示範為何 pd.read_html 在 <div> 卡片結構抓不到表格，並改用 BeautifulSoup 擷取 Taiwan 存成 Excel

from io import StringIO
from pathlib import Path

import pandas as pd
import requests
from bs4 import BeautifulSoup

URL = "https://www.scrapethissite.com/pages/simple/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) CourseBot/1.0 (A130E113 Week04)"
}
OUT_XLSX = Path(__file__).with_name("taiwan_info.xlsx")

# Step 1：解析伺服器回應的 Response
resp = requests.get(URL, headers=HEADERS, timeout=10)
resp.raise_for_status()
print(f"[Response] 狀態碼={resp.status_code} {resp.reason}")
print(f"[Response] Content-Type={resp.headers.get('Content-Type')}")
print(f"[Response] 編碼={resp.encoding}")
print(f"[Response] 花費秒數={resp.elapsed.total_seconds():.2f}")
print(f"[Response] User-Agent={resp.request.headers['User-Agent']}")

# Step 2 & 3：嘗試使用 pd.read_html 觀察為什麼抓不到表格
try:
    tables = pd.read_html(StringIO(resp.text))
    print(f"[read_html] 找到 {len(tables)} 張表格")
except ValueError as e:
    print(f"[read_html] 失敗原因：{e}")
    print("→ 因為這個網站使用 <div class='country'> 卡片排版，不是 <table> 標籤，需改用 BeautifulSoup！")

# 改用 BeautifulSoup 擷取 Taiwan 資訊
soup = BeautifulSoup(resp.text, "html.parser")
taiwan_rows = []
for card in soup.select("div.country"):
    name = card.select_one(".country-name").get_text(strip=True)
    if name.lower() == "taiwan":
        taiwan_rows.append(
            {
                "name": name,
                "capital": card.select_one(".country-capital").get_text(strip=True),
                "population": int(card.select_one(".country-population").get_text(strip=True)),
                "area_km2": float(card.select_one(".country-area").get_text(strip=True)),
            }
        )

# Step 4：DataFrame 寫入 Excel
df = pd.DataFrame(taiwan_rows)
df.to_excel(OUT_XLSX, index=False)
print("\n[Taiwan 資訊]")
print(df.to_string(index=False))
print(f"\n[OK] 已存檔：{OUT_XLSX.name}")
