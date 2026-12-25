# week_04_exercise_9.py - 課堂練習 9：爬取 Books to Scrape 左側所有分類存成 categories.csv，並列出 Travel 分類書名
# 來源：https://books.toscrape.com/

import re
from pathlib import Path
from urllib.parse import urljoin

import pandas as pd
import requests
from bs4 import BeautifulSoup

URL = "https://books.toscrape.com/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) CourseBot/1.0 (A130E113 Week04)"
}

resp = requests.get(URL, headers=HEADERS, timeout=10)
resp.raise_for_status()
soup = BeautifulSoup(resp.content, "html.parser")

categories = []
for a in soup.select("div.side_categories ul li ul li a"):
    name = a.get_text(strip=True)
    full_url = urljoin(URL, a.get("href"))
    categories.append({"category": name, "url": full_url})

df = pd.DataFrame(categories)
out_csv = Path(__file__).with_name("categories.csv")
df.to_csv(out_csv, index=False, encoding="utf-8-sig")
print(f"共 {len(df)} 個分類，已存檔：{out_csv.name}")

# 進入 Travel 分類，列出所有書名
travel_url = df.loc[df["category"] == "Travel", "url"].iloc[0]
travel_resp = requests.get(travel_url, headers=HEADERS, timeout=10)
travel_resp.raise_for_status()
travel_soup = BeautifulSoup(travel_resp.content, "html.parser")

count_text = travel_soup.select_one("form.form-horizontal strong").get_text(strip=True)
expected_count = int(re.findall(r"\d+", count_text)[0])

books = [a.get("title") for a in travel_soup.select("article.product_pod h3 a")]
print(f"\nTravel 分類共 {len(books)} 本書（頁面上寫 {expected_count} 本）：")
for title in books:
    print(f"- {title}")
