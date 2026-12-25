# week_03_exercise_1.py - 課堂練習 1：送出 Request 給冰球隊伍統計表，解析伺服器回應 Response
# 來源：https://www.scrapethissite.com/pages/forms/

import requests

URL = "https://www.scrapethissite.com/pages/forms/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) CourseBot/1.0 (A130E113 Week03)"
}

resp = requests.get(URL, headers=HEADERS, timeout=10)
resp.raise_for_status()

# ---------- Response（伺服器回應內容） ----------
print(f"[Response] 狀態碼={resp.status_code} {resp.reason}")
print(f"[Response] Content-Type={resp.headers.get('Content-Type')}")
print(f"[Response] 編碼={resp.encoding}")
print(f"[Response] 花費秒數={resp.elapsed.total_seconds():.2f}")
print(f"[Response] User-Agent={resp.request.headers['User-Agent']}")
