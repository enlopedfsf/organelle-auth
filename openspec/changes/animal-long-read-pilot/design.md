## Context

The existing animal workflow has governed CM084263 and a frozen M2-① `WTM_NORMAL` `DRAFT` anchor, but no isolated long-read experimental path. The design must preserve the current plant M3 decision and prevent research evidence from entering `IDENTIFY` or `DECISION_ENGINE` (see proposal and animal-long-read-analysis spec).

## Goals / Non-Goals

**Goals:**

- Add a manifest-driven, fail-fast animal long-read pilot with explicit provenance and reproducible bounded input.
- Keep recruitment, assembly, junction, D-loop, and NUMT evidence auditable, including MAPQ-0 and non-primary alignments.
- Make Flye the only currently runnable assembler and encode the Issue #10 PMAT2 gate.
- Emit non-decision validation records suitable for nf-test and real-data review.

**Non-Goals:**

- No changes to plant routes, production thresholds, authentication decisions, CycloneSEQ, or the reference pack.
- No full-data default, forced circularization, hybrid polishing, or nuclear-genome NUMT confirmation.

## Decisions

1. **Separate workflow entry and policy namespace.** Add an animal-long-read pilot branch selected only by explicit `taxon_group=animal`, `targets=mitome`, platform, and pilot-policy fields. This prevents accidental activation from existing plant samples; a generic auto-detected long-read branch was rejected because it weakens isolation.

2. **Preflight before any process launch.** Resolve and checksum all declared files (source reads, CM084263 sequence/metadata, M2 anchor/status) in one compatibility manifest. Missing or incompatible inputs fail before QC. Public-reference fallback was rejected because it hides provenance errors.

3. **Deterministic input materialization.** Preserve the source file and create a fixed-seed approximately 2 GB compressed-read subset with recorded fraction, counts, byte sizes, checksums, and versions. A fixed byte truncation was rejected because it biases read identity and pairing; a full-data default was rejected for reproducibility and resource control.

4. **Reference-first, complete-read recruitment.** Build CM084263 rotations plus declared references, retain complete reads and all alignment classes, and calculate D-loop/junction evidence with read-identity deduplication. MAPQ filtering as an eligibility rule was rejected because it discards copy-aware ambiguity.

5. **Flye isolation and PMAT2 gate.** Run Flye on the eligible subset only. Resolve Issue #10 from a recorded external decision artifact before permitting PMAT2 as an experimental comparator; otherwise emit `PMAT2_BLOCKED_ISSUE_10`. Treat both outputs as research candidates, never production defaults.

6. **Evidence-only outputs.** Write versioned JSON/TSV/FASTA reports for preflight, subsampling, QC, recruitment, assembly, junction/topology, NUMT risk, resources, and provenance. Set `decision=NOT_APPLICABLE`; downstream decision channels receive no outputs.

## Risks / Trade-offs

- [Same-BioProject circularity] CM084263 agreement is not independent biological validation → record accession/provenance and label the limitation in every validation report.
- [2 GB may lack spanning reads] bounded input can be scientifically inconclusive → report measured yield and `INCONCLUSIVE`; never silently expand to full data.
- [D-loop/NUMT multi-mapping] MAPQ-0 evidence can inflate support → preserve alignment classes and deduplicate by read identity before junction counts.
- [Tool/runtime drift] Flye or samtools changes can alter results → pin versions in the policy/compatibility manifest and retain commands.
- [Issue #10 state changes] PMAT2 eligibility may change independently → require a dated, checksum-able FIX/DROP decision record at runtime.
