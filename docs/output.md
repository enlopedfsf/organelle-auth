# enlopedfsf/organelleauth: Output

## Introduction

This document describes the outputs actually produced by the implemented routes of `enlopedfsf/organelleauth`.

> [!NOTE]
> MultiQC aggregation is **not** wired in `workflows/organelleauth.nf` (`multiqc_report` is emitted as an empty channel), and `FastQC` is not used (short-read QC uses `fastp`). Machine-readable status JSONs conforming to [`assets/schema_status.json`](../assets/schema_status.json) are the primary per-sample outputs.

## Canonical output and report locations

The fixed local launcher ([`scripts/run_organelleauth_fixed.sh`](../scripts/run_organelleauth_fixed.sh)) publishes runs under `runs/output/`:

```text
runs/output/
├── pipeline_info/
│   ├── execution_report_latest.html
│   ├── execution_timeline_latest.html
│   ├── execution_trace_latest.txt
│   ├── pipeline_dag_latest.html
│   ├── params_latest.json
│   └── software_versions.yml
├── plant_sr_assembly/<sample_id>/
│   ├── <sample_id>.assembly_qc.status.json
│   └── <sample_id>.identify.status.json        # when analysis_mode=identify
├── animal_sr_assembly/<sample_id>/
│   └── <sample_id>.assembly_qc.status.json
├── animal_sr_identify/<sample_id>/             # when analysis_mode=identify
│   └── <sample_id>.identify.status.json
└── plant_long_read_evaluation/                 # isolated experimental pilot outputs
```

Nextflow task scratch and resume data are kept separately in `runs/work/`. Technical reports generated for project review remain in `docs/reports/`, and frozen audit evidence remains in `docs/evidence/`.

## Pipeline overview

The main workflow ([`workflows/organelleauth.nf`](../workflows/organelleauth.nf)) routes samples explicitly from `samplesheet.csv` (`DATA-006`) into the following implemented stages:

- [Short-read QC (`QC_SHORT`)](#short-read-qc-qc_short) - Read trimming and filtering with `fastp`
- [Plant short-read assembly & QC](#plant-short-read-assembly--qc) - `GetOrganelle` + `minimap2` read-back + status emission
- [Animal short-read assembly & QC](#animal-short-read-assembly--qc) - Mitochondrial read baiting + `MitoFinder` + read-back + `NUMT_RISK_SCREEN`
- [Identification (`IDENTIFY`)](#identification-identify) - Reference-pack alignment, callable-region/diagnostic-site evaluation, and `DECISION_ENGINE`
- [Plant long-read pilot (experimental)](#plant-long-read-pilot-experimental) - Isolated reference-first recruitment, `Flye` subset assembly, and structural/homopolymer evidence
- [Standalone M4 hybrid evaluation (`m4_hybrid.nf`)](#standalone-m4-hybrid-evaluation-m4_hybridnf) - Separate polishing comparison entrypoint (`CANDIDATE` ceiling only)
- [Pipeline information](#pipeline-information) - Nextflow execution reports and software versions

### Short-read QC (`QC_SHORT`)

Shared by both plant and animal short-read routes using `fastp`. Cleaned reads feed downstream assembly and read-back QC; raw/trimmed QC artifacts follow the process `publishDir` convention under `fastp/` unless excluded.

### Plant short-read assembly & QC

<details markdown="1">
<summary>Output files</summary>

- `plant_sr_assembly/<sample_id>/`
  - `<sample_id>.assembly_qc.status.json`: Stage `assembly_qc` contract JSON (`decision=NOT_APPLICABLE`, `assembly_grade=DRAFT`/`NOT_APPLICABLE`).
  - Staged plastome/nrDNA assembly FASTA, GFA graph, and read-back BAM/depth/flagstat summaries.

</details>

Assembles plastome (`embplant_pt`) and optional nrDNA (`embplant_nr`) targets with `GetOrganelle`, maps clean reads back with `minimap2 -x sr`, and evaluates depth/flagstat via `samtools`.

### Animal short-read assembly & QC

<details markdown="1">
<summary>Output files</summary>

- `animal_sr_assembly/<sample_id>/`
  - `<sample_id>.assembly_qc.status.json`: Stage `assembly_qc` contract JSON (`decision=NOT_APPLICABLE`), carrying `NUMT_RISK_SUSPECTED` warnings when triggered.
  - Staged mitogenome assembly, MitoFinder annotation/info, and read-back BAM/depth/flagstat summaries.

</details>

Extracts mitochondrial-like reads against bait references, assembles with `MitoFinder` (`-o 5 --megahit` default), runs read-back alignment, and executes `NUMT_RISK_SCREEN` (coverage heterogeneity + multi-mapping screening signal, not confirmation).

### Identification (`IDENTIFY`)

<details markdown="1">
<summary>Output files</summary>

- `plant_sr_assembly/<sample_id>/<sample_id>.identify.status.json` (plant)
- `animal_sr_identify/<sample_id>/<sample_id>.identify.status.json` (animal)

</details>

Triggered only for short-read samples with `analysis_mode=identify`. Loads the declared `reference_pack_id`, aligns the assembled organelle sequence to the reference, evaluates callable regions and diagnostic sites, and emits `AUTHENTIC` / `NON_AUTHENTIC` / `INCONCLUSIVE` via `DECISION_ENGINE`. When `policy_pack_id` leaves thresholds null (such as production-null packs), `DECISION_ENGINE` emits `INCONCLUSIVE` with `THRESHOLD_NOT_CONFIGURED`.

### Plant long-read pilot (experimental)

<details markdown="1">
<summary>Output files</summary>

- `plant_long_read_evaluation/<process>/`: Recruitment manifests, target-gate statuses, `Flye` subset assembly, structural/IR-closure evidence, and homopolymer run-length spectra.

</details>

Runs `PLANT_LONG_READ_REFERENCE_FIRST` when `analysis_mode=long_read_pilot`, `taxon_group=plant`, and long reads are present. Outputs are isolated from `IDENTIFY` and `DECISION_ENGINE`. Per `DECISIONS.md` D4, `PMAT2` (`pmat2_subset_comparator`) is retired (`DROP`) and disabled by default in policy (`COMPARATOR_DISABLED`).

### Standalone M4 hybrid evaluation (`m4_hybrid.nf`)

Executed via `nextflow run m4_hybrid.nf` (not imported by `workflows/organelleauth.nf`). Publishes arm outputs, lifted core BEDs, held-out edit ledgers, and `.metrics.json` records under `m4_hybrid_evaluation/`. All candidates are capped at `assembly_grade=CANDIDATE`, `status=INCONCLUSIVE`, and `decision=NOT_APPLICABLE`.

### Pipeline information

<details markdown="1">
<summary>Output files</summary>

- `pipeline_info/`
  - Nextflow reports: `execution_report_*.html`, `execution_timeline_*.html`, `execution_trace_*.txt`, `pipeline_dag_*.html` (or `.dot`/`.svg`).
  - `params_*.json`: Parameters used by the pipeline run.
  - `software_versions.yml`: Versions collected from executed processes.

</details>

[Nextflow](https://docs.seqera.io/platform-cloud/reports/overview) generates execution traces and resource usage reports for reproducibility and debugging.
