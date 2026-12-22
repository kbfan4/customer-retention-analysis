# D2 清洗记录

- 日期：2026-12-22
- 脚本：`scripts/d2_clean.py`
- 输出：`data/processed/orders_clean.csv`（被 `.gitignore` 忽略，不进仓库）

## 清洗顺序与行数

| 步骤 | 条件 | 去掉 | 剩余 |
|---|---|---:|---:|
| 原始 | 两张 sheet 合并 | — | 1,067,371 |
| 1 | `Invoice` 以 `C` 开头（取消单） | 19,494 | 1,047,877 |
| 2 | `Quantity < 0` | 3,457 | 1,044,420 |
| 3 | `Price <= 0` | 2,750 | 1,041,670 |
| 4 | `Customer ID` 缺失 | 236,121 | 805,549 |
| 5 | 完全重复行 | 26,124 | 779,425 |

注：上表每一步的“去掉”都是在前面步骤剩下的数据里继续过滤；D1 看到的原始负数量是 22,950，其中一部分已经在取消单步骤被删掉，所以这里只有 3,457 行。清洗后计算 `Revenue = Quantity * Price`。

## 结果核对

- 订单数（`Invoice` 去重）：36,969
- 客户数（`Customer ID` 去重）：5,878
- 收入合计：17,374,804.27
- 日期范围：2009-12-01 07:45:00 → 2011-12-09 12:50:00
- 最终形状：779,425 行 × 9 列
- 最终列：`Invoice`、`StockCode`、`Description`、`Quantity`、`InvoiceDate`、`Price`、`Customer ID`、`Country`、`Revenue`

## 本轮口径决定

- 删除缺失 `Customer ID` 的行，因此后续月度收入指标不包含匿名客户。
- `Quantity = 0` 的行本轮保留；只过滤负数量。
- `StockCode` 中的非商品行（如 `POST`、`M`、`BANK CHARGES`）本轮暂不处理，留到 D3/D4 检查后再决定。
- 清洗后 `Customer ID` 转为整数；`Revenue` 不提前四舍五入。
