# nf-core Version and Pipeline List Evidence — 2026-08-22

## Commands

```bash
nf-core --version
nf-core pipelines list --sort-by release
nf-core pipelines list --sort release
```

## Output summary

- `nf-core --version`: `nf-core/tools version 4.1.0`; executable `/home/iris-hp/miniconda3/bin/nf-core`.
- `--sort-by release`: CLI rejected the option and suggested `--sort`.
- `--sort release`: CLI accepted the option but the remote request failed with an SSL
  handshake timeout through the configured proxy.

## Verdict

Local version evidence: `PASS`. Full remote pipeline list archive: `BLOCKED`, classification
`operational` (proxy/remote handshake). The CLI option mismatch is a tooling-interface issue,
not a pipeline design failure. No list output was silently treated as complete.
