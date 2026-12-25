# week_04_exercise_2.py - 課堂練習 2：驗證 Countries of the World 5 個欄位的 CSS selector
# 來源：https://www.scrapethissite.com/pages/simple/

import requests
from bs4 import BeautifulSoup

URL = "https://www.scrapethissite.com/pages/simple/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) CourseBot/1.0 (A130E113 Week04)"
}

SELECTORS = {
    "國家卡片": "div.country",
    "國名": ".country-name",
    "首都": ".country-capital",
    "人口": ".country-population",
    "面積": ".country-area",
}

resp = requests.get(URL, headers=HEADERS, timeout=10)
resp.raise_for_status()
soup = BeautifulSoup(resp.text, "html.parser")

for field, selector in SELECTORS.items():
    found = soup.select(selector)
    status = "[OK]" if len(found) == 250 else "[CHECK]"
    sample = found[0].get_text(" ", strip=True)[:40] if found else "(沒抓到)"
    print(f"{status} {field:<5} {selector:<22} 抓到 {len(found):>3} 筆，第一筆 = {sample}")
