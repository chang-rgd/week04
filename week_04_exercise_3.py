# week_04_exercise_3.py - 課堂練習 3：使用 BeautifulSoup select 系列爬取冰球隊伍統計表第一頁
# 來源：https://www.scrapethissite.com/pages/forms/

from pathlib import Path

import pandas as pd
import requests
from bs4 import BeautifulSoup

URL = "https://www.scrapethissite.com/pages/forms/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) CourseBot/1.0 (A130E113 Week04)"
}

resp = requests.get(URL, headers=HEADERS, timeout=10)
resp.raise_for_status()
soup = BeautifulSoup(resp.text, "html.parser")
print("網頁標題：", soup.title.text.strip())

rows = soup.select("tr.team")
print("共找到", len(rows), "列隊伍資料")
if not rows:
    raise RuntimeError("找不到 tr.team：請用 DevTools 重新確認網頁結構")

teams = []
for row in rows:
    teams.append(
        {
            "team_name": row.select_one("td.name").get_text(strip=True),
            "year": int(row.select_one("td.year").get_text(strip=True)),
            "wins": int(row.select_one("td.wins").get_text(strip=True)),
            "losses": int(row.select_one("td.losses").get_text(strip=True)),
            "ot_losses": row.select_one("td.ot-losses").get_text(strip=True),
            "win_pct": float(row.select_one("td.pct").get_text(strip=True)),
            "goals_for": int(row.select_one("td.gf").get_text(strip=True)),
            "goals_against": int(row.select_one("td.ga").get_text(strip=True)),
            "diff": int(row.select_one("td.diff").get_text(strip=True)),
        }
    )

df = pd.DataFrame(teams)
output_filepath = Path(__file__).with_name("hockey_teams.csv")
df.to_csv(output_filepath, index=False, encoding="utf-8-sig")
print("[OK] 已存檔：", output_filepath.name, "共", len(df), "筆")
