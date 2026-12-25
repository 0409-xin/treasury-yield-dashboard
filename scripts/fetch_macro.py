# -*- coding: utf-8 -*-
"""
宏观驱动数据抓取脚本（零第三方依赖，仅标准库）

数据来源：东方财富公开宏观数据接口（国家统计局口径）
  - RPT_ECONOMY_CPI  -> NATIONAL_SAME   CPI 当月同比（%）
  - RPT_ECONOMY_PPI  -> BASE_SAME       PPI 当月同比（%）
  - RPT_ECONOMY_PMI  -> MAKE_INDEX      制造业 PMI（荣枯线 50）
  - RPT_ECONOMY_GDP  -> SUM_SAME        GDP 累计同比（%，季度）

用途：对应教材第四章「费雪效应（名义利率与通胀）」与「商业周期与利率」，
      以及第五章「期限结构与宏观预期」的实证检验。

输出：
  data/macro.csv  （UTF-8-SIG，月度）
  data/macro.js   （看板用 window.MACRO_DATA）

用法：python scripts/fetch_macro.py
"""
import csv
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://datacenter-web.eastmoney.com/api/data/v1/get"
SOURCES = [
    ("RPT_ECONOMY_CPI", "CPI同比", "NATIONAL_SAME"),
    ("RPT_ECONOMY_PPI", "PPI同比", "BASE_SAME"),
    ("RPT_ECONOMY_PMI", "制造业PMI", "MAKE_INDEX"),
    ("RPT_ECONOMY_GDP", "GDP累计同比", "SUM_SAME"),
]


def fetch(report: str) -> list:
    url = (f"{API}?pageSize=500&pageNumber=1&sortColumns=REPORT_DATE&sortTypes=1"
           f"&reportName={report}&columns=ALL&source=WEB&client=WEB")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        d = json.loads(r.read().decode("utf-8"))
    return d["result"]["data"]


def main():
    merged = {}
    for report, label, field in SOURCES:
        rows = fetch(report)
        for r in rows:
            ym = (r.get("REPORT_DATE") or "")[:7]
            v = r.get(field)
            if not ym or v is None:
                continue
            merged.setdefault(ym, {})[label] = round(float(v), 4)
        print(f"{report}: {len(rows)} 条 -> {label}")

    out = []
    for ym in sorted(merged):
        if ym < "2013-01":  # 与 CPI 起点对齐，保证四项指标口径一致
            continue
        d = merged[ym]
        out.append({
            "月份": ym,
            "CPI同比": d.get("CPI同比"),
            "PPI同比": d.get("PPI同比"),
            "制造业PMI": d.get("制造业PMI"),
            "GDP累计同比": d.get("GDP累计同比"),
        })

    cols = ["月份", "CPI同比", "PPI同比", "制造业PMI", "GDP累计同比"]
    with open(ROOT / "data" / "macro.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(out)
    with open(ROOT / "data" / "macro.js", "w", encoding="utf-8") as f:
        f.write("window.MACRO_DATA = ")
        json.dump(out, f, ensure_ascii=False)
        f.write(";")
    print(f"已写入 macro.csv / macro.js，{len(out)} 个月，{out[0]['月份']} — {out[-1]['月份']}")


if __name__ == "__main__":
    main()
