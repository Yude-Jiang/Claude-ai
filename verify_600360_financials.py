"""
验证 *ST华微 (600360) 2025年财务数据
对比来源：
  1. 业绩预告（Web搜索）：营收 22.1~23.0亿, 归母净利润 1.45~1.75亿
  2. akshare 财务报表 API（东方财富/新浪）
"""
import akshare as ak
import pandas as pd

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 120)

STOCK = "600360"

# ── 业绩预告基准值（Web搜索所得，单位：亿元）──────────────────────────
GUIDANCE = {
    "营业收入_低": 22.1,
    "营业收入_高": 23.0,
    "归母净利润_低": 1.45,
    "归母净利润_高": 1.75,
}

# ── 1. 利润表（东方财富，按报告期）────────────────────────────────────
print("=" * 60)
print("【1】东方财富 - 利润表（按报告期）")
print("=" * 60)
try:
    df_profit = ak.stock_profit_sheet_by_report_em(symbol=STOCK)
    # 筛选 2025年报（报告期 2025-12-31）
    mask = df_profit["REPORT_DATE"].astype(str).str.startswith("2025-12-31")
    row = df_profit[mask]
    if row.empty:
        print("⚠️  2025年报数据尚未入库（年报一般4月底前披露）")
        print("最新可用期：", df_profit["REPORT_DATE"].iloc[0])
        print(df_profit[["REPORT_DATE", "TOTAL_OPERATE_INCOME", "PARENT_NETPROFIT"]].head(4))
    else:
        rev = float(row["TOTAL_OPERATE_INCOME"].values[0]) / 1e8
        np_ = float(row["PARENT_NETPROFIT"].values[0]) / 1e8
        print(f"  营业收入: {rev:.2f} 亿元  (预告区间 {GUIDANCE['营业收入_低']}~{GUIDANCE['营业收入_高']})")
        print(f"  归母净利润: {np_:.2f} 亿元  (预告区间 {GUIDANCE['归母净利润_低']}~{GUIDANCE['归母净利润_高']})")
        in_range_rev = GUIDANCE["营业收入_低"] <= rev <= GUIDANCE["营业收入_高"]
        in_range_np = GUIDANCE["归母净利润_低"] <= np_ <= GUIDANCE["归母净利润_高"]
        print(f"  营收是否在预告区间: {'✅' if in_range_rev else '❌'}")
        print(f"  净利润是否在预告区间: {'✅' if in_range_np else '❌'}")
except Exception as e:
    print(f"❌ 调用失败: {e}")

# ── 2. 财务摘要（同花顺，按报告期）────────────────────────────────────
print("\n" + "=" * 60)
print("【2】同花顺 - 财务摘要（按报告期）")
print("=" * 60)
try:
    df_ths = ak.stock_financial_abstract_ths(symbol=STOCK, indicator="按报告期")
    mask = df_ths["报告期"].astype(str).str.startswith("2025")
    row = df_ths[mask]
    if row.empty:
        print("⚠️  2025年数据暂未收录")
        print(df_ths[["报告期", "营业总收入", "归母净利润"]].head(4))
    else:
        print(row[["报告期", "营业总收入", "归母净利润"]].to_string(index=False))
except Exception as e:
    print(f"❌ 调用失败: {e}")

# ── 3. 前三季度已知数据交叉核验 ────────────────────────────────────────
print("\n" + "=" * 60)
print("【3】交叉核验：前三季度累计数据")
print("=" * 60)
try:
    df_q = ak.stock_profit_sheet_by_quarterly_em(symbol=STOCK)
    # Q1~Q3 2025 累计
    mask_q3 = df_q["REPORT_DATE"].astype(str).str.startswith("2025-09-30")
    row_q3 = df_q[mask_q3]
    if not row_q3.empty:
        rev_q3 = float(row_q3["TOTAL_OPERATE_INCOME"].values[0]) / 1e8
        np_q3 = float(row_q3["PARENT_NETPROFIT"].values[0]) / 1e8
        print(f"  前三季度营收: {rev_q3:.2f} 亿元（参考值 17.45亿）")
        print(f"  前三季度归母净利润: {np_q3:.2f} 亿元（参考值 1.49亿）")
        # 推算Q4数据
        print(f"\n  ── 推算Q4（年报预告 - 前三季度）──")
        print(f"  Q4营收推算: {GUIDANCE['营业收入_低']-rev_q3:.2f}~{GUIDANCE['营业收入_高']-rev_q3:.2f} 亿元")
        print(f"  Q4净利润推算: {GUIDANCE['归母净利润_低']-np_q3:.2f}~{GUIDANCE['归母净利润_高']-np_q3:.2f} 亿元")
    else:
        print("⚠️  三季报数据未找到")
        print(df_q[["REPORT_DATE", "TOTAL_OPERATE_INCOME", "PARENT_NETPROFIT"]].head(4))
except Exception as e:
    print(f"❌ 调用失败: {e}")

# ── 4. 预约披露日期核验（原始功能）────────────────────────────────────
print("\n" + "=" * 60)
print("【4】巨潮资讯 - 预约披露日期（stock_report_disclosure）")
print("    ⚠️ 注意：此接口返回的是【披露时间表】，非财务数据")
print("=" * 60)
try:
    df_disc = ak.stock_report_disclosure(market="沪深京", period="2025年报")
    row_disc = df_disc[df_disc["股票代码"] == STOCK]
    if row_disc.empty:
        print("⚠️  600360 未在2025年报披露计划中（可能尚未预约）")
    else:
        print(row_disc.to_string(index=False))
except Exception as e:
    print(f"❌ 调用失败: {e}")
