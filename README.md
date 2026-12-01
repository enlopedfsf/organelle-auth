# enlopedfsf/organelleauth

[![Open in GitHub Codespaces](https://img.shields.io/badge/Open_In_GitHub_Codespaces-black?labelColor=grey&logo=github)](https://github.com/codespaces/new/enlopedfsf/organelleauth)
[![GitHub Actions CI Status](https://github.com/enlopedfsf/organelleauth/actions/workflows/nf-test.yml/badge.svg)](https://github.com/enlopedfsf/organelleauth/actions/workflows/nf-test.yml)
[![GitHub Actions Linting Status](https://github.com/enlopedfsf/organelleauth/actions/workflows/linting.yml/badge.svg)](https://github.com/enlopedfsf/organelleauth/actions/workflows/linting.yml)[![Cite with Zenodo](http://img.shields.io/badge/DOI-10.5281/zenodo.XXXXXXX-1073c8?labelColor=000000)](https://doi.org/10.5281/zenodo.XXXXXXX)
[![nf-test](https://img.shields.io/badge/unit_tests-nf--test-337ab7.svg)](https://www.nf-test.com)

[![Nextflow](https://img.shields.io/badge/version-%E2%89%A525.10.4-green?style=flat&logo=nextflow&logoColor=white&color=%230DC09D&link=https%3A%2F%2Fnextflow.io)](https://nextflow.io/)
[![nf-core template version](https://img.shields.io/badge/nf--core_template-4.1.0-green?style=flat&logo=nfcore&logoColor=white&color=%2324B064&link=https%3A%2F%2Fnf-co.re)](https://github.com/nf-core/tools/releases/tag/4.1.0)
[![run with conda](https://img.shields.io/badge/run%20with-conda-3EB049?labelColor=000000&logo=anaconda)](https://docs.conda.io/en/latest/)
[![run with docker](https://img.shields.io/badge/run%20with-docker-0db7ed?labelColor=000000&logo=docker)](https://www.docker.com/)
[![run with singularity](https://img.shields.io/badge/run%20with-singularity-1d355c.svg?labelColor=000000)](https://sylabs.io/docs/)
[![Launch on Seqera Platform](https://img.shields.io/badge/Launch%20%F0%9F%9A%80-Seqera%20Platform-%234256e7)](https://cloud.seqera.io/launch?pipeline=https://github.com/enlopedfsf/organelleauth)

## Introduction

**enlopedfsf/organelleauth** is a Nextflow bioinformatics pipeline (built on the nf-core template skeleton) for organelle genome authentication of traditional Chinese medicinal (TCM) materials.

> [!IMPORTANT]
> **Project status**: This repository is an **auditable system under active development, not a validated production authentication tool**. All candidate assemblies are capped at `assembly_grade=CANDIDATE`, `status=INCONCLUSIVE`, and `decision=NOT_APPLICABLE` for reference-building claims until the open release blockers (`TOPOLOGY_INCONCLUSIVE`, `CYCLONESEQ_PENDING_REAL_DATA`, `PRODUCTION_THRESHOLDS_NOT_CONFIGURED`) are resolved (`DECISIONS.md` D6). MultiQC aggregation is not wired (`multiqc_report` is empty), and the planned `VALIDATE` entry workflow is not yet implemented.

Currently implemented routes:

1. **Plant short-read route** (`workflows/organelleauth.nf`):
   - `QC_SHORT` (`fastp`) → `PLANT_SR_ASSEMBLY` (`GetOrganelle` for `embplant_pt` / `embplant_nr`) → `ASSEMBLY_QC` (`minimap2` read-back + `samtools` depth/flagstat) → `EMIT_ASSEMBLY_QC_STATUS`.
   - When `analysis_mode=identify`, feeds read-only evidence into the shared `IDENTIFY` subworkflow (`LOAD_REFERENCE_PACK` → `ALIGN_ASSEMBLY_TO_REFERENCE` → `EVALUATE_CALLABLE_REGIONS` ∥ `EVALUATE_DIAGNOSTIC_SITES` → `DECISION_ENGINE` → `EMIT_IDENTIFY_STATUS`). Uncalibrated production thresholds emit `INCONCLUSIVE` / `THRESHOLD_NOT_CONFIGURED`.
2. **Animal short-read route** (`workflows/organelleauth.nf`):
   - Shares `QC_SHORT` (`fastp`) → `ANIMAL_SR_ASSEMBLY` (multi-reference mitochondrial read baiting + `MitoFinder`) → `ANIMAL_ASSEMBLY_QC` + `NUMT_RISK_SCREEN` → `EMIT_ANIMAL_ASSEMBLY_QC_STATUS`.
   - `NUMT_RISK_SCREEN` emits a screening signal (`NUMT_RISK_SUSPECTED`), not a confirmatory diagnosis. When `analysis_mode=identify`, routes into the shared `IDENTIFY` subworkflow via an isolated output root (`animal_sr_identify/`).
3. **Plant long-read pilot route** (`PLANT_LONG_READ_REFERENCE_FIRST`, isolated experimental):
   - Reference-first recruitment → target gate → `Flye` subset assembly → structural and homopolymer evidence. Outputs remain isolated under `plant_long_read_evaluation/` and never enter `IDENTIFY` or `DECISION_ENGINE`. `PMAT2` was retired as `DROP` (`DECISIONS.md` D4) and is disabled by default (`pmat2_comparator.enabled = false`).
4. **M4 hybrid reference build** (`m4_hybrid.nf`, standalone entrypoint):
   - Evaluates polishing arms (`Polypolish`, `bcftools` consensus) on frozen inputs against held-out reads (`CANDIDATE` ceiling only).

### Repository navigation

| Topic                                  | Location                                                                                                                 |
| -------------------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| Operating rules & agent contract       | [`AGENTS.md`](AGENTS.md)                                                                                                 |
| Current behavioral specifications      | [`docs/SPEC.md`](docs/SPEC.md) & [`docs/specs/`](docs/specs/)                                                            |
| Architecture & policy decisions (ADRs) | [`DECISIONS.md`](DECISIONS.md) & [`docs/decisions/`](docs/decisions/)                                                    |
| Frozen experiment & audit evidence     | [`docs/evidence/`](docs/evidence/)                                                                                       |
| Tool & hypothesis registries           | [`registries/tools.yaml`](registries/tools.yaml), [`registries/hypotheses.yaml`](registries/hypotheses.yaml)             |
| Input / status contracts               | [`assets/schema_input.json`](assets/schema_input.json), [`assets/schema_status.json`](assets/schema_status.json)         |
| Policy packs & reason codes            | [`policies/`](policies/), [`assets/policies/`](assets/policies/), [`assets/reason_codes.yaml`](assets/reason_codes.yaml) |

## Usage

> [!NOTE]
> If you are new to Nextflow and nf-core, please refer to [this page](https://nf-co.re/docs/get_started/environment_setup/overview) on how to set up Nextflow. Make sure to verify your local environment with `-profile test` or the T0/Python contract tests before running on real data.

Prepare a CSV samplesheet following [`assets/schema_input.json`](assets/schema_input.json) (all 12 header columns are defined by §4.1; truth/expected-taxon columns are strictly forbidden by `DATA-003`):

```csv
sample_id,analysis_mode,taxon_group,targets,short_reads_1,short_reads_2,long_reads,specimen_role,dna_integrity,reference_pack_id,policy_pack_id,batch_id
SAMPLE_PT_01,identify,plant,plastome;nrdna,/path/to/R1.fastq.gz,/path/to/R2.fastq.gz,,routine_test,,tcm-plant-example-v0.1,tcm-plant-engineering-test,BATCH_01
SAMPLE_MT_01,reference_build,animal,mitome,/path/to/R1.fastq.gz,/path/to/R2.fastq.gz,,reference_candidate,unknown,,tcm-animal-production-null,BATCH_01
```

Run the main workflow directly with Nextflow:

```bash
nextflow run . \
   -profile <docker/singularity/...> \
   --input samplesheet.csv \
   --outdir runs/output
```

Or use the canonical local launcher (resolves `runs/input/samplesheet.csv`, `runs/output/`, and `runs/work/` relative to the repository root, and fails fast if the samplesheet is missing or empty):

```bash
bash scripts/run_organelleauth_fixed.sh -profile docker
```

See [`docs/output.md`](docs/output.md) for the actual output directory layout produced by each route.

> [!WARNING]
> Please provide pipeline parameters via the CLI or Nextflow `-params-file` option. Custom config files including those provided by the `-c` Nextflow option can be used to provide any configuration _**except for parameters**_; see [docs](https://nf-co.re/docs/running/run-pipelines#using-parameter-files).

## Credits

enlopedfsf/organelleauth was originally written by enlopedfsf.

## Contributions and Support

If you would like to contribute to this pipeline, please see the [contributing guidelines](docs/CONTRIBUTING.md) and [`AGENTS.md`](AGENTS.md).

## Citations

An extensive list of references for the tools used by the pipeline can be found in the [`CITATIONS.md`](CITATIONS.md) file.

This pipeline uses code and infrastructure developed and maintained by the [nf-core](https://nf-core.re) community, reused here under the [MIT license](https://github.com/nf-core/tools/blob/main/LICENSE).

> **The nf-core framework for community-curated bioinformatics pipelines.**
>
> Philip Ewels, Alexander Peltzer, Sven Fillinger, Harshil Patel, Johannes Alneberg, Andreas Wilm, Maxime Ulysse Garcia, Paolo Di Tommaso & Sven Nahnsen.
>
> _Nat Biotechnol._ 2020 Feb 13. doi: [10.1038/s41587-020-0439-x](https://dx.doi.org/10.1038/s41587-020-0439-x).
