# 21 天复习计划（pandas + SQL + Excel）

同一份 UCI Online Retail II 数据，既不重复造三套题，又把三个工具串起来。每天 60–90 分钟，先做任务再查不会的点。

## 第一阶段：pandas 清洗与基础分析（D1–D7）

| 天数 | 任务 | 产出 |
| --- | --- | --- |
| D1 | 读取 `online_retail_II.xlsx` 两个 sheet，查看行数、日期范围、缺失 Customer ID、取消单、负数量、零单价 | 数据概览 |
| D2 | 清洗：取消单、负数量、零单价、缺失 Customer ID、重复行，计算 Revenue | `data/processed/orders_clean.csv` |
| D3 | 月度 KPI：收入、订单数、客户数、客单价 | `outputs/monthly_kpi.csv` |
| D4 | 国家/商品维度，`pivot_table` 和 TopN | `outputs/top_countries.csv`、`outputs/top_products.csv` |
| D5 | 客户级表：首购日、最近购买日、订单次数、收入 | `outputs/customers.csv` |
| D6 | RFM：R=最近购买距今天数，F=订单次数，M=收入；`qcut` 打分 | RFM 结果 |
| D7 | 首购月 cohort 留存：客户首购月、月份序号、留存表 | `outputs/cohort_retention.csv` |

## 第二阶段：MySQL / SQL 复算与专题（D8–D14）

| 天数 | 任务 | 产出 |
| --- | --- | --- |
| D8 | 在 MySQL 建库 `retail_analysis` 和表 `orders_clean`，导入 CSV，核对行数和合计与 pandas 一致 | `sql/00_schema.sql` |
| D9 | SQL 月度 KPI：`DATE_FORMAT`、`COUNT(DISTINCT)`、`SUM` | `sql/01_monthly_kpi.sql` |
| D10 | SQL 国家/商品 TopN，用 `ROW_NUMBER() OVER (PARTITION BY ...)` | `sql/02_topn.sql` |
| D11 | SQL 客户首购月、复购次数分布、复购率 | `sql/03_repeat.sql` |
| D12 | SQL cohort 留存：CTE + 首购月 + 月份差 + 条件聚合 | `sql/04_cohort.sql` |
| D13 | 窗口函数练习：分组 Top3、月度环比 `LAG` | `sql/05_window_practice.sql` |
| D14 | 对比 pandas 与 SQL 结果，整理 3–5 个面试可讲的查询 | SQL 复盘笔记 |

## 第三阶段：Excel 报表与交付（D15–D21）

| 天数 | 任务 | 产出 |
| --- | --- | --- |
| D15 | 把 `orders_clean.csv` 导入 `excel/retail_analysis.xlsx`，转超级表 | Excel 数据页 |
| D16 | 透视表：月度收入/订单数/客户数，并插入折线图 | 月度透视表与图 |
| D17 | 指标卡：`SUMIFS` / `COUNTIFS`；用 `XLOOKUP` 补充国家或商品名称 | 报表页 |
| D18 | 将 RFM 与 cohort 结果放进 Excel，用条件格式做色阶/热力图 | 分层与留存页 |
| D19 | 组合 3–4 张图表，加切片器或时间筛选，做一页看板 | Excel 看板 |
| D20 | 写 `report.md`：数据说明、关键发现、方法与局限；更新 README | 分析报告 |
| D21 | 从零重跑 Python→SQL→Excel，准备 90 秒口述稿并更新简历 | 可复现检查 |

## SQL 复习重点

- 窗口函数：`ROW_NUMBER`、`RANK`、`LAG`、`SUM() OVER`
- CTE `WITH`、多表 `JOIN`、聚合后重复计数
- 月度指标、TopN、cohort 留存
- 对照检查：SQL 算出的数与 pandas 必须一致

## Excel 复习重点

- 超级表、数据透视表（行/列/值/筛选、切片器）
- `SUMIFS` / `COUNTIFS`、`XLOOKUP`
- 条件格式：色阶、数据条、公式高亮异常
- 时间序列折线图、类别比较柱状图

## pandas 必练动作

- `read_excel(sheet_name=None)`、`head()`、`info()`、`describe()`
- 布尔索引、`isna()` / `notna()`
- `groupby().agg()`、`size()` vs `count()`
- `merge()`、`pivot_table()`
- `qcut()` / `rank()`、`transform()`
- `to_datetime()`、`resample()`、`pct_change()`
- `to_csv()` / `to_excel()`
