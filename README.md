# 电商客户复购与留存分析

基于 UCI Online Retail II 数据集的客户分析项目，把 **pandas 清洗 → MySQL/SQL 分析 → Excel 报表** 串成一条完整流程。

- 数据源：[UCI Machine Learning Repository — Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii)
- 数据规模：约 107 万行，2009-12 至 2011-12，两个 Excel sheet
- 工具：Python / pandas / MySQL 8 / Excel

## 目录结构

```
customer-retention-analysis/
├── data/raw/            # 原始数据（不入库）
├── data/processed/      # 清洗后的中间表（不入库）
├── scripts/             # Python / pandas 脚本
├── sql/                 # SQL 查询脚本
├── excel/               # Excel 报表
├── notebooks/           # 探索性分析
├── outputs/             # 运行输出（不入库）
├── figures/             # 图表
├── notes/               # 学习计划与复盘
└── README.md
```

## 分析内容

1. 数据读取与质量检查：行数、日期范围、缺失值、取消单、负数量、零单价。
2. pandas 清洗：取消单、负数量、零单价、缺失 Customer ID、去重，计算 Revenue。
3. pandas 基础分析：月度 KPI、国家/商品 TopN、客户级表、RFM、首购月 cohort 留存。
4. SQL 复算：把清洗后的明细导入 MySQL，用 SQL 重算月度 KPI、TopN、复购和 cohort，并完成窗口函数练习。
5. Excel 报表：超级表、透视表、SUMIFS / COUNTIFS、XLOOKUP、条件格式、图表，做成一页可刷新看板。
6. 汇总报告、面试口述稿和简历项目更新。

## 目标产出

- `data/processed/orders_clean.csv`
- `scripts/` 可复跑脚本
- `sql/` 月度 KPI、TopN、客户、cohort、窗口函数练习
- `excel/retail_analysis.xlsx`
- `figures/` 关键图表
- `report.md` 与更新后的 README

## 进度

- [ ] D1–D7：pandas 读取、清洗、月度 KPI、客户表、RFM、cohort
- [ ] D8–D14：MySQL 导入、SQL 复算、cohort、窗口函数练习
- [ ] D15–D21：Excel 透视表、指标卡、图表、看板、报告与口述稿

详细每天任务见 [notes/plan.md](notes/plan.md)。

## 运行说明

1. 从数据源页面下载 `online_retail_II.xlsx`，放到 `data/raw/`（数据文件不会提交到 Git）。
2. 按 `notes/plan.md` 的顺序完成；脚本放 `scripts/` 和 `sql/`，图表放 `figures/`。
