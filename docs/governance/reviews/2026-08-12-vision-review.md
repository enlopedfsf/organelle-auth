# Vision v1.0 Owner Review Evidence

**Date:** 2026-08-12
**Artifact reviewed:** `docs/governance/vision.md`
**Review status:** Findings accepted; revised Vision remains `BLOCKED` pending the Owner's explicit final approval.

## Findings and disposition

1. **Authority conflict:** Vision declared itself LEVEL 1.5, but Constitution R1.2 did not grant it a position. Accepted as a C5 governance finding. Constitution R1.2 now places `Approved Project Vision` between Constitution and Approved Feature Spec; R7.3 defines Vision changes as C3 with Owner approval and downstream impact review.
2. **Long-read boundary was over-absolute:** Reframed as a current v1/v2 product-scope decision rather than a universal scientific claim. Future inclusion requires feasibility evidence and formal Scope change.
3. **Plant mitochondrial wording and decision ID:** Replaced the categorical short-read impossibility claim with the narrower prohibition on complete, unambiguous sample-level structural claims; corrected the reference to DEC-001a.
4. **Quantification bias was under-specified:** Expanded beyond mitochondrial copy number to include organelle copy number, tissue, extraction, processing degradation, library preparation, reference completeness, and mappability; v2 quantification requires calibrated mock mixtures.
5. **Open-set implementation was prematurely selected:** Removed pre-approval of a DNA foundation-model architecture; v2 research remains methodologically open.
6. **Degraded-DNA terminology and failure state:** Replaced "DNA inactivation" with degradation, insufficient effective template, and decision-threshold language; insufficient evidence must remain UNKNOWN or receive an explicitly defined lower-confidence disposition, never a forced authenticity decision.

## Additional governance corrections

- Converted escaped `&gt;` metadata into actual Markdown blockquotes.
- Changed the mission from an unvalidated capability claim to a target bounded by F7 evidence.
- Required each ADR to be written before Gate S of the first affected Feature, rather than during implementation.
- Changed the Vision header from an already-approved claim to `Owner review draft v1.0` until explicit approval is recorded.

## Evidence basis consulted

- Processed herbal-product shotgun validation: https://pmc.ncbi.nlm.nih.gov/articles/PMC10317219/
- High-molecular-weight plant DNA requirements for long-read sequencing: https://pmc.ncbi.nlm.nih.gov/articles/PMC9161206/
- Plant mitogenome assembly with low-coverage HiFi data: https://academic.oup.com/hr/article/11/3/uhae023/7588823
- WGS identification and quantification in pollen mock mixtures: https://pmc.ncbi.nlm.nih.gov/articles/PMC8601920/

## Required next decision

The Owner must read the revised Constitution and Vision and explicitly either:

- approve Vision v1.0, after which its header is changed to `Owner approved v1.0` in a separate approval commit; or
- request further changes, keeping the Vision `BLOCKED` and non-effective.

## Follow-up review: three blocking findings

The final review identified and corrected three consistency issues:

1. The draft now states that it is only a proposed `Approved Project Vision`; the R1.2 authority position becomes effective only after explicit Owner approval.
2. Section 3.5 now requires `UNKNOWN` for insufficient evidence. Any future degraded-confidence scheme must be defined by the affected Feature Spec before use.
3. The former “approved technical decision index” is now a decision index. Each ADR must be written and approved before the Gate S of its first affected Feature before it can be cited as approved.

After these corrections, no further blocking inconsistency was found. The artifact remains `BLOCKED` solely because explicit Owner approval has not yet been recorded.
