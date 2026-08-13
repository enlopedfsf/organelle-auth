# F1a 金标准鉴别对清单 v1（Owner C3 批准版，2026-08-13）

判定标准（与 spec 一致）：两参考记录全序列比对存在 ≥1 个固定 SNP/indel
即可区分。机器可读关系与 taxid 见
[`manifests/adulteration-relations.tsv`](./manifests/adulteration-relations.tsv)。

下表文献用于证明正品—混伪关系及既有 DNA 鉴别依据；它不代替本 release 的
Gate 4 回归证据。即使文献采用 qPCR、mini-barcode 或单一标记，Gate 4 仍必须
对本 release 双方细胞器参考独立执行上述全序列判定。

| # | 正品 | 伪品/易混品 | 区分证据来源 |
|---|---|---|---|
| 1 | *Panax ginseng* | *Panax quinquefolius* | Wang G. et al. 2022, KASP/mini-barcode SNP, DOI: 10.3389/fnut.2022.837268 |
| 2 | *Fritillaria cirrhosa* | *Fritillaria thunbergii* | Wu L. et al. 2021, complete-plastome super-barcode, DOI: 10.1186/s13020-021-00460-z |
| 3 | *Panax ginseng* | *Panax notoginseng* | Nguyen V.B. et al. 2017, complete-chloroplast authentication markers, DOI: 10.1021/acs.jafc.7b00925 |
| 4 | *Crocus sativus* | *Carthamus tinctorius* | Villa C. et al. 2017, species-specific qPCR, DOI: 10.1016/j.foodchem.2017.02.136 |
| 5 | *Saiga tatarica* | *Capra hircus* | Chen J. et al. 2015, COI full/mini-barcode with both species explicitly tested, DOI: 10.1002/ece3.1457 |

原第 3 对 *Ophiocordyceps sinensis / Cordyceps militaris* 因双方均为真菌，
违反 F1a“动物线粒体 + 植物叶绿体”范围，已由第 3 对 Panax 叶绿体关系替换；
Owner 于 2026-08-13 明确批准该 C3 变更，F1a Scope 不变，Gate S 重新 PASS。
该处置记录在 `scope-exclusions.tsv`，不是静默删除。

规则：替换已批准的鉴别对会改变 release 回归行为，必须走 C3 流程并由
Owner 重新批准；新增对必须附可核验区分证据来源并同步更新
机器可读关系。自然语言中的笼统“已发表研究”不构成 Gate P 证据。
