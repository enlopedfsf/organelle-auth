# ADR: identify reason code 语义拆分与占位阈值治理

- 日期: 2026-08-09（M1 收尾）
- 状态: 生效
- 来源: 原 OpenSpec 变更 `2026-08-09-m1-closeout-identify-honesty`（git 历史）

## 背景

M1-② 植物 identify 五场景真实数据验证暴露三个问题：

1. `LOW_COVERAGE` 同时表示"测序深度不足"和"callable-region 覆盖不足"，1079× 深度正常样本被误标。
2. 工程测试 policy 的 `callable_site.min_callable_fraction=0.9` 是占位阈值，真实 DRAFT 叶绿体（IR 结构缺口）实测 callable_cov 0.888–0.900，正常样本被判 `INCONCLUSIVE`。
3. `CONTAMINATION_SUSPECTED` 门径不可达（不 emit `COVERAGE_ANOMALY`，混合夹具对质体招募无鉴别力）。

## 决定

1. `LOW_COVERAGE` 拆分为 `LOW_SEQUENCING_DEPTH`（warn）与 `LOW_CALLABLE_COVERAGE`（scientific_inconclusive/warn）。
2. 工程 policy 的 `min_callable_fraction` 从 0.9 下调至实测证据值（≈0.88–0.89），文件头留痕：依据、版本、"未经 M3 独立标定，M3 后替换"声明。
3. `CONTAMINATION_SUSPECTED` 登记为 dormant；复活条件：Kraken2 自建库落地 + 近缘植物混合夹具验证。

## 理由

占位阈值静默生效会系统性误判正常样本；reason code 语义混淆会让下游解释链出错。污染门径假装可用比明确 dormant 更危险。

## 影响

正常 DRAFT 样本在工程 policy 下 → `AUTHENTIC + WARN[INCOMPLETE_ASSEMBLY]`；production-null 行为不变（`THRESHOLD_NOT_CONFIGURED`）。禁止静默调参：任何占位阈值修订必须带依据留痕。
