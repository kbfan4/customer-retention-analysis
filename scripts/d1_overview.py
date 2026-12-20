# %%
from pathlib import Path
import pandas as pd
Root=Path(__file__).resolve().parents[1]
PATH=Root/"data"/"raw"/"online_retail_II.xlsx"
sheets=pd.read_excel(PATH,sheet_name=None,parse_dates=["InvoiceDate"])
print("sheet 数量:",len(sheets))
print("sheet 名字:",list(sheets.keys()))
# %%
for name,df in sheets.items():
    print("="*70)
    print("name:",name)
    print("shape:",df.shape)
    print("columns:",df.columns.tolist())
    print("dtypes:",df.dtypes.to_dict())
    print(df.head(3).to_string())
# %%
for df in sheets.values():
    print("日期范围:",df["InvoiceDate"].min(),"->",df["InvoiceDate"].max())

# %%
for df in sheets.values():
    print("日期范围:",df["InvoiceDate"].min(),"->",df["InvoiceDate"].max())
    missing=df["Customer ID"].isna().sum()
    print(f"缺Customer ID: {missing} {missing/len(df):.1%}")
    print("取消单以C开头:",df["Invoice"].astype(str).str.upper().str.startswith("C").sum())
    print("负能量:",(df["Quantity"]<0).sum())
    print("Price <=0:",(df["Price"]<=0).sum())
    print("重复行:",df.duplicated().sum())
    print("各列缺失数:\n",df.isna().sum())
total_rows=sum(len(df) for df in sheets.values())
print("总行数:",total_rows)

# %%
