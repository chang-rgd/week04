# Week 04：HTML 網頁結構解析與資料擷取

崑山科技大學資訊工程學系 第115學年度 第1學期｜Python 爬蟲實務應用

## 練習清單
- **課堂練習 1**（`week_04_exercise_1.py`）：解析 `scrapethissite.com/pages/simple/`，說明 `pd.read_html` 為何抓不到 `<div>` 卡片，並改用 BeautifulSoup 擷取 Taiwan 資訊存成 `taiwan_info.xlsx`
- **課堂練習 2**（`week_04_exercise_2.py`）：驗證 5 個欄位的 CSS selector，確認各抓到 250 筆
- **課堂練習 3**（`week_04_exercise_3.py`）：使用 `select` 系列爬取冰球隊伍統計表第一頁存成 `hockey_teams.csv`
- **課堂練習 4**（`week_04_exercise_4.py`）：使用 `find` 系列爬取 250 個國家存成 `countries.csv`，列出人口／面積前五大
- **課堂練習 5**（`week_04_exercise_5.py`）：穿透 `<iframe>` 爬取 14 種烏龜家族詳細頁存成 `turtles.csv`
- **課堂練習 6**（`week_04_exercise_6.py`）：比較 Books to Scrape 首頁前 5 本書截斷書名與完整 `title` 屬性
- **課堂練習 7**（`week_04_exercise_7.py`）：重現 `Â£` 編碼亂碼並以 `resp.encoding` 與 `resp.content` 兩種方式修正
- **課堂練習 8**（`week_04_exercise_8.py`）：統計首頁 20 本書星等數量，並以一行 CSS selector 列出五星書完整書名
- **課堂練習 9**（`week_04_exercise_9.py`）：爬取所有書籍分類存成 `categories.csv`，並進入 `Travel` 分類列出所有書名
