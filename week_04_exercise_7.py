# week_04_exercise_7.py - 課堂練習 7：找出 Books to Scrape 價格亂碼 Â£ 的原因並以兩種方式修正
# 來源：https://books.toscrape.com/

import requests
from bs4 import BeautifulSoup

URL = "https://books.toscrape.com/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) CourseBot/1.0 (A130E113 Week04)"
}

resp = requests.get(URL, headers=HEADERS, timeout=10)
resp.raise_for_status()

print("Content-Type 標頭：", resp.headers.get("Content-Type"))
print("resp.encoding：", resp.encoding)
print("apparent_encoding：", resp.apparent_encoding)

# 預設解碼（因 HTTP 標頭沒指定 charset，requests 預設以 ISO-8859-1 解碼）
soup_bad = BeautifulSoup(resp.text, "html.parser")
print("[亂碼] 價格 =", soup_bad.select_one("p.price_color").get_text(strip=True))

# 修法 1：先指定正確編碼，再讀 resp.text
resp.encoding = "utf-8"
soup_fix1 = BeautifulSoup(resp.text, "html.parser")
print("[修法1] 價格 =", soup_fix1.select_one("p.price_color").get_text(strip=True))

# 修法 2：直接把原始 bytes (resp.content) 交給 BeautifulSoup 讀 <meta charset>
soup_fix2 = BeautifulSoup(resp.content, "html.parser")
print("[修法2] 價格 =", soup_fix2.select_one("p.price_color").get_text(strip=True))
