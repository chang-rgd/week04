# week_04_exercise_5.py - 課堂練習 5：爬取 iframe 內 14 種烏龜家族資訊並存成 turtles.csv
# 來源：https://www.scrapethissite.com/pages/frames/

import time
from pathlib import Path
from urllib.parse import urljoin

import pandas as pd
import requests
from bs4 import BeautifulSoup

URL = "https://www.scrapethissite.com/pages/frames/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) CourseBot/1.0 (A130E113 Week04)"
}

resp = requests.get(URL, headers=HEADERS, timeout=10)
resp.raise_for_status()
soup = BeautifulSoup(resp.text, "html.parser")
print("網頁標題：", soup.title.text.strip())

iframe = soup.select_one("iframe")
if iframe is None:
    raise RuntimeError("找不到 <iframe>：請用 DevTools 重新確認網頁結構")

list_url = urljoin(URL, iframe.get("src"))
print("iframe 的真正網址：", list_url)

resp = requests.get(list_url, headers=HEADERS, timeout=10)
resp.raise_for_status()
soup = BeautifulSoup(resp.text, "html.parser")

cards = soup.select("div.turtle-family-card")
print(f"共找到 {len(cards)} 張烏龜卡片")
if not cards:
    raise RuntimeError("找不到 div.turtle-family-card")

turtles = []
for i, card in enumerate(cards, start=1):
    family = card.select_one(".family-name").get_text(strip=True)
    image_url = card.select_one("img").get("src")
    detail_url = urljoin(list_url, card.select_one("a").get("href"))

    detail_resp = requests.get(detail_url, headers=HEADERS, timeout=10)
    detail_resp.raise_for_status()
    detail_soup = BeautifulSoup(detail_resp.text, "html.parser")
    detail = detail_soup.select_one("div.turtle-family-detail")

    common_name = detail.select_one(".common-name").get_text(strip=True)
    lead = detail.select_one("p.lead").get_text(" ", strip=True)
    year_and_by = lead.split("discovered in ")[1].rstrip(".")
    year, discovered_by = year_and_by.split(" by ")

    turtles.append(
        {
            "family": family,
            "common_name": common_name,
            "discovered_year": int(year),
            "discovered_by": discovered_by,
            "image_url": image_url,
        }
    )
    print(f"({i}/{len(cards)}) 取得詳細頁：{family}")
    time.sleep(0.5)

df = pd.DataFrame(turtles)
output_filepath = Path(__file__).with_name("turtles.csv")
df.to_csv(output_filepath, index=False, encoding="utf-8-sig")
print(f"\n[OK] 已存檔：{output_filepath.name} 共 {len(df)} 筆")
