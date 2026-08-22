# Network Root-Cause Evidence — 2026-08-22

## Commands

```bash
env | grep -i proxy
curl -sS -o /dev/null -w 'http=%{http_code} time=%{time_total}s\n' https://ftp.ncbi.nlm.nih.gov/ --max-time 30
curl -sS -o /dev/null -w 'http=%{http_code} time=%{time_total}s\n' https://api.ncbi.nlm.nih.gov/datasets/v2/ --max-time 30
curl -sS -o /dev/null -w 'http=%{http_code} time=%{time_total}s\n' https://nf-co.re --max-time 30
```

## Output summary

Proxy variables point to `http://127.0.0.1:10808` for HTTP and HTTPS proxy traffic.

```text
ftp.ncbi.nlm.nih.gov: http=200 time=1.330646s exit=0
api.ncbi.nlm.nih.gov/datasets/v2/: http=404 time=20.029868s exit=0
nf-co.re: http=200 time=2.698331s exit=0
```

The three endpoints are reachable. The API 404 is an HTTP-path response, not an inability to
reach the host. Network root cause is therefore not a general outbound block.

## Verdict

`PASS` for network reachability. No whitelist request is required.
