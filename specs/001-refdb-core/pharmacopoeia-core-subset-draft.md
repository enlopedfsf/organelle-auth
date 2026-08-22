# F1a 药典基原核心子集（Owner 审议稿）

- **法定基线**：《中华人民共和国药典》2025 年版一部；自 2025-10-01 起施行。
- **官方版本证据**：[国家药监局、国家卫生健康委 2025 年第 29 号公告](https://www.gov.cn/zhengce/zhengceku/202503/content_7015682.htm)。
- **VERIFICATION_STATUS**：`PENDING_AUTHORITATIVE_TEXT`（映射清单及相关 MANIFEST/gap 字段均为 provisional）。
- **当前状态**：`DEFERRED_FOR_OWNER_VERIFICATION`。C3 鉴别对替换已于 2026-08-13
  获 Owner 批准且 Gate S 重新 PASS；条目正文来自 2025 版逐条转录镜像，尚须 Owner 对照合法持有
  的药典正文确认；镜像不是治理权威。
- **范围**：58 个 F1a 范围内药材条目（植物 49、动物 9），拆分为 98 条法定基原映射。
- **规范化进度**：D4/D5 已按 Owner 决策完成三层名称映射；Taraxacum 与 Dendrobium 的开放条款按 Option B 保留为 `UNRESOLVED_GROUP`；D1 药典正文核验仍未完成。

## 机器可读输入

- [`manifests/pharmacopoeia-materials.tsv`](./manifests/pharmacopoeia-materials.tsv)：一个药典药材正文一行。
- [`manifests/pharmacopoeia-origins.tsv`](./manifests/pharmacopoeia-origins.tsv)：药材与法定基原的多对多映射；一个基原声明一行。
- [`manifests/adulteration-relations.tsv`](./manifests/adulteration-relations.tsv)：有证据支持的正品—混伪关系。
- [`manifests/scope-exclusions.tsv`](./manifests/scope-exclusions.tsv)：真菌、非药典条目及被替换金标准对的显式处置。
- [`manifests/taxonomy-snapshot.yml`](./manifests/taxonomy-snapshot.yml)：本轮 NCBI Taxonomy 快照与校验和。

Markdown 只作 Owner 审阅视图。流水线 MUST 消费 TSV/YAML，不得解析本文件的自然语言。

## 已纠正的建模错误

1. 药材与基原不是一对一：黄芪、党参、白芷、柴胡、甘草、黄连、川贝母、石斛、苍术、砂仁、郁金、莪术、桃仁、苦杏仁、决明子、大黄、麻黄、鹿茸、水蛭等均有多个法定基原。
2. 一个 taxon 可服务多个药材：桑叶和桑白皮均映射 `taxid:3498`。gap report 的覆盖单位是唯一 taxid；报告同时保留全部 `material_id`，不得重复计算覆盖。
3. 茯苓虽为药典条目，但属于真菌，已从 F1a 核心材料集移至 scope exclusions。
4. 山羊角不是本核心子集的 2025 一部药材正文，只作为 `Saiga tatarica` 的有证据混伪关系保留。
5. 原真菌金标准对已由 `Panax ginseng / Panax notoginseng` 叶绿体鉴别对替换；
   Owner 于 2026-08-13 批准该 C3 变更，F1a Scope 不变。

## 已由 Owner 决策关闭的映射事项

1. Taraxacum 与 Dendrobium 的未封闭法定范围按 `UNRESOLVED_GROUP` 进入 gap report；仅药典明确点名物种进入 `confirmed`，不得静默扩展。
2. `Taraxacum borealisinense` 已映射为 `Taraxacum sinicum` / taxid `524209`，保留原名、accepted name 与 taxid 三层记录。
3. `Dioscorea opposita` 已按中文山药误用名映射为 `Dioscorea polystachya` / taxid `55575`，保留 `Dioscorea opposita auct., non Thunb., 1784` 限定。

## 仍需 Owner 处理的明确阻塞项

1. 对 58 个条目逐条核对合法持有的 2025 年版一部正文，将 `verification_status` 从 `TRANSCRIBED_PENDING_OWNER` 改为 `OWNER_VERIFIED`；任何缺项或文字冲突均为 `BLOCKED`。

只有上述四项关闭后，本候选清单才可成为 Gate P 的 Owner-approved concrete manifest。
