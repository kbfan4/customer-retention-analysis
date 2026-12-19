# 电商客户复购与留存分析

基于 UCI Online Retail II 数据集的 pandas 数据分析项目。目标是从原始交易明细出发，完成数据清洗、月度指标、RFM 分层和首购月 cohort 留存分析，并产出一份可复现的分析报告与图表。

- 数据源：[UCI Machine Learning Repository — Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii)
- 数据规模：约 107 万行，2009-12 至 2011-12，两个 Excel sheet
- 工具：Python / pandas / Excel

## 目录结构

```
customer-retention-analysis/
├── data/raw/            # 原始数据（不入库）
├── data/processed/      # 清洗后的中间表（不入库）
├── scripts/             # 可复跑的 Python 脚本
├── notebooks/           # 探索性分析
├── outputs/             # 运行输出（不入库）
├── figures/             # 图表
├── notes/               # 学习记录与复盘
└── README.md
```

## 分析内容

1. 数据读取与质量检查：行数、日期范围、缺失值、取消单、负数量、零单价。
2. 清洗后计算月度 GMV、订单数、客户数和客单价。
3. 国家/商品维度分析，练习 `pivot_table`。
4. 客户级聚合表、RFM 分层、复购与首购月 cohort 留存。
5. 关键图表：月度趋势、国家/商品排行、RFM 分布、cohort 留存热力图。
6. 汇总报告与可复现说明。

## 进度

- [ ] D1 读取与概览
- [ ] D2 数据清洗
- [ ] D3 月度 KPI
- [ ] D4 国家/商品与 `pivot_table`
- [ ] D5 客户级表
- [ ] D6 RFM 分层
- [ ] D7 复购与 cohort 留存
- [ ] D8 `merge` / `transform` 专项
- [ ] D9 时间趋势与 `resample`
- [ ] D10 关键图表
- [ ] D11 分析报告与 README
- [ ] D12 面试口述稿
- [ ] D13 更新简历
- [ ] D14 从零重跑校验

## 运行说明

1. 从数据源页面下载 `online_retail_II.xlsx`，放到 `data/raw/`（数据文件不会提交到 Git）。
2. 按 `notes/plan.md` 的顺序逐步完成；每步脚本放在 `scripts/`，图表放在 `figures/`。
