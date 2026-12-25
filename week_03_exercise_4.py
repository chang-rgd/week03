# week_03_exercise_4.py - 課堂練習 4：驗證搜尋 e、每頁 100 筆、第 3 頁的 HTTP 請求資訊
# 來源：https://www.scrapethissite.com/pages/forms/

from io import StringIO

import pandas as pd
import requests

URL = "https://www.scrapethissite.com/pages/forms/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) CourseBot/1.0 (A130E113 Week03)"
}
PARAMS = {
    "page_num": 3,
    "per_page": 100,
    "q": "e",
}

resp = requests.get(URL, headers=HEADERS, params=PARAMS, timeout=20)
resp.raise_for_status()

tables = pd.read_html(StringIO(resp.text))
row_count = len(tables[0]) if tables else 0

print("Request URL :", resp.url)
print("Method      :", resp.request.method)
print("Status Code :", f"{resp.status_code} {resp.reason}")
print("參數        :", PARAMS)
print("本頁資料列數:", row_count)
