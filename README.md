# Week 03：HTTP 通訊協定與網頁資料請求

崑山科技大學資訊工程學系 第115學年度 第1學期｜Python 爬蟲實務應用

## 練習清單
- **課堂練習 1**（`week_03_exercise_1.py`）：解析 ScrapeThisSite 冰球頁面 HTTP Response（狀態碼、Content-Type、編碼、花費秒數、User-Agent）
- **課堂練習 2**（`week_03_exercise_2.py`）：爬取冰球隊伍統計表存成 `output.csv`，並以 `logging` 記錄執行日誌到 `w03.log`
- **課堂練習 3**（`week_03_exercise_3.py`）：使用 `params` 篩選並爬取 `Los Angeles Kings` 與 `Detroit Red Wings` 存成 `output.xlsx`
- **課堂練習 4**（`week_03_exercise_4.py`）：DevTools Network 驗證（搜尋 `e`、每頁 `100` 筆、第 `3` 頁）

| 欄位 | 我們看到的 |
|---|---|
| Request URL | `https://www.scrapethissite.com/pages/forms/?page_num=3&per_page=100&q=e` |
| Method | `GET` |
| Status Code | `200 OK` |
| 參數 | `page_num=3`, `per_page=100`, `q=e` |
