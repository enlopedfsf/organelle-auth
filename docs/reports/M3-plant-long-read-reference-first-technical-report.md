# M3 植物长读长参考优先分析技术报告  
# M3 Plant Long-Read Reference-First Analysis Technical Report

**项目 / Project:** organelle-auth  
**分析对象 / Subject:** *Corydalis ophiocarpa* 叶绿体长读长方法验证  
**数据平台 / Platform:** Oxford Nanopore Technologies（ONT）  
**报告版本 / Version:** v1.0  
**报告日期 / Date:** 2026-08-11  
**状态 / Status:** EXPERIMENTAL — engineering and ONT method validation complete; production transfer pending

---

## 摘要 / Abstract

本报告记录 organelle-auth M3 植物长读长路线从“PMAT2 全背景优先”纠正为“参考优先招募、目标子集组装、结构证据验证”的设计、实现与真实数据验证结果。纠正前的路线将约 2 Gb 浅层植物 WGS 长读长背景直接送入 PMAT2/NextDenovo，因其依赖全基因组 seed-depth 假设而把核基因组覆盖度错误地放在关键路径上。纠正后的路线首先利用可信叶绿体参考序列宽松招募完整长 reads，再依据目标深度、参考广度、关键连接支持及污染代理指标进行实验门控，随后用 Flye 对富集子集进行初步组装和一次候选引导的补救招募，最后执行正式组装、参考/M1/原始 reads 三重结构验证；PMAT2 `-p 0` 仅作为同输入对照，不参与主路线决策。

真实 ONT 数据 `SRR38978847` 在固定 2,000,000,000 bp 处理预算下，最终招募 14,786 条完整 reads、122,132,426 bp，估计叶绿体目标深度 594.65×，参考广度 100%。Flye 最终得到 2 条 contig（104,098 bp 和 96,046 bp），总长 200,144 bp，接近 200,540 bp 的 `PZ405204.1` 参考；参考坐标并集覆盖 200,521/200,540 bp，最佳比对 identity 为 99.714%。M1 二代 GetOrganelle 结果中 `PZ405204.1:96371..134285` 的约 38 kb IR 缺口由 `contig_1` 跨越，并获得 37 条独立 ONT reads 的双侧结构支持，结论为 `closed`。

本次运行 21/21 个 Nextflow 进程完成，工程路线和 ONT 方法验证通过。但最终序列仍为 2 条 contig，不能声称已经获得完整单一环状叶绿体；本地 PMAT2 命令不可用，因此对照结果为 `WARN + COMPARATOR_ASSEMBLY_FAILED`；路线始终输出 `decision=NOT_APPLICABLE`，不进入 `IDENTIFY` 或 `DECISION_ENGINE`。CycloneSEQ 转移、生产阈值标定及中药材真伪判定仍待真实配对数据完成。

This report documents the correction of the organelle-auth M3 plant long-read route from a PMAT2 whole-background-first approach to a reference-first, target-subset assembly and structural-evidence workflow. Under a deterministic 2.0-Gbp processing budget, the real ONT run recruited 14,786 complete reads totaling 122.13 Mb and achieved an estimated plastome depth of 594.65× with 100% reference breadth. Flye produced two contigs totaling 200,144 bp. Independent alignments and 37 spanning ONT reads supported closure of the previous ~38-kb M1 IR gap. The workflow completed 21/21 processes, but it did not produce a single circular plastome, a successful PMAT2 comparator assembly, a CycloneSEQ transfer result, or an authentication decision.

---

## 1. 报告目的与范围 / Purpose and Scope

### 1.1 报告目的

本报告用于：

1. 说明 M3 植物长读长流程实际完成了什么；
2. 解释每一步工具、参数和科学设计依据；
3. 固化真实 ONT 样本的输入、输出、校验和与运行证据；
4. 区分工程成功、组装成功、结构闭合、完整环化和真伪判定；
5. 为后续 CycloneSEQ 转移验证和 production policy 标定提供基线。

This report provides a reproducible technical baseline for the corrected M3 workflow and clearly separates engineering completion from biological and production claims.

### 1.2 纳入范围

- 植物长读长 `long_read_pilot` 路线；
- ONT 公共数据 `SRR38978847`；
- 与同项目二代数据 `SRR38978846` 的实际 M1 GetOrganelle 结果对照；
- `PZ405204.1` 叶绿体参考序列；
- 固定 2 Gb 处理预算；
- 参考优先招募、Flye 主组装、PMAT2 `-p 0` 对照、结构证据和 homopolymer 误差谱。

### 1.3 明确不在本次结论中的内容

- 不组装整个植物核基因组；
- 不把 ONT 结果冒充 CycloneSEQ 结果；
- 不做生产阈值标定；
- 不输出中药材真伪判断；
- 不声称得到单条完整环状叶绿体；
- 不声称 PMAT2 对照已经成功；
- 不用约 2 Gb 原始输入量代替叶绿体生物学充分性判断。

---

## 2. 科学问题与原路线缺陷 / Scientific Question and Previous Design Defect

### 2.1 真正需要回答的问题

浅层植物 WGS 数据中的核心问题不是“核基因组达到了多少倍覆盖”，而是：

> 数据中是否存在足量、覆盖充分、能跨越关键结构连接的叶绿体长分子，并且这些分子是否足以支持可靠的叶绿体候选组装？

植物核基因组可以是数百 Mb 到数 Gb。约 2 Gb 长读长对核基因组可能只有约 1×，但叶绿体是高拷贝细胞器，其有效深度可以达到数百倍。本次数据正是如此：核背景很浅，但叶绿体目标深度达到约 594.65×。

### 2.2 旧 PMAT2-first 路线的问题

旧路线的数据流为：

```text
浅层全基因组 ONT 数据
  -> PMAT2/NextDenovo 全背景纠错
  -> 按全基因组 seed depth 判断
  -> 核覆盖不足时停止或消耗大量资源
```

主要问题包括：

- 把核基因组覆盖度错误地当作叶绿体任务的充分性指标；
- 在目标 reads 尚未富集前处理整个背景，增加时间和内存消耗；
- 对不同核基因组大小的物种不公平；
- 可能把完全足够的细胞器数据错误判定为不足；
- PMAT2 的全背景纠错阶段成为无法绕开的单点失败。

### 2.3 修正后的原则

修正后的路线遵循五项原则：

1. **参考优先但不做严格 reference copying**：使用宽松比对降低漏招募；
2. **提取完整分子**：参考命中只确定 read ID，不截断 read；
3. **目标证据门控**：按叶绿体深度、广度和结构支持判定是否值得组装；
4. **一次受控补救**：用初步候选找回参考偏倚造成的遗漏，但禁止无限迭代；
5. **结构证据优先**：程序退出码、总长度或接近参考均不能替代独立结构证据。

---

## 3. 流程总体架构 / Workflow Architecture

```text
约 2 Gb ONT FASTQ
        |
        v
输入存在性/非空/格式与固定预算校验
        |
        v
生成四个叶绿体环状参考旋转版本
        |
        v
minimap2 宽松比对到参考旋转集合
        |
        v
按 aligned bases/query fraction/divergence 筛选 read ID
        |
        v
从原始 FASTQ 提取完整 reads
        |
        v
叶绿体目标证据门控
        |
        v
Flye 初步组装
        |
        v
全部预算 reads -> 初步候选：一次补救招募
        |
        v
pass 1 + pass 2 read ID 合并去重
        |
        v
最终叶绿体富集 reads 子集
        |                         \
        v                          v
Flye 最终主组装             PMAT2 -p 0 对照
        |                         |
        +------------+------------+
                     v
参考、M1 anchor、完整长 reads 回贴结构验证
                     |
                     v
EXPERIMENTAL evidence only / decision=NOT_APPLICABLE
```

主实现位于：

- `subworkflows/local/plant_long_read_reference_first/main.nf`
- `assets/policies/plant-long-read-reference-first/experimental-v0.1.json`
- `assets/policies/plant-long-read-reference-first/production-v0.1.json`

The long-read route is channel-isolated from short-read identification. Its outputs are published only under `plant_long_read_evaluation` and never feed `IDENTIFY` or `DECISION_ENGINE`.

---

## 4. 输入数据与可追溯性 / Inputs and Provenance

### 4.1 输入清单

| 输入 | 结果 |
|---|---|
| ONT 数据 | `SRR38978847` |
| 配套二代数据 | `SRR38978846` |
| 植物物种 | *Corydalis ophiocarpa* |
| 叶绿体参考 | `PZ405204.1` |
| 参考长度 | 200,540 bp |
| M1 anchor | 真实 GetOrganelle 输出，6 scaffolds，139,697 bp |
| 长读长处理预算 | 2,000,000,000 bp，seed 11 |

### 4.2 文件验证

运行前确认所有 FASTA、参考和 FASTQ 文件存在且非空；ONT gzip 通过 `pigz -t`，并能被 `seqkit stats` 解析为 FASTQ。

| 文件证据 | 数值 |
|---|---:|
| 输入 reads | 234,066 |
| 输入碱基 | 2,002,472,632 bp |
| 平均 read 长度 | 8,555.2 bp |
| 最大 read 长度 | 150,493 bp |
| 输入压缩文件大小 | 2,026,829,691 bytes |
| ONT 输入 SHA-256 | `76203ec06e2f8c94155dcd696d2b5052c30c629dfdfc15e51830d690aef57490` |
| 参考 SHA-256 | `a300e1ba69903c88a2d9ac02f0163092e89fab854093047af3784e094114625b` |
| M1 anchor SHA-256 | `c933858a9399c06806e90c23d0312624dd53d52e2edb1bba8cdaa937f353556b` |

### 4.3 抽样与预算原则

本项目默认对二代和三代数据进行约 2 GB/2 Gb 的可重复抽样或处理预算控制：二代 R1/R2 必须成对抽样，三代按 read 整体抽样；记录固定 seed、抽样比例、输入/输出大小和 checksum。全量数据只有在显式要求时才进入分析。

The 2-Gbp value is a reproducible processing budget, not a biological sufficiency threshold. Biological eligibility is determined later from target-specific evidence.

---

## 5. 分步工具、参数与设计依据 / Tools, Parameters, and Rationale

### 5.1 固定输入预算：`LR_BUDGET_FASTQ`

**输入：** ONT FASTQ、实验 policy。  
**关键参数：** `target_bases=2000000000`，`seed=11`。  
**输出：** 预算内 FASTQ、预算 manifest、版本信息。

本次从 234,066 条 reads 中保留 233,787 条，共 2,000,164,198 bp。预算的作用是控制计算规模并保证重复运行一致，不用于判断数据科学上是否足够。

### 5.2 环状参考预处理：`LR_PREPARE_REFERENCE`

参考 `PZ405204.1` 拓扑声明为 circular，生成四个 0-based 旋转：

```text
0, 50135, 100270, 150405
```

环状分子的 FASTA 起点是人为定义的。跨越原点的真实 read 在单一线性参考上可能形成分裂比对。四个固定旋转减少原点偏差，同时通过 coordinate map 把结果统一投影回标准 `PZ405204.1` 坐标。

### 5.3 第一轮宽松招募：`LR_MAP_MINIMAP2`

使用 minimap2 2.26-r1175：

```bash
minimap2 -x map-ont -c --cs=long --secondary=yes -N 20 -p 0.5
```

| 参数 | 作用与设计理念 |
|---|---|
| `-x map-ont` | 使用 ONT 长读长预设 |
| `-c` | 输出 CIGAR，供结构和 homopolymer 分析 |
| `--cs=long` | 保留详细碱基差异 |
| `--secondary=yes` | 保留 IR 重复区等多重命中证据 |
| `-N 20` | 最多保留 20 个次要比对 |
| `-p 0.5` | 允许较弱但可能真实的次要比对 |

MAPQ 不能成为唯一过滤条件。叶绿体 IR 的真实 reads 可能因为两个重复拷贝而获得 MAPQ 0；丢弃这些 reads 会系统性损失最关键的结构证据。

### 5.4 招募证据筛选：`LR_SELECT_PAF`

实验阈值：

| 条件 | 数值 |
|---|---:|
| 最小比对长度 | 500 bp |
| 最小 query 比对比例 | 0.10 |
| 最大 divergence | 0.30 |
| 保留类型 | primary、secondary、supplementary |
| MAPQ 是否唯一过滤 | false |

这些阈值故意偏宽，目标是提高召回率。潜在的低特异性通过后续参考广度、深度、结构连接和 recruited/aligned ratio 联合约束，而不是在第一步过早丢弃真实分子。

### 5.5 完整 read 提取：`LR_EXTRACT_READS`

比对只用于确定 read ID；从原始 FASTQ 提取的是完整分子，不是参考命中片段。这保留了命中区外的插入、重排、IR 边界、环状原点和样本特异序列。完整长分子也是后续结构验证的基本证据单位。

### 5.6 叶绿体目标门控：`LR_TARGET_GATE`

实验 policy 门控如下：

| 指标 | 实验阈值 |
|---|---:|
| 最少 recruited reads | 5 |
| 最少 recruited bases | 200,000 bp |
| 最低估计目标深度 | 3.0× |
| 最低参考广度 | 0.50 |
| 最少声明连接支持 reads | 1 |
| recruited/aligned ratio 上限 | 20.0 |

该门控避免仅凭少量局部相似序列就启动组装。`recruited/aligned ratio` 用于发现完整 reads 中非目标部分是否异常膨胀；连接支持用于证明数据含有结构信息。

所有 experimental 数值均是方法验证假设，不是生产阈值。production policy 中相应字段为 `null`，会输出：

```text
INCONCLUSIVE + THRESHOLD_NOT_CONFIGURED
```

### 5.7 Flye 初步组装：`FLYE_PRELIMINARY`

使用 Flye 2.9.6-b1802：

```bash
flye --nano-hq recruited.fastq \
     --genome-size 250k \
     --asm-coverage 50 \
     --iterations 1 \
     --min-overlap 5000
```

参数解释：

- `--nano-hq`：将数据按较高质量 ONT reads 处理；
- `--genome-size 250k`：提供叶绿体量级的上界提示，不代表预期必须为 250 kb；
- `--asm-coverage 50`：限制 Flye 初始 disjointig 阶段的计算负担，不是生物学最低覆盖；
- `--iterations 1`：方法验证阶段控制 polishing 成本；
- `--min-overlap 5000`：强调长 overlap 和结构可靠性。

### 5.8 一次候选引导补救：pass 2

将全部预算内 reads 再比对到初步 Flye 候选，使用相同的 policy 规则筛选完整 reads。此步骤用于找回因参考偏倚而漏掉的样本特异或结构差异 reads。

补救被硬限制为一次：`max_passes=2`。无限循环可能使错误 contig 自我强化并持续招募背景 reads。pass 1 和 pass 2 的 ID 合并后去重，再重新从原始预算 FASTQ 中提取最终完整子集。

### 5.9 Flye 最终组装：`FLYE_FINAL`

最终 Flye 使用合并去重后的子集和相同版本化参数。Flye 是主组装器，其成功与否决定主路线组装状态；PMAT2 对照失败不得覆盖 Flye 主结果。

### 5.10 PMAT2 同输入对照：`PMAT2_SUBSET_COMPARATOR`

固定命令：

```bash
PMAT autoMito -i final-recruited.fastq -t ont -x 0 -p 0
```

关键约束：

- `-p 0` 禁止原有全背景纠错路径；
- 与 Flye 使用完全相同的最终子集 checksum；
- 角色固定为 `EXPERIMENTAL_COMPARATOR`；
- 对照失败只产生结构化 WARN，不使主路线失败；
- 全背景 PMAT2 默认关闭，不能作为浅层数据的静默 fallback。

### 5.11 结构验证：`LR_STRUCTURAL_EVIDENCE`

结构验证包含：

1. Flye candidate 对标准参考；
2. Flye candidate 对真实 M1 GetOrganelle anchor；
3. PMAT2 candidate 对标准参考（若存在）；
4. 最终 recruited reads 回贴到 Flye candidate。

assembly alignment 参数为：

```bash
minimap2 -x asm5 -c --cs=long --secondary=yes -N 20 -p 0.5
```

报告 candidate 长度、contig 数、参考坐标覆盖、identity、orientation、gap/conflict、环状原点支持、IR 边界支持及跨缺口独立 read ID。这样可防止把“assembler 正常退出”或“总长度接近参考”错误解释为结构闭合。

### 5.12 Homopolymer 分析：`LR_HOMOPOLYMER`

方法在 M1 anchor 上识别 maximal homopolymer runs，再通过固定 minimap2 CIGAR 投影到 Flye candidate。统计 callable denominator、run-length delta、插入、缺失、替换和无法投影区间。该方法不使用简单数组位置逐位对齐，避免因 indel 导致后续坐标整体错位。

---

## 6. 真实 ONT 结果 / Real ONT Results

### 6.1 最终招募结果

| 指标 | 结果 |
|---|---:|
| pass 1 完整 reads | 14,784 |
| pass 1 碱基 | 122,124,762 bp |
| pass 2 新增 reads | 2 |
| 最终完整 reads | 14,786 |
| 最终子集碱基 | 122,132,426 bp |
| 最终子集 SHA-256 | `93f4fd3bc3969e5d4d3577870b32f4a63d99ddc57a325f84403d7f089531f3c8` |
| 目标比对碱基 | 119,250,856 bp |
| 估计目标深度 | 594.6487× |
| 参考广度 | 1.0 |
| 中位 eligible divergence | 0.05077776 |
| recruited/aligned ratio | 1.02416 |
| 环状原点支持 | 609 read IDs |
| M1 gap 左/右边界支持 | 882 / 937 read IDs |
| 最终 gate | `ELIGIBLE_EXPERIMENTAL` |

约 2.0 Gb 背景数据被缩小为约 122.1 Mb 叶绿体富集子集，约占预算输入的 6.1%。第二轮只增加 2 条 reads，表明参考轮已捕获几乎全部符合条件的 reads，补救没有出现异常扩张。

### 6.2 Flye 最终组装

| 指标 | 结果 |
|---|---:|
| 状态 | PASS |
| contig 数 | 2 |
| contig 1 | 104,098 bp |
| contig 2 | 96,046 bp |
| 总长度 | 200,144 bp |
| N50 | 104,098 bp |
| 平均 Flye coverage | 约 595× |
| 参考长度 | 200,540 bp |

总长与参考仅相差 396 bp，但仍然是两个 contig。因此，“序列内容接近完整”和“形成单一闭合环状分子”必须分别报告。

### 6.3 参考结构一致性

| 指标 | 结果 |
|---|---:|
| 参考坐标并集覆盖 | 200,521 / 200,540 bp |
| 最佳比对 span | 104,321 bp |
| 最佳比对 identity | 0.9971434 |
| 比对记录 | 2 |
| 方向 | 2 条均为正向 |
| 跨记录 conflict bases | 17 bp |
| 跨记录 gap bases | 519 bp |

参考并集覆盖接近 100%，说明两个 contig 合计覆盖了几乎全部参考内容。但两个独立比对记录和两个 contig 仍不允许声明完整环化。

### 6.4 M1 约 38 kb IR 缺口

M1 实际二代组装缺口定义为：

```text
PZ405204.1:96371..134285
```

真实结果：

- `contig_1` 跨越整个缺口；
- 对应候选坐标约为 0-based `99..37957`；
- 37 条独立 ONT reads 按 policy flank 要求跨越该区间；
- 结构结论为 `closed`。

该结论由 candidate-reference alignment 与独立 read-back evidence 联合支持，不是从 Flye `PASS`、总长度或 circular 标签推断。

### 6.5 PMAT2 对照

| 字段 | 结果 |
|---|---|
| 状态 | WARN |
| reason code | `COMPARATOR_ASSEMBLY_FAILED` |
| exit code | 127 |
| tool version | `UNAVAILABLE` |
| comparator assembly | 无 |
| Flye vs PMAT2 | `comparator_not_assessable` |

本地运行环境中不存在可执行的 `PMAT` 命令。因此本次不能评价 PMAT2 和 Flye 谁更优，只能证明主路线在对照不可用时仍能诚实地产生结构化结果。

### 6.6 Homopolymer 结果

| 指标 | 结果 |
|---|---:|
| anchor run records | 337 |
| callable | 327 |
| unliftable | 10 |
| callable run bases | 1,175 |
| run-length delta 0 | 315 |
| delta -1 | 11 |
| delta -3 | 1 |
| substitutions | 0 |
| deleted run bases | 14 |
| inserted run bases | 0 |

在可评估区间中，主要误差表现为少量同聚物长度低估；该结果只适用于当前 ONT/M1 对齐，不可直接外推到 CycloneSEQ。

---

## 7. 运行性能与资源 / Runtime and Resources

完整 v4 运行完成 21/21 个进程。主要耗时如下：

| 阶段 | Wall time | Peak RSS |
|---|---:|---:|
| 2G-base 固定预算 | 3m 08s | 23.6 MB |
| pass 1 minimap2 | 3m 32s | 2.9 GB |
| pass 1 筛选 | 13.7s | 2.4 GB |
| 初步 Flye | 14m 21s | 5.9 GB |
| rescue mapping | 1m 00s | 2.9 GB |
| 最终 Flye | 13m 03s | 5.7 GB |
| reads 回贴 candidate | 53.9s | 2.4 GB |
| 结构证据 | 2.6s | 344.4 MB |

总运行时间约 37 分钟。两次 Flye 合计约 27 分钟，是主要耗时来源。流程没有组装完整核基因组；Flye 实际处理的是约 122.1 Mb 富集子集。第一次 Flye 用于生成补救候选，第二次对最终子集给出正式结果。

---

## 8. 工程验证 / Engineering Validation

### 8.1 T1 helper tests

8/8 PASS，覆盖：

- 环状参考旋转和 quarantine；
- MAPQ 0/secondary evidence；
- 完整 read 提取；
- 两轮 read ID 合并去重；
- production-null 门控；
- full-background route guard；
- IR closure 判定；
- CIGAR-based homopolymer lifting。

### 8.2 T2 集成约束

- full-background PMAT2 guard 关闭；
- PMAT2 comparator 与主路线隔离；
- Flye 和 PMAT2 记录相同最终子集 SHA-256；
- 长读长 subworkflow 无 channel 通向 `IDENTIFY` 或 `DECISION_ENGINE`。

### 8.3 nf-test 与 T3

- 受影响的 nf-test：2/2 PASS；
- M3 stub：21 个进程全部完成，但 stub 不计作生物学成功；
- 非 stub synthetic T3：21/21 PASS；
- synthetic gate：440 recruited reads、21.9408× target depth；
- synthetic 组装诚实地产生 3 contigs 和 `not_closed`，证明测试不会强制阳性结论；
- PMAT2 不可用时产生结构化 WARN。

---

## 9. 验收矩阵 / Acceptance Matrix

| 验收项 | 状态 | 证据与解释 |
|---|---|---|
| 参考优先长读长路线 | 通过 | 21/21 processes complete |
| 固定约 2 Gb 预算 | 通过 | seed 11；2,000,164,198 bp |
| 完整 read 招募 | 通过 | 14,786 reads；122,132,426 bp |
| 叶绿体目标门控 | 通过（实验） | 594.65×；breadth 1.0；`ELIGIBLE_EXPERIMENTAL` |
| Flye 主组装 | 通过 | 2 contigs；200,144 bp |
| M1 38 kb 缺口闭合 | 通过 | contig 跨越 + 37 independent reads |
| 完整单一环状叶绿体 | 未通过 | 最终仍为 2 contigs |
| PMAT2 对照组装 | 未通过 | PMAT executable unavailable；exit 127 |
| Flye/PMAT2 科学比较 | 不可评估 | 无 PMAT2 candidate |
| ONT homopolymer 基线 | 通过 | 337 records；327 callable |
| CycloneSEQ 转移 | 待真实数据 | `PENDING_REAL_DATA` |
| production 阈值 | 未配置 | production policy 全 null |
| 真伪鉴定 | 不适用 | `decision=NOT_APPLICABLE`；不接 IDENTIFY |

---

## 10. 深度科学解释 / Scientific Interpretation

### 10.1 为什么核基因组 1× 不妨碍本次叶绿体组装

核基因组大小只决定 2 Gb 对核背景的大致覆盖。叶绿体在细胞中具有多拷贝，因此同一份浅层 WGS 可以同时表现为核覆盖很低、叶绿体覆盖极高。当前估计叶绿体深度约 594.65×，已经远高于组装需求。故不应为达到核基因组 10× 或 45× 而盲目增加数据量。

### 10.2 为什么近 100% 参考覆盖仍不能叫完整环化

参考坐标并集覆盖回答的是“候选序列合计包含多少参考内容”；完整环化回答的是“这些内容是否连接成一个方向和重复结构均明确的闭合分子”。两个 contig 可以合计覆盖几乎 100% 的参考，但其连接关系仍可能因大型 IR 重复无法唯一确定。

### 10.3 38 kb gap closed 与 complete plastome 的区别

`closed` 只针对 M1 预先声明的 `96371..134285` 缺口。该区域有候选 contig 连续跨越和 37 条独立 reads 支持，因此可以闭合。完整 plastome 还要求两个最终 contig 的连接和环状拓扑得到独立证据，目前尚未满足。

### 10.4 参考优先路线的偏倚

宽松阈值、四个环状旋转、secondary/supplementary 保留、完整 read 提取和一次候选补救均可降低参考偏倚，但不能完全消除。若真实样本含有参考完全缺失的大段新序列，第一轮可能仍无法招募；若候选没有包含该区域，第二轮也无法恢复。因此 production 前仍需在多物种、多距离参考和结构变异样本上验证召回率。

### 10.5 潜在非目标招募

核基因组中可能存在叶绿体来源插入片段，其他细胞器也可能存在同源区域。完整 read 宽松招募提高召回的同时可能引入这些序列。当前使用 breadth、depth、junction support、recruited/aligned ratio 和 read-back 结构一致性降低风险，但尚不等同于完成核插入确证或全部污染分类。

---

## 11. 风险与局限 / Risks and Limitations

1. **单样本、单平台限制：** 当前真实验证仅为 ONT 公共样本。
2. **参考距离限制：** 本次存在高度可用的同物种/近缘参考，不能代表无参考或远距离参考场景。
3. **拓扑未完全解决：** 两个 contig 尚未连接成单一环状分子。
4. **PMAT2 环境缺失：** 无法完成同子集算法对照。
5. **production policy 未标定：** 当前实验阈值不能直接用于真伪鉴定。
6. **参考偏倚残留：** 完全新颖的结构或大插入可能漏招募。
7. **细胞器/核插入混淆：** 尚未实现专门的核插入确证模块。
8. **homopolymer 可评估区有限：** 结果依赖 M1 anchor 的可对齐区间。
9. **CycloneSEQ 未验证：** ONT 的 read length、错误谱和 coverage 行为不能直接外推。

---

## 12. 下一阶段建议 / Recommendations

### 12.1 最高优先级：CycloneSEQ 配对转移验证

准备 2–3 个已知正品植物样本，每个样本要求来自同一份 DNA：

- 二代数据约 2 GB（R1+R2 合计，保持配对）；
- CycloneSEQ 长读长约 2 Gb；
- 具有可追溯物种鉴定或凭证；
- 保存原始数据和固定 seed 抽样结果。

对每个样本比较：

- reference-first 招募率；
- 目标 depth/breadth；
- Flye contig 数和总长；
- 二代 gap closure；
- junction-spanning read 数；
- ONT 与 CycloneSEQ homopolymer delta；
- 不同参考距离下的召回能力。

### 12.2 PMAT2 对照环境

在独立、固定版本的容器中安装并验证 PMAT2，保留 `-p 0`，不得重新启用浅层全背景纠错。记录容器 digest、PMAT2 版本、命令、输入 checksum 和输出状态。

### 12.3 两 contig 拓扑诊断

建议检查：

- Flye assembly graph；
- 两个 contig 端点在参考和 IR 上的位置；
- 是否存在跨两个 contig 端点的原始长 reads；
- read 端部质量和长度分布；
- IR 两拷贝是否存在可区分的变异；
- 是否可在不强制 reference scaffolding 的情况下得到唯一连接。

只有获得独立跨端点 reads 或等价结构证据后，才能考虑报告完整环化。

### 12.4 production policy 标定

production 阈值应根据多样本分布标定，不应直接复制当前实验值。至少需要估计：

- 不同物种/样本的 target depth 和 breadth 分布；
- 阳性样本 junction support 下限；
- 低拷贝或降解样本的降级范围；
- 参考距离与 divergence 的关系；
- recruited/aligned ratio 的正常与异常分布；
- 假阳性背景和核插入风险。

### 12.5 保持 2 GB/2 Gb 默认预算

继续把约 2 GB 二代和约 2 Gb 三代作为默认处理预算，而不是覆盖度硬阈值。若目标门控不足，应先报告真实 target evidence，再决定增加数据，而不是因为核基因组大就自动提高到全量。

---

## 13. 最终结论 / Final Conclusion

本次 M3 修正成功解决了旧路线把浅层 WGS 当作完整核基因组组装输入的问题。参考优先招募把约 2.0 Gb 背景压缩到约 122.1 Mb 叶绿体富集子集，Flye 在约 37 分钟内完成两轮受控组装，得到总长 200,144 bp 的两个候选 contig。参考比对显示序列内容接近完整，且 37 条独立 ONT reads 支持 M1 约 38 kb IR 缺口闭合。

可正式支持的结论是：

> **参考优先植物长读长路线工程验证通过；ONT 方法验证通过；M1 约 38 kb IR 缺口闭合得到独立长读长支持。**

不能支持的结论是：

> **尚未得到单一完整环状叶绿体；PMAT2 对照尚未成功；CycloneSEQ 转移和 production 阈值仍未完成；本路线没有输出中药材真伪判定。**

The corrected route is scientifically aligned with shallow organelle WGS analysis: it evaluates target-specific evidence rather than nuclear-genome depth. It is ready to serve as the ONT engineering baseline for matched CycloneSEQ transfer experiments, but it is not yet a production authentication workflow.

---

## 14. 证据与文件索引 / Evidence and File Index

| 内容 | 路径 |
|---|---|
| 主 subworkflow | `subworkflows/local/plant_long_read_reference_first/main.nf` |
| 实验 policy | `assets/policies/plant-long-read-reference-first/experimental-v0.1.json` |
| production policy | `assets/policies/plant-long-read-reference-first/production-v0.1.json` |
| 参考 metadata | `assets/long_read_pilot/plant-corydalis-ont-v0.1/reference-metadata.json` |
| 原验证文档 | `openspec/changes/plant-long-read-pmat2-pilot/VALIDATION-plant-lr.md` |
| 现行规范 | `openspec/specs/plant-long-read-analysis/spec.md` |
| 真实输出根目录 | `/home/iris-hp/corydalis_validation/out_lr_reference_first_v4/` |
| 最终 target metrics | `plant_long_read_evaluation/lr_gate_final_merged/SRR38978847.final.target-metrics.json` |
| 结构证据 | `plant_long_read_evaluation/lr_structural_evidence/SRR38978847.structural-evidence.json` |
| homopolymer 证据 | `plant_long_read_evaluation/lr_homopolymer/SRR38978847.homopolymer-spectrum.json` |
| Flye 最终状态 | `plant_long_read_evaluation/flye_final/SRR38978847.final.flye-status.json` |
| PMAT2 对照状态 | `plant_long_read_evaluation/pmat2_subset_comparator/SRR38978847.pmat2-comparator-status.json` |

---

## 15. 术语表 / Glossary

| 术语 | 含义 |
|---|---|
| processing budget | 为控制计算规模设定的输入量，不代表生物学最低数据量 |
| reference-first recruitment | 先用参考寻找目标 reads，再对目标子集组装 |
| complete-read extraction | 按命中 read ID 提取完整原始分子，而非截取比对片段 |
| target depth | 相对于细胞器目标长度估计的有效覆盖 |
| reference breadth | 至少被一个合格比对覆盖的参考坐标比例 |
| IR | Inverted Repeat，叶绿体大型倒置重复区 |
| candidate-guided rescue | 用初步候选再招募一次可能被参考漏掉的 reads |
| read-back evidence | 把原始 reads 回贴到候选，验证结构连接 |
| `ELIGIBLE_EXPERIMENTAL` | 仅满足实验 policy，可继续方法验证，不代表 production 合格 |
| `NOT_APPLICABLE` | 本路线不产生真伪判定 |
| `PENDING_REAL_DATA` | 必须等待指定真实数据后才能完成的验收项 |
