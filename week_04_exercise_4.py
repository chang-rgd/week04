# week_04_exercise_4.py - 課堂練習 4：使用 BeautifulSoup find 系列爬取 250 個國家並列出人口/面積前五大
# 來源：https://www.scrapethissite.com/pages/simple/

from pathlib import Path

import pandas as pd
import requests
from bs4 import BeautifulSoup

URL = "https://www.scrapethissite.com/pages/simple/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) CourseBot/1.0 (A130E113 Week04)"
}

resp = requests.get(URL, headers=HEADERS, timeout=10)
resp.raise_for_status()
soup = BeautifulSoup(resp.text, "html.parser")
print("網頁標題：", soup.title.text.strip())

cards = soup.find_all("div", class_="country")
print("共找到", len(cards), "個國家")
if not cards:
    raise RuntimeError("找不到國家卡片：請用 DevTools 重新確認網頁結構")

countries = []
for card in cards:
    countries.append(
        {
            "name": card.find("h3", class_="country-name").get_text(strip=True),
            "capital": card.find("span", class_="country-capital").get_text(strip=True),
            "population": int(card.find("span", class_="country-population").get_text(strip=True)),
            "area_km2": float(card.find("span", class_="country-area").get_text(strip=True)),
        }
    )

df = pd.DataFrame(countries)
output_filepath = Path(__file__).with_name("countries.csv")
df.to_csv(output_filepath, index=False, encoding="utf-8-sig")
print("[OK] 已存檔：", output_filepath.name, "共", len(df), "筆")

print("\n人口數前五大：")
print(df.nlargest(5, "population")[["name", "population"]].to_string(index=False))

print("\n國土面積前五大：")
print(df.nlargest(5, "area_km2")[["name", "area_km2"]].to_string(index=False))
