## Why

M2 produced a real short-read `DRAFT` mitogenome and a governed CM084263 reference, but the project has not yet tested whether independent animal long reads can resolve its approximately 70 bp terminal/junction gap or strengthen NUMT screening. A separate experimental pilot is needed now because `SRR27841065` is locally available, while the closed M3 plant conclusions must remain unchanged and animal evidence must not enter authentication decisions (SCI-001, SCI-003, SCI-005).

## What Changes

- Add an isolated, explicitly `EXPERIMENTAL` animal long-read route for *Whitmania acranulata* using the local ONT dataset `SRR27841065`, CM084263.1, and the frozen M2-① `WTM_NORMAL` `DRAFT` scaffold as independent evidence inputs.
- Require preflight checks for non-empty, readable long reads, CM084263 reference/metadata, and M2-① anchor/status; disclose the same-BioProject circularity limitation instead of treating CM084263 agreement as independent biological validation (DATA-005, DATA-006, SCI-001).
- Prepare a deterministic approximately 2 GB long-read subsample for the default pilot budget, preserving the full source file and recording the fixed seed, sampling fraction, read/base counts, byte sizes, and checksums. This processing budget is not a biological sufficiency threshold (ENG-POL-001, HYP-DNA-001).
- Use reference-first sensitive recruitment with complete-read retention, multi-reference/rotated-reference support, and D-loop-aware evidence retention. Report MAPQ-0, secondary, and supplementary alignments rather than excluding them solely by mapping quality.
- Run Flye only on the recruited subset as the primary experimental assembler. PMAT2 remains disabled while GitHub Issue #10 is open and may become a comparator only after that issue records and completes its FIX/DROP decision; it remains `EXPERIMENTAL` in either case.
- Compare the Flye candidate against CM084263.1 and the frozen M2-① scaffold, with explicit circular/junction-spanning read evidence, D-loop coverage, terminal-gap resolution, and NUMT-oriented long-read evidence. Preserve ambiguity as `INCONCLUSIVE` and never force circularization or gap filling (SCI-005).
- Emit versioned QC, recruitment, assembly, junction, NUMT-risk, resource, and provenance records. All ONT outputs remain research evidence with `decision = NOT_APPLICABLE`; they MUST NOT enter `IDENTIFY` or `DECISION_ENGINE`. CycloneSEQ remains `PENDING_REAL_DATA` (SCI-003, TEST-001, TEST-004, TEST-005, REL-001).

Out of scope: any modification to the closed M3 plant result (`topology: INCONCLUSIVE`, `IR gap: CLOSED`); the queued but unproposed `topology-resolution-experiments`; CycloneSEQ execution or transfer qualification; production thresholds; PMAT2 repair/drop work owned by Issue #10; hybrid polishing; nuclear-genome-backed NUMT confirmation; and any terminal authentication call. Those items remain in their existing milestone/change or require separate future changes.

## Capabilities

### New Capabilities

- `animal-long-read-analysis`: Experimental animal long-read preflight, deterministic subsampling, D-loop-aware reference-first recruitment, Flye subset assembly, junction/topology/NUMT evidence, and non-decision validation reporting.

### Modified Capabilities

- None.

## Impact

- Adds an isolated animal long-read local workflow/subworkflow, policy and samplesheet/schema fields, status/reason-code records, tests, and a real-data validation report.
- Reuses but does not mutate the CM084263 reference pack or the frozen M2-① short-read outputs.
- Reads the existing 21.3 GB compressed ONT source and derives a reproducible approximately 2 GB pilot input; no full-data default is introduced.
- Adds a hard PMAT2 readiness gate tied to Issue #10 without changing tool admission status or the existing plant route.
