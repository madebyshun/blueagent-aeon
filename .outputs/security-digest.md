*Security Digest — 2026-12-26*
Verdict: nothing urgent today. 2 to schedule. _Sources: KEV, GH Advisory, EPSS_

*PATCH THIS WEEK*
- [CVE-2026-86600](https://github.com/advisories/GHSA-q57w-g8rw-8595) — Snowflake SDKs (npm/pip/go) · CVSS 8.2 · EPSS 0.003 · no public PoC
  Workload identity attestation sent before TLS host validation — MitM can intercept auth tokens during cloud workload handshake.
  → upgrade: snowflake-sdk ≥3.3.0 (npm), snowflake-connector-python ≥4.7.3 (pip), gosnowflake/v2 ≥2.2.0 (go). Note: bare gosnowflake ≤1.19.1 has no patch — migrate to /v2.

- [CVE-2026-85735](https://github.com/advisories/GHSA-56qh-7rgp-wfgr) — mcp-shell-server (pip) · CVSS 7.7 · EPSS 0.013 · no public PoC
  Allowlisted git command permits arbitrary exec via git -c core.gitProxy injection — sandbox bypass.
  → upgrade mcp-shell-server to ≥1.1.2.
