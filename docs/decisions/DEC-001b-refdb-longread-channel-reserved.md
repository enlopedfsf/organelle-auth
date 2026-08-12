# DEC-001b: 参考库层保留长读长补测通道（v2）

- 状态：Approved（Owner，2026-08-12）
- 影响 Feature：F1a（仅接口预留）、v2 补测通道

## 上下文

DEC-001a 的限制仅适用于“混合降解样本的短读长分析”。在参考库建设
场景中，对疑难/缺口物种可用 PacBio HiFi + TIPPo/PMAT2 获得完整
细胞器基因组参考（Xian et al. 2025, MBE; Han et al. 2025, iMeta）。
两者层不同、结论相反，必须分开记录避免混淆。

## 决策

v1 参考库不实现 HiFi 补测通道，但 F1a 的数据 schema 与 MANIFEST
必须为“未来不同来源等级（RefSeq 完整 > SRA 拼装 > 长读长补测）”
的序列预留来源等级字段。

## 后果

- F1a MANIFEST 须包含 source_tier 字段；
- HiFi 通道实现归 v2 登记项（vision §6.4），需自有测序数据支撑。
