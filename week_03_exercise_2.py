# week_03_exercise_2.py - 課堂練習 2：爬取冰球隊伍統計表存成 output.csv，並記錄執行日誌到 w03.log
# 來源：https://www.scrapethissite.com/pages/forms/

import logging
import os
import sys
from io import StringIO

import pandas as pd
import requests

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(BASE_DIR, "w03.log")
CSV_FILE = os.path.join(BASE_DIR, "output.csv")

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
        logging.StreamHandler(),
    ],
)
logger = logging.getLogger("w03")

URL = "https://www.scrapethissite.com/pages/forms/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) CourseBot/1.0 (A130E113 Week03)"
}


def main():
    logger.info("開始請求：%s", URL)
    try:
        resp = requests.get(URL, headers=HEADERS, timeout=10)
        resp.raise_for_status()
        logger.info(
            "狀態碼=%s %s | Content-Type=%s | 編碼=%s | 花費=%.2fs",
            resp.status_code,
            resp.reason,
            resp.headers.get("Content-Type"),
            resp.encoding,
            resp.elapsed.total_seconds(),
        )
    except requests.exceptions.HTTPError as e:
        logger.error("HTTP 錯誤，狀態碼=%s", e.response.status_code)
        sys.exit(1)
    except requests.exceptions.Timeout:
        logger.error("連線逾時")
        sys.exit(1)
    except requests.exceptions.ConnectionError:
        logger.error("連不上伺服器：網路、DNS 或防火牆問題")
        sys.exit(1)
    except requests.exceptions.TooManyRedirects:
        logger.error("重新導向次數超過上限")
        sys.exit(1)
    except requests.exceptions.RequestException:
        logger.exception("其他請求錯誤")
        sys.exit(1)

    tables = pd.read_html(StringIO(resp.text))
    df = tables[0]
    df.to_csv(CSV_FILE, index=False, encoding="utf-8-sig")
    logger.info("已存檔 %s，共 %d 列 %d 欄", os.path.basename(CSV_FILE), df.shape[0], df.shape[1])


if __name__ == "__main__":
    main()
