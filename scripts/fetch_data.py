# -*- coding: utf-8 -*-
"""
国债收益率数据抓取脚本
数据来源：中债国债收益率曲线（通过 AkShare 接口 bond_china_yield）
输出：data/china_treasury_yields.csv（日度，含 1Y/2Y/5Y/10Y/30Y）
用法：python scripts/fetch_data.py
"""
import io
import sys
import time
from pathlib import Path

import pandas as pd

try:
    import akshare as ak
except ImportError:
    sys.exit("请先安装依赖：pip install akshare pandas")

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "china_treasury_yields.csv"

TENORS = {"中债国债收益率曲线:1年": "1Y",
          "中债国债收益率曲线:2年": "2Y",
          "中债国债收益率曲线:5年": "5Y",
          "中债国债收益率曲线:10年": "10Y",
          "中债国债收益率曲线:30年": "30Y"}


def fetch(start_date: str, end_date: str) -> pd.DataFrame:
    frames = []
    for cn_name, en_name in TENORS.items():
        df = ak.bond_china_yield(start_date=start_date, end_date=end_date)
        sub = df[df["曲线名称"] == "中债国债收益率曲线(CMT)"][["日期", cn_name]]
        sub = sub.rename(columns={cn_name: en_name})
        frames.append(sub)
        time.sleep(1)  # 限速，避免请求过快
    merged = frames[0]
    for f in frames[1:]:
        merged = merged.merge(f, on="日期", how="outer")
    merged = merged.sort_values("日期").dropna(subset=["10Y"], how="any")
    return merged


def main():
    today = time.strftime("%Y%m%d")
    start = "20240101"  # 近两年数据；如需更长历史可改此参数
    df = fetch(start, today)
    df["10Y-1Y利差(bp)"] = (df["10Y"] - df["1Y"]) * 100
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False, encoding="utf-8-sig")
    # 同步生成看板用的 data.js（使 index.html 在本地 file:// 打开也能加载，绕开 CORS）
    js = ROOT / "data" / "data.js"
    records = df.to_dict(orient="records")
    with open(js, "w", encoding="utf-8") as f:
        f.write("window.YIELD_DATA = ")
        f.write(str(records).replace("'", '"'))
        f.write(";")
    print(f"已写入 {OUT}（{len(df)} 行）与 {js}，最新日期：{df['日期'].iloc[-1]}")


if __name__ == "__main__":
    main()
