# -*- coding: utf-8 -*-
"""
国债收益率数据抓取脚本（零第三方依赖，仅标准库）

数据来源：东方财富公开数据接口 RPTA_WEB_TREASURYYIELD
         （字段口径为中债国债收益率曲线 CMT，1Y/2Y/5Y/10Y）
说明：原计划使用 AkShare，但当前网络环境安装重型依赖不稳定，
      故改为标准库直连接口，逻辑等价、可复现性更强（clone 即可运行）。

输出：
  data/china_treasury_yields.csv   （UTF-8-SIG，Excel 可直接打开）
  data/data.js                     （看板用，本地 file:// 打开也能加载）

用法：python scripts/fetch_data.py
"""
import csv
import json
import ssl
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV_OUT = ROOT / "data" / "china_treasury_yields.csv"
JS_OUT = ROOT / "data" / "data.js"

API = "https://datacenter-web.eastmoney.com/api/data/v1/get"
# 东方财富字段 → 期限
FIELDS = {"EMM00588704": "1Y", "EMM00166462": "2Y", "EMM00166466": "5Y", "EMM00166469": "10Y"}
PAGE_SIZE = 500


def fetch_page(page: int, ctx) -> dict:
    url = (f"{API}?pageSize={PAGE_SIZE}&pageNumber={page}"
           "&reportName=RPTA_WEB_TREASURYYIELD&columns=ALL&source=WEB&client=WEB")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30, context=ctx) as r:
        return json.loads(r.read().decode("utf-8"))


def fetch_all() -> list:
    ctx = ssl.create_default_context()
    first = fetch_page(1, ctx)
    total = first["result"]["count"]
    pages = (total + PAGE_SIZE - 1) // PAGE_SIZE
    rows = list(first["result"]["data"])
    print(f"总记录 {total} 行，共 {pages} 页")
    for p in range(2, pages + 1):
        try:
            rows += list(fetch_page(p, ctx)["result"]["data"])
        except Exception as e:  # 单页失败不中断整体抓取
            print(f"第 {p} 页失败：{e}")
        time.sleep(0.3)
    return rows


def main():
    raw = fetch_all()
    out = []
    for r in raw:
        rec = {"日期": (r.get("SOLAR_DATE") or "")[:10]}
        for k, name in FIELDS.items():
            v = r.get(k)
            rec[name] = round(float(v), 4) if v is not None else None
        if rec["10Y"] is not None and rec["1Y"] is not None:
            rec["10Y-1Y利差(bp)"] = round((rec["10Y"] - rec["1Y"]) * 100, 1)
        else:
            continue  # 数据清洗：早期缺失 1Y/10Y 的行不纳入数据集（避免空值污染分位数计算）
        out.append(rec)
    out.sort(key=lambda x: x["日期"])

    CSV_OUT.parent.mkdir(parents=True, exist_ok=True)
    cols = ["日期", "1Y", "2Y", "5Y", "10Y", "10Y-1Y利差(bp)"]
    with open(CSV_OUT, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(out)

    with open(JS_OUT, "w", encoding="utf-8") as f:
        f.write("window.YIELD_DATA = ")
        json.dump(out, f, ensure_ascii=False)
        f.write(";")

    print(f"已写入 {CSV_OUT.name}（{len(out)} 行）；最新日期 {out[-1]['日期']}，"
          f"10Y={out[-1]['10Y']}%，利差={out[-1]['10Y-1Y利差(bp)']}bp")


if __name__ == "__main__":
    main()
