# F1a Pharmacopoeia Manifest Review — 2026-08-13

## Verdict

`GATE S PASS / GATE P BLOCKED`

The former 60-row flat draft was not a valid taxon manifest. It has been replaced by a
many-to-many pharmacopoeia input package. Structural, scope, taxonomy-snapshot, and
evidence checks pass; the Owner approved the C3 fixture replacement on 2026-08-13.
Owner verification and four explicit taxonomy decisions remain open.

## Edition and source evidence

- Legal baseline: Chinese Pharmacopoeia 2025, Volume I.
- Effective date: 2025-10-01, per NMPA/NHC Announcement No. 29 (2025).
- Official announcement:
  https://www.gov.cn/zhengce/zhengceku/202503/content_7015682.htm
- Official Volume-I directory:
  https://www.gov.cn/zhengce/zhengceku/202503/P020250326411104895580.pdf
- Monograph-origin text was transcribed from the 2025 mirror recorded per material. The
  mirror is discovery evidence, not governance authority; every material remains
  `TRANSCRIBED_PENDING_OWNER` until checked against a lawfully held edition.

## Corrections applied

1. Split medicinal materials from legal biological origins.
2. Captured all enumerated multi-origin clauses and preserved open genus-level clauses.
3. Removed fungal Poria from the F1a core and retained it in the exclusion audit.
4. Moved goat from the pharmacopoeia material list to the Saiga adulteration relation.
5. Normalized names against the pinned local NCBI taxdump while preserving original names.
6. Added a reduced-plastome completeness profile for *Gastrodia elata*.
7. Replaced the fungal golden pair with *Panax ginseng / P. notoginseng*; the Owner
   approved this C3 change on 2026-08-13 and F1a Scope remains unchanged.
8. Corrected the saffron/safflower paper DOI from the previously recorded, incorrect
   `10.1016/j.foodchem.2017.02.132` to `10.1016/j.foodchem.2017.02.136`.

## Validation evidence

- 58 selected monographs: 49 plant and 9 animal.
- All 58 names occur in the official 2025 Volume-I directory.
- All 58 transcription URLs fetched successfully and matched the expected monograph title.
- 98 material-origin mappings; unique `(material_id, origin_ordinal)` constraint passes.
- Every material has at least one origin; all origin foreign keys resolve.
- 89 unique species/infraspecies taxids are normalized as `EXACT` or `SYNONYM`.
- 98 mappings reproduce against the pinned NCBI Taxonomy files according to their declared
  normalization status.
- No fungal taxon occurs in the in-scope material/origin package.
- Five evidence relations have both taxids and directly supporting DOI records.
- Relation citations and Gate-4 separability are distinct evidence layers: every release
  still has to produce its own whole-reference fixed-difference result.
- Project rank `VARIETY` is validated explicitly against NCBI provider rank `varietas`.
- TSV structural assertions, YAML parse, and `git diff --check` pass.

## Open decisions

1. Owner verification of all 58 monographs against the legally held 2025 Volume-I text.
2. Executable species list for the open `Taraxacum` clause, or explicit Owner approval of
   its `UNRESOLVED_GROUP` gap disposition.
3. Executable species list for the open `Dendrobium` clause, or explicit Owner approval of
   its `UNRESOLVED_GROUP` gap disposition.
4. Resolution of `Taraxacum borealisinense` with no exact NCBI match, or explicit Owner
   approval of its `UNRESOLVED_NAME` gap disposition.
5. Owner approval or rejection of proposed `Dioscorea polystachya` taxid 55575 for the
   pharmacopoeial Chinese-yam usage of `Dioscorea opposita`.

Gate S re-passed after the C3 decision was explicitly approved. Gate P MUST remain
`BLOCKED` until the five open decisions and the Plan's independent C2/toolchain
preconditions are closed.
