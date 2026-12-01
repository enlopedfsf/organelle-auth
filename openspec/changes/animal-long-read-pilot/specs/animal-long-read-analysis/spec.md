## Purpose

Define an isolated experimental animal long-read pilot that evaluates reference-first mitogenome assembly, junction closure, D-loop retention, and NUMT-oriented evidence without producing an authentication decision.

## ADDED Requirements

### Requirement: Experimental isolation and verified evidence inputs

The animal long-read route SHALL run only for explicitly declared `taxon_group = animal`, `targets` containing `mitome`, long-read platform, pilot policy, and compatible specimen/reference identifiers. Before any QC, recruitment, or assembly process starts, it MUST verify that the long-read input is non-empty and readable, the CM084263 reference sequence and metadata are non-empty and compatible, and the frozen M2-① `DRAFT` scaffold plus its status/evidence record are non-empty and internally consistent. Missing, empty, corrupt, or incompatible required evidence MUST fail preflight without a public-reference or de novo fallback (DATA-005, DATA-006, SCI-001).

#### Scenario: Complete compatible pilot inputs

- **WHEN** the sample explicitly declares the animal mitome pilot and supplies readable long reads, compatible CM084263 assets, and the frozen M2-① scaffold/status
- **THEN** preflight emits a versioned manifest with paths, sizes, checksums, accessions, sample identifiers, platform, and provenance
- **AND** downstream experimental QC may start

#### Scenario: Required FASTA or evidence input is unusable

- **WHEN** the CM084263 FASTA, M2-① scaffold, status record, or long-read file is missing, empty, corrupt, or provenance-incompatible
- **THEN** the route fails before launching QC, recruitment, or assembly and names the invalid input
- **AND** it does not substitute another reference, public database, short-read result, or full-background de novo route

### Requirement: Reproducible bounded long-read input and descriptive QC

The default real-data pilot SHALL derive a deterministic approximately 2 GB long-read subsample from the preserved source file and SHALL record the selection method, fixed random seed, sampling fraction, source/output byte sizes, read counts, base counts, checksums, and tool versions. The 2 GB budget MUST be labeled a reproducible processing budget rather than a biological sufficiency threshold. QC SHALL report read count, total bases, read N50, length distribution, and quality distribution without conflating read N50 with extracted-DNA fragment distribution; uncalibrated quality or length thresholds MUST remain experimental-policy values and MUST NOT become production defaults (ENG-POL-001, ENG-POL-002, HYP-DNA-001, TEST-005).

#### Scenario: Default pilot subsample is reproducible

- **WHEN** the same source file, seed, fraction, and tool version are used twice
- **THEN** both manifests report the same selected-read identity/count, bases, sizes, and output checksum
- **AND** the original full dataset remains unchanged

#### Scenario: Processing budget is insufficient

- **WHEN** the bounded input does not produce adequate target evidence under the experimental policy
- **THEN** the route reports `INCONCLUSIVE` with measured yield and reason codes
- **AND** it does not silently switch to the full dataset or reinterpret 2 GB as a validated biological cutoff

### Requirement: D-loop-aware reference-first recruitment

The route SHALL recruit complete long-read records with sensitive alignments against versioned CM084263 circular rotations and the declared animal reference set, preserving primary, secondary, supplementary, and MAPQ-0 evidence needed to audit repeats, NUMT ambiguity, D-loop coverage, and candidate junctions. Mapping quality alone MUST NOT exclude a read. A versioned experimental gate SHALL report recruited reads/bases, reference breadth, depth, alignment spans, D-loop evidence, ambiguous-mapping classes, and junction support before assembly; unconfigured production thresholds SHALL remain null and cannot authorize assembly (SCI-001, SCI-005, ENG-POL-001, ENG-POL-002, TEST-004).

#### Scenario: D-loop-divergent read is retained by broader evidence

- **WHEN** a complete read has weak or absent alignment in the D-loop but policy-eligible alignment to conserved mitogenome sequence or another declared reference rotation
- **THEN** the complete read remains eligible for the recruited subset and its alignment classes are recorded
- **AND** a single-reference D-loop dropout cannot silently remove it

#### Scenario: MAPQ-0 evidence remains auditable

- **WHEN** a read has MAPQ 0, secondary, or supplementary mitogenome alignments
- **THEN** those alignments are retained in copy-aware recruitment/junction evidence and reported separately from uniquely mapping evidence
- **AND** they are not counted as independent unique support without explicit read-identity deduplication

### Requirement: Flye primary assembly and PMAT2 issue gate

An eligible recruited subset SHALL be assembled with Flye as the primary `EXPERIMENTAL` route using animal-long-read settings supplied by the versioned pilot policy. PMAT2 MUST NOT run while GitHub Issue #10 is open or lacks a completed recorded FIX/DROP decision. If Issue #10 resolves FIX, a later implementation may enable PMAT2 only as an `EXPERIMENTAL_COMPARATOR` on the identical recruited subset under its pinned runtime contract; if it resolves DROP, the route SHALL preserve the drop rationale and omit the comparator. No branch may promote either assembler or parameter value to a production default (SCI-001, ENG-POL-001, REL-001).

#### Scenario: Issue 10 remains open

- **WHEN** the pilot runs while Issue #10 is open or its decision record is incomplete
- **THEN** Flye may run after target-evidence eligibility but PMAT2 is not invoked
- **AND** status reports `PMAT2_BLOCKED_ISSUE_10` rather than a biological comparator result

#### Scenario: Primary assembly fails

- **WHEN** Flye fails or emits no non-empty candidate assembly
- **THEN** the route preserves QC/recruitment evidence and reports the assembly failure as `INCONCLUSIVE`
- **AND** it does not use PMAT2, CM084263, or the M2-① scaffold as a silent replacement candidate

### Requirement: Junction, terminal-gap, and topology evidence

Each non-empty candidate SHALL be aligned independently to CM084263.1 and the frozen M2-① `DRAFT` scaffold. The route SHALL report aligned span, identity, conflicts, candidate rotation, terminal-gap correspondence, D-loop coverage, circularization hypotheses, and copy-aware independent reads spanning each proposed junction. The M2-① approximately 70 bp terminal/junction gap SHALL be classified as `closed`, `not_closed`, or `not_assessable` with coordinates and read identifiers. Whole-mitogenome topology SHALL remain `INCONCLUSIVE` unless a later separately governed qualification defines and satisfies sufficient topology evidence; assembly circularity flags or reference concordance alone are insufficient (SCI-001, SCI-005, TEST-004, TEST-005).

#### Scenario: M2 terminal gap has independent spanning evidence

- **WHEN** a candidate bridges the M2-① terminal-gap coordinates and independent complete reads span both candidate/reference junction flanks
- **THEN** the gap evidence may be reported `closed` with lifted coordinates, deduplicated read identifiers, alignment classes, and commands
- **AND** the report does not convert that local closure into a terminal authentication or unconditional whole-genome topology claim

#### Scenario: Junction evidence is ambiguous

- **WHEN** proposed junction support consists only of duplicated alignments, MAPQ-0 copies that cannot be assigned, reference-derived sequence, or insufficient flank span
- **THEN** the corresponding gap/topology result is `not_assessable` or `INCONCLUSIVE` with explicit reasons
- **AND** no sequence is forced into a circular representation

### Requirement: Long-read NUMT-oriented evidence remains a risk screen

The route SHALL evaluate long-read mappings and candidates for NUMT-oriented signals including competing nuclear-like or off-target alignments, abnormal depth or breakpoint patterns, discordant flanks, duplicated support, coding disruption where assessable, and disagreement with the M2-① scaffold/reference. It SHALL distinguish uniquely supportive reads from ambiguous MAPQ-0/secondary/supplementary evidence and MUST label the result as risk screening rather than NUMT confirmation when no governed nuclear-genome context is available. A NUMT risk signal MUST NOT alone produce `AUTHENTIC` or `NON_AUTHENTIC` (SCI-001, SCI-003, SCI-005).

#### Scenario: Ambiguous multi-mapping raises a risk signal

- **WHEN** candidate support is dominated by ambiguous multi-mapping, duplicated read identities, discordant flanks, or incompatible breakpoint evidence
- **THEN** the route emits a versioned NUMT-risk reason code and the underlying alignment/read evidence
- **AND** the result remains research evidence with no authentication decision

#### Scenario: No observed risk is not confirmation of absence

- **WHEN** the screened long-read evidence contains no configured NUMT-risk signal
- **THEN** the report states that no signal was observed under the declared inputs and policy
- **AND** it does not claim that NUMTs are absent without nuclear-genome-backed confirmation

### Requirement: Non-decision status, validation, and platform separation

Every pilot stage SHALL emit versioned machine-readable status/evidence plus full command, software/container digest, CPU, peak memory, wall time, disk use, input/output sizes, and reason codes. Final ONT pilot output MUST remain `EXPERIMENTAL`, set `decision = NOT_APPLICABLE`, and MUST NOT enter `IDENTIFY`, `DECISION_ENGINE`, or terminal authentication outputs. The validation record SHALL distinguish measured ONT results from pending work, keep CycloneSEQ as `PENDING_REAL_DATA`, and leave the closed M3 plant values (`topology: INCONCLUSIVE`, `IR gap: CLOSED`) unchanged. T1 SHALL cover module contracts and failure inputs, T2 routing/isolation, T3 a bounded synthetic route, and T4 only the real-data work actually executed (SCI-003, TEST-001, TEST-004, TEST-005, REL-001).

#### Scenario: ONT pilot completes

- **WHEN** all configured animal ONT pilot stages finish and evidence records validate
- **THEN** final status is experimental with `decision = NOT_APPLICABLE` and links to all evidence/provenance records
- **AND** CycloneSEQ remains `PENDING_REAL_DATA` and no IDENTIFY/DECISION channel receives pilot output

#### Scenario: Validation scope is reported honestly

- **WHEN** the change is evaluated for archive or release evidence
- **THEN** only executed T1-T4 checks are marked complete and missing real CycloneSEQ or nuclear-context NUMT work remains pending
- **AND** neither the separate topology experiment backlog nor the existing M3 plant conclusions are rewritten by this change
