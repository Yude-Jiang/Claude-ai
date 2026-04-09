import akshare as ak

# Query all A-share markets for 2025 annual report disclosures
# Data source: 巨潮资讯 http://www.cninfo.com.cn/new/commonUrl?url=data/yypl
stock_report_disclosure_df = ak.stock_report_disclosure(market="沪深京", period="2025年报")

# Filter for Sino-Micro (华微电子), stock code 600360
result = stock_report_disclosure_df[stock_report_disclosure_df["股票代码"] == "600360"]

print(result)
