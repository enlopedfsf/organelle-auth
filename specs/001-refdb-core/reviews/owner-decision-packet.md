# F1a Owner Decision Packet

**Status**: BLOCKED — D0 PASS; D1 DEFERRED; D2–D5 PASS; technical Gate P preconditions remain open

This packet separates Gate S re-approval from the additional inputs required for Gate P.
An Agent may prepare evidence and proposed dispositions but MUST NOT mark an Owner decision
as approved.

## D0 — C3 diagnostic-fixture replacement (Gate S)

**Proposed decision**: Replace the approved fungal pair *Ophiocordyceps sinensis /
Cordyceps militaris* with the in-scope plastome pair *Panax ginseng / Panax notoginseng*.
F1a Scope remains animal mitochondria plus plant chloroplasts.

**Owner decision**: `PASS — approved by Owner, 2026-08-13`

Approval text:

> 批准 C3 变更：F1a 金标准第 3 对由真菌对 Ophiocordyceps sinensis /
> Cordyceps militaris 替换为范围内的 Panax ginseng / Panax notoginseng；
> F1a Scope 不变；修订后的 Gate S 重新 PASS。

D0 re-passes Gate S. It does not approve the pharmacopoeia package or Gate P.

## D1 — Verify all 58 pharmacopoeia monographs (Gate P)

Use [`pharmacopoeia-owner-verification.tsv`](./pharmacopoeia-owner-verification.tsv).
For every row, compare the proposed material and every origin mapping against a lawfully
held Chinese Pharmacopoeia 2025 Volume-I monograph.

For each row:

1. Record an authoritative page, section, or document locator; a transcription-mirror URL
   is not sufficient.
2. Confirm the monograph identity and every enumerated biological origin, including
   qualifiers and open-set clauses.
3. Set `owner_verification_status` to `PASS`, `FAIL`, `BLOCKED`, or `UNKNOWN` only.
4. Record every mismatch in `discrepancy_notes`; do not silently edit the input manifests.

The package can be promoted from `TRANSCRIBED_PENDING_OWNER` to `OWNER_VERIFIED` only when
all 58 checklist rows are `PASS`, every evidence locator is non-empty, and the summed
`expected_origin_rows` still equals the 98 origin rows in the manifest. Any `FAIL`,
`BLOCKED`, or `UNKNOWN` keeps Gate P blocked.

**Owner decision**: `DEFERRED` — the authoritative 2025 Volume-I text is currently
unavailable. Until completed, pharmacopoeia mappings and related manifest/gap fields are
provisional; any pre-verification release may only use `v1.0.0-rc`.

## D2 — Open Taraxacum clause (Gate P)

The 2025 transcription contains an open legal statement represented as `Taraxacum spp.`.
One convenient species MUST NOT be used to claim coverage for the open set.

- Option A: provide an authoritative executable species list.
- Option B: approve `UNRESOLVED_GROUP` and report one explicit unresolved legal-origin gap.

**Conservative proposal**: Option B until an authoritative closed list exists.

**Owner decision**: `PASS — Option B approved by Owner, 2026-08-14`

## D3 — Open Dendrobium clause (Gate P)

The transcription enumerates four species and also preserves an open “近似种” clause as
`Dendrobium spp.`. The four named species do not exhaust the open legal statement.

- Option A: provide an authoritative executable list for the open clause.
- Option B: approve `UNRESOLVED_GROUP` in addition to the four named species.

**Conservative proposal**: Option B until an authoritative closed list exists.

**Owner decision**: `PASS — Option B approved by Owner, 2026-08-14`

## D4 — Taraxacum borealisinense (Gate P)

The pinned NCBI Taxonomy snapshot contains no exact name match. A guessed taxid or fuzzy
match would make an unsupported biological assertion.

- Option A: provide a curator-verified accepted name and taxid with evidence.
- Option B: approve `UNRESOLVED_NAME` and retain it as an explicit gap.

**Conservative proposal**: Option B for v1.0.0.

**Owner decision**: `PASS — mapping approved by Owner, 2026-08-14`

## D5 — Dioscorea opposita / Chinese-yam nomenclature (Gate P)

The pinned NCBI snapshot records two distinct usages:

- taxid `55575`, *Dioscorea polystachya*: synonym “*Dioscorea opposita* auct., non
  Thunb., 1784”, common names “Chinese yam” and “shan yao”;
- taxid `569628`, *Dioscorea oppositifolia*: synonym “*Dioscorea opposita* Thunb., 1784”.

Therefore a raw-name match to “*Dioscorea opposita*” is not safe. Approval of taxid 55575
requires the Owner to confirm that the pharmacopoeial usage denotes Chinese yam rather than
the strict Thunberg name.

- Option A: approve proposed taxid `55575 / Dioscorea polystachya` with an authoritative
  pharmacopoeial/nomenclatural locator.
- Option B: reject the proposal and provide the correct mapping.
- Option C: retain `CURATOR_REVIEW_REQUIRED`; Gate P remains blocked.

**Owner decision**: `PASS — mapping approved by Owner, 2026-08-14`

## Gate transition

- Gate S re-passed on 2026-08-13 after D0 was explicitly approved and recorded.
- Gate P remains BLOCKED because D1 is `DEFERRED` and the independent technical
  preconditions in the Plan remain open; this does not block F1a implementation start.

## Owner Decision Record — 2026-08-14

The Owner resolved the prior governance conflict as follows:

1. Diagnostic pair 3 remains *Panax ginseng / Panax notoginseng*. The request to restore
   the fungal pair is revoked as stale information and is not a change instruction.
2. Diagnostic pair 4 retains DOI `10.1016/j.foodchem.2017.02.136`. The alternative
   `.132` citation is a transcription error and is void.
3. D1 is now `DEFERRED` pending the Owner's later access to a lawfully held Chinese
   Pharmacopoeia 2025 Volume-I file; formal `v1.0.0` publication remains gated on it.
4. D2 and D3 are approved as `UNRESOLVED_GROUP`: only explicitly named species enter
   confirmed origins; “同属数种/近似种” is `OPEN_GROUP` and is not silently expanded;
   F6 reports detection of another congeneric species as “开放基原组检出”.
5. D4 is approved as the three-layer mapping: original name `Taraxacum borealisinense
   Kitam.`, accepted name `Taraxacum sinicum Kitag.`, taxid `524209`, supported by the
   FOC/Chinese nomenclatural revision and NCBI Taxonomy.
6. D5 is approved as the misuse-name mapping: `Dioscorea opposita Thunb.` (long-standing
   misuse) → `Dioscorea polystachya Turcz., 1837`, taxid `55575`; retain the exact
   qualifier `Dioscorea opposita auct., non Thunb., 1784` and distinguish it from true
   *D. opposita* Thunb. (Indian origin, not Chinese yam).
7. `GENBANK_COMPLETE_CURATED` is approved as the v1 extension tier. It must pass the same
   candidate Gates 1–3, publish only to extension, and never relax `REFSEQ_COMPLETE`
   purity for core.
8. The taxonomy snapshot with archive SHA-256
   `282039aafa6b5294a11b2685174fd6faf63c7a1a309d907bc5952c23ad02c286` is approved for
   governed external storage under `refdb/snapshots/`. The acquisition date is recorded;
   the source URL remains `UNKNOWN` until supplied and therefore remains a Gate P blocker.

## Conditional Owner Approval Record — 2026-08-22

- The Owner conditionally approves all 98 origin mappings across 58 medicinal materials.
- M057 (`Buthus martensii` → `Olivierus martensii`, taxid `34649`) MUST receive an
  executable Gate-1 machine verification with retained evidence before Gate P.
- M031 receives the C0 orthographic-variant annotation `mayuen / ma-yuen`; this does not
  change its taxid, accepted name, scope, or completeness profile.
- Fungal candidates such as the Cordyceps pair may be listed in the first SOP intake
  candidates only; they MUST NOT enter the F1a v1.0.0 release scope.
- M057 Gate-1 continuation is approved: after the accession manifest is frozen, run the
  normal Gate-1 workflow and retain the result. If NCBI does not designate `Olivierus
  martensii` as the accepted name, record it in the synonym layer under the taxonomy
  normalization strategy; this condition is not a failure.

## D1 Deferral Record — 2026-08-22

- D1 is `DEFERRED`, not `PASS` or `FAIL`.
- The Owner will perform final manual comparison against the lawfully held 2025 Volume-I
  text before formal `refdb v1.0.0` publication.
- Required comparison items are original names, legal origins, open-group clauses,
  `Taraxacum borealisinense`, `Dioscorea opposita`, and the M031 orthographic variant.
- Before completion, use only “pending authoritative verification”; do not claim “verified
  against pharmacopoeia”. A pre-verification release is `v1.0.0-rc`.
