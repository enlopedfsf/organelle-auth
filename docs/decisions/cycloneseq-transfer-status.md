# ADR: CycloneSEQ 转移验证状态

- 日期: 2026-08-14（门槛建立），2026-08-22（受阻记录）
- 状态: **PENDING_REAL_DATA（blocked）**
- 来源: 分支 `cycloneseq-transfer-validation` / `cycloneseq-engineering-smoke` 提交 `7d03030`、`d36be6f`、`042397c`

## 背景

工程烟测需要 CycloneSEQ 真实数据做转移验证。已建转移门槛 scaffold（`cycloneseq-transfer-validation`）。

## 决定

1. CycloneSEQ 相关结论一律 `PENDING_REAL_DATA`，不得出任何转移/性能断言。
2. 数据获取走 ENA filereport 元数据（已解决，`042397c`），但 SRR 下载与转换基础设施受阻（`7d03030`）；受阻状态必须留痕而非静默跳过。
3. 复活条件：真实 CycloneSEQ 数据可下载且转换链路打通后，按 `docs/specs/validation-and-go-no-go.md` 的转移验证框架执行。

## 影响

M4 release blockers 之一（见 m4-route-selection-and-grade-cap ADR）；`registries/hypotheses.yaml` 中相关假设保持未决状态。
