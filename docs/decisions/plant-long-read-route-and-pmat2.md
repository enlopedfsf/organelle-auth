# ADR: 植物长读长路由与 PMAT2 处置

- 日期: 2026-08-11（确立），2026-09-01（PMAT2 终止 DROP）
- 状态: reference-first 生效；PMAT2 = DROPPED
- 来源: 原 OpenSpec 变更 `2026-08-11-correct-plant-long-read-reference-first`、`2026-08-11-plant-long-read-pmat2-pilot`（SUPERSEDED）；DROP 记录见分支提交 `fdb2438`（pmat2-fix-or-drop）

## 背景

M3 需要在任何 CycloneSEQ 转移决策前做长读长试点。早期假设 PMAT2-first 路由；后续发现该假设与"reference-first"方法学冲突。PMAT2 容器化构建最终因软件包不可用而失败。

## 决定

1. 植物长读长一律走 **reference-first**：M1 短读长组装作为证据锚点，而非生产鉴定的真值来源。
2. PMAT2 自始至终 **EXPERIMENTAL 层级**：输出不得进入 IDENTIFY 或 DECISION。
3. 2026-09-01：**PMAT2 终止 DROP**（包不可用，单次 CI 权威尝试失败后记录），不再投入修复。

## 理由

组装工具-first 会把工具输出误当真值；reference-first 保持证据方向正确（独立证据回读，而非回读工具自己的产物）。对不可用工具继续投入不符合证据优先原则。

## 影响

`registries/tools.yaml` 将 `pmat2` 移入 `retired` 并标记 `disposition: DROP`（验证记录见 `docs/evidence/pmat2-pilot/VALIDATION-pmat2-fix-or-drop.md`，早期 ONT 试点记录保留在 `docs/evidence/pmat2-pilot/VALIDATION-plant-lr.md`）；植物长读长 experimental 与 production policy 中 `pmat2_comparator.enabled` 均为 `false`；`docs/specs/plant-long-read-analysis.md` 与 `docs/specs/asset-tool-and-policy.md` 已同步留痕，路由与准入不再投入 PMAT2 修复。
