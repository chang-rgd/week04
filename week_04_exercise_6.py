# week_04_exercise_6.py - 課堂練習 6：比較 Books to Scrape 首頁前 5 本書的畫面截斷書名與完整 title 屬性
# 來源：https://books.toscrape.com/

import requests
from bs4 import BeautifulSoup

URL = "https://books.toscrape.com/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) CourseBot/1.0 (A130E113 Week04)"
}

resp = requests.get(URL, headers=HEADERS, timeout=10)
resp.raise_for_status()
soup = BeautifulSoup(resp.content, "html.parser")

cards = soup.select("article.product_pod")
if not cards:
    raise RuntimeError("找不到 article.product_pod：請用 DevTools 重新確認網頁結構")

for card in cards[:5]:
    link = card.select_one("h3 a")
    shown = link.get_text(strip=True)
    full = link.get("title")
    print(f"{shown:<30} → {full}")
