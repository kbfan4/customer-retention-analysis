# %%
from pathlib import Path
import pandas as pd
Root=Path(__file__).resolve().parents[1]
PATH=Root/"data"/"raw"/"online_retail_II.xlsx"
OUT=Root/"data"/"processed"/"orders_clean.csv"
OUT.parent.mkdir(parents=True,exist_ok=True)

print("开始读取excel(约20秒)...",flush=True)
sheets=pd.read_excel(PATH,sheet_name=None,parse_dates=["InvoiceDate"],engine="calamine")
df=pd.concat(sheets.values(),ignore_index=True)
print("原始行数:",len(df))
# %%
mask=df["Invoice"].astype(str).str.upper().str.startswith("C")
print("取消单:",mask.sum())
df=df[~mask].copy()
print("去掉取消单:",len(df))

mask=df["Quantity"]<0
print("负数量:",mask.sum())
df=df[~mask].copy()
print("去掉负数量:",len(df))

mask=df["Price"]<=0
print("价格<=0:",mask.sum())
df=df[~mask].copy()
print("去掉价格<=0",len(df))

mask=df["Customer ID"].isna()
print("缺Customer ID:",mask.sum())
df=df[~mask].copy()
print("去掉缺Customer ID:",len(df))

dup_count=df.duplicated()
print("重复行:",dup_count.sum())
df=df.drop_duplicates().copy()
print("去掉重复行:",len(df))
# %%
df["Revenue"]=df["Quantity"]*df["Price"]
df["Customer ID"]=df["Customer ID"].astype(int)
df=df.reset_index(drop=True)

print("订单数:",df["Invoice"].nunique())
print("客户数:",df["Customer ID"].nunique())
print("收入总计:",round(df["Revenue"].sum(),2))
print("日期范围:",df["InvoiceDate"].min(),"->",df["InvoiceDate"].max())
print("最终行数/列数:",df.shape)

df.to_csv(OUT,index=False,encoding="utf-8")
print("已保存:",OUT)
# %%
