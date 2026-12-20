from pathlib import Path
import pandas as pd
Root=Path(__file__).resolve().parents[1]
PATH=Root/"data"/"raw"/"online_retail_II.xlsx"
print("开始读 Excel（约 20 秒）...", flush=True)
sheets=pd.read_excel(PATH,sheet_name=None,parse_dates=["InvoiceDate"],engine="calamine")
print("sheet 数量:",len(sheets))
print("sheet 名字:",list(sheets.keys()))
for name,df in sheets.items():
    print("="*70)
    print("name:",name)
    print("shape:",df.shape)
    print("columns:",df.columns.tolist())
    print("dtypes:",df.dtypes.to_dict())
    print(df.head(3).to_string())