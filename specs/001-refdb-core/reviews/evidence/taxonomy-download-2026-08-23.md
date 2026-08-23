# Taxonomy Snapshot Download Evidence — 2026-08-23

## Command

```bash
curl -fL --max-time 120 https://ftp.ncbi.nlm.nih.gov/pub/taxonomy/taxdump.tar.gz -o /tmp/herbauth-taxonomy/taxdump.tar.gz
sha256sum /tmp/herbauth-taxonomy/taxdump.tar.gz
```

## Output summary

The download completed from the official NCBI FTP URL. Observed file size was 78,039,242
bytes. Observed SHA-256:

```text
9dd8a5a76cef57b7685d1ce1719ab08d9679365ca46a36d8c3299b8a633025bb
```

Owner-approved repository hash:

```text
282039aafa6b5294a11b2685174fd6faf63c7a1a309d907bc5952c23ad02c286
```

## Verdict

`BLOCKED` — classification `other / approved snapshot mismatch`. URL reachability and download
are operationally PASS, but the observed bytes do not match the approved content-addressed
snapshot. Owner must select which hash/date to govern before taxonomy Gate P can PASS.
