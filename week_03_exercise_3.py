# week_03_exercise_3.py - 課堂練習 3：使用 params 僅爬取 Los Angeles Kings 與 Detroit Red Wings，存成 output.xlsx
# 來源：https://www.scrapethissite.com/pages/forms/

import os
import time
from io import StringIO

import pandas as pd
import requests

URL = "https://www.scrapethissite.com/pages/forms/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) CourseBot/1.0 (A130E113 Week03)"
}
TEAMS = ["Los Angeles Kings", "Detroit Red Wings"]
OUT_XLSX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output.xlsx")


def main():
    frames = []
    for team in TEAMS:
        params = {"q": team, "per_page": 100}
        resp = requests.get(URL, headers=HEADERS, params=params, timeout=20)
        resp.raise_for_status()
        print(f"[OK] {team} → 實際網址：{resp.url}（狀態碼 {resp.status_code}）")

        tables = pd.read_html(StringIO(resp.text))
        if tables:
            df_team = tables[0]
            # 確保只保留精確匹配的隊伍名稱
            df_team = df_team[df_team["Team Name"].astype(str).str.strip() == team]
            print(f"     抓到 {len(df_team)} 列")
            frames.append(df_team)
        time.sleep(1)

    result = pd.concat(frames, ignore_index=True)
    result.to_excel(OUT_XLSX, index=False)
    print(f"\n[OK] 已存檔：{OUT_XLSX}（總共 {len(result)} 列）")
    print(result["Team Name"].value_counts().to_string())


if __name__ == "__main__":
    main()
