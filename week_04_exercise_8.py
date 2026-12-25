# week_04_exercise_8.py - 課堂練習 8：統計首頁 20 本書各星等數量，並用一行 selector 列出五星書完整書名
# 來源：https://books.toscrape.com/

from collections import Counter

import requests
from bs4 import BeautifulSoup

URL = "https://books.toscrape.com/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) CourseBot/1.0 (A130E113 Week04)"
}
ORDER = ["One", "Two", "Three", "Four", "Five"]

resp = requests.get(URL, headers=HEADERS, timeout=10)
resp.raise_for_status()
soup = BeautifulSoup(resp.content, "html.parser")

ratings = Counter()
for p in soup.select("article.product_pod p.star-rating"):
    classes = [c for c in p.get("class", []) if c != "star-rating"]
    if classes:
        ratings[classes[0]] += 1

ordered = {k: ratings.get(k, 0) for k in ORDER}
print(f"各星等數量： {ordered} 合計 {sum(ordered.values())} 本")

# 用一行 selector 找出所有五星書卡片內的完整書名
five_star_links = soup.select("article.product_pod:has(p.star-rating.Five) h3 a")
print(f"\n五星書共 {len(five_star_links)} 本：")
for a in five_star_links:
    print(f"- {a.get('title')}")
