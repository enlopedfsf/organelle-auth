# provenance-and-release Specification

## Purpose

定义每次运行的最小审计包、参考级序列归档清单与发布门禁，使任何正式结论都能从 Requirement ID 追溯到代码、测试、验证记录与 release 资产，并禁止无痕覆盖已发布版本。

## Requirements

### Requirement: 每次运行最小审计包

每次正式运行 SHALL 产出最小审计包，至少包含 input samplesheet、normalized samplesheet、params/configs、pipeline version 与 commit、Nextflow version、tool versions、container digests、reference/policy/compatibility IDs、checksums、trace/timeline/report/DAG、per-sample status JSON、evidence bundle、final report（§16.3）。

#### Scenario: 审计包支持复现与问责

- **WHEN** a formal run completes
- **THEN** the audit bundle contains every artifact required to reproduce and account for the run

### Requirement: 独立版本对象与 Pipeline SemVer

Pipeline、method specification、reference pack、policy pack、Kraken DB、validation dataset/protocol、hypothesis registry、container lock SHALL 各自独立版本化（§16.1）。Pipeline SemVer 规则：MAJOR 对应输入/输出合同或判定含义的不兼容变更，MINOR 对应向后兼容的新路线/报告/工具准入，PATCH 仅限不改科学行为的修复（§16.2）。阈值、诊断位点与判定规则变化 MUST NOT 仅作 PATCH 隐式发布，MUST 升级对应 policy/reference 版本并更新 compatibility manifest（§10.3 / §16.2）。

#### Scenario: 科学变化不隐式 PATCH

- **WHEN** a threshold, diagnostic site, or decision rule changes
- **THEN** the corresponding policy/reference version is bumped
- **AND** the compatibility manifest is updated, rather than shipping as a silent PATCH

### Requirement: 发布门禁与禁止无痕覆盖

正式 release SHALL 仅在受保护的 release qualification workflow 通过且所有强制门禁满足后发布（REL-001）。release tag SHALL 能唯一解析 pipeline commit、`docs/specs/` 基线（行为事实来源）、container lock 与 compatibility manifest（REL-002）。科学行为发生变化时，release notes MUST 列出受影响 Requirement ID、policy/reference 版本与迁移影响（REL-003）。发现发布后科学性缺陷时，MUST 保留原 release、发布撤回或警示说明，并通过新版本修正；MUST NOT 无痕覆盖（REL-004）。

#### Scenario: 缺陷发布不可抹除

- **WHEN** a post-release scientific defect is discovered
- **THEN** the original release is retained with a retraction or warning
- **AND** the fix ships as a new version

### Requirement: compatibility manifest 框架

The system SHALL provide a compatibility manifest framework per §10.3 with fields `compatibility_id`, `pipeline`, `method_spec`, `reference_pack`, `kraken_db`, `policy_pack`, `validation_dataset`. Pipeline, method specification, reference pack, Kraken DB, policy pack and validation dataset SHALL be versioned **independently** and reconciled by `compatibility_id` — they MUST NOT be forced to a single shared version number.

#### Scenario: 独立版本可声明

- **WHEN** a compatibility manifest is authored
- **THEN** each asset carries its own version, reconciled by `compatibility_id`, rather than a single shared version

### Requirement: Stable run report locations

The local pipeline SHALL publish execution reports and parameter provenance under
`runs/output/pipeline_info/` using stable, documented report filenames. The nf-core-owned
parameter dump MAY retain a timestamped filename, provided it remains in that directory and
run identity is retained in its content and Nextflow history.

#### Scenario: Repeated local launch

- **WHEN** compatible runs are launched through the canonical launcher
- **THEN** report locations remain under the canonical report directory and no timestamp-based report tree is created

### Requirement: Non-destructive work-directory policy

The run policy SHALL keep Nextflow task work under `runs/work/` by default, document
explicit legacy-cache resume behavior, and SHALL NOT delete or move existing work or
output data as part of normal setup or launch.

#### Scenario: Legacy resume

- **WHEN** a user explicitly supplies a legacy work directory with `-resume`
- **THEN** the pipeline attempts compatible task reuse without moving or deleting that directory
