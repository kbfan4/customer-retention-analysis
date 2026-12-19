# 14 天学习计划

每天 60–90 分钟，先完成任务，再补不会的概念，不追求看完教程。

| 天数 | 任务 | 产出 |
| --- | --- | --- |
| D1 | 读取 `online_retail_II.xlsx` 两个 sheet，查看行数、日期范围、缺失 Customer ID、取消单 | 环境跑通 + 数据概览 |
| D2 | 清洗：取消单、负数量、零单价、缺失 Customer ID、去重 | 清洗后的明细表 |
| D3 | 月度 GMV、订单数、客户数、客单价 | 月度 KPI 表 |
| D4 | 国家/商品维度，`pivot_table` | 国家/商品排行 |
| D5 | 客户级聚合表（首购、最近购买、频次、金额） | 客户表 |
| D6 | RFM 分层（`qcut` / `rank`） | RFM 结果 |
| D7 | 复购与首购月 cohort 留存 | cohort 留存表 |
| D8 | `merge` / `transform` 专项 | 练习脚本 |
| D9 | 趋势分析：`resample`、`pct_change`（注意数据截止 2011-12-09） | 趋势表 |
| D10 | 4 张关键图表 | `figures/` |
| D11 | 写 `report.md` 与 README | 分析报告 |
| D12 | 面试口述稿 | 口述稿 |
| D13 | 更新简历项目 | 简历更新 |
| D14 | 从零重跑，核对数字 | 可复现校验 |

## pandas 必练动作

- `read_excel(sheet_name=None)`、`head()`、`info()`、`describe()`
- 布尔索引、`isna()` / `notna()`
- `groupby().agg()`、`size()` vs `count()`
- `merge()`、`pivot_table()`
- `qcut()` / `rank()`、`transform()`
- `to_datetime()`、`resample()`、`pct_change()`
- `to_csv()` / `to_excel()`
