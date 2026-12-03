*Security Digest — 2026-12-03*
Verdict: nothing urgent today. 5 to schedule, 2 to monitor. _Sources: GH Advisory (KEV: no new adds), EPSS_

*PATCH THIS WEEK*
- [CVE-2026-135389](https://github.com/advisories/GHSA-hhpj-h56m-9f2p) — pion/dtls (Go) · CVSS 9.1 · EPSS 0.009
  Auth bypass via premature DTLS 1.2 session caching; affects v2 (no fix) + v3/v4.
  → upgrade to pion/dtls v3 ≥3.1.14 or v4 ≥4.0.0-rc.6; migrate off v2.

- [CVE-2026-14534](https://github.com/advisories/GHSA-m6fh-58r7-x697) + [CVE-2026-14535](https://github.com/advisories/GHSA-cffv-grgg-g429) — fickling (pip) · CVSS 8.4 · EPSS 0.004
  ML pickle safety scanner bypasses: misses dangerous stdlib imports and non-allowlisted MLAllowlist entries; malicious model weights can evade detection.
  → upgrade fickling to ≥0.1.12 (fixes both CVEs).

- [CVE-2026-10055](https://github.com/advisories/GHSA-2m57-xxmh-v696) — @theia/core + @theia/request (npm) · CVSS 8.5 · EPSS 0.003
  SSRF + internal response disclosure via unauthenticated request-service RPC call.
  → upgrade @theia/core and @theia/request to ≥1.73.0.

- [CVE-2026-10054](https://github.com/advisories/GHSA-78g8-vm3p-97c6) — @theia/core + @theia/terminal (npm) · CVSS 8.8 · EPSS 0.002
  WebSocket origin validation bypass → arbitrary terminal command execution.
  → upgrade @theia/core and @theia/terminal to ≥1.73.0.

*MONITOR*
- [GHSA-7w94-hxwm-gg99](https://github.com/advisories/GHSA-7w94-hxwm-gg99) — @waline/client (npm) · CVSS 7.2 · no fix · EPSS 0.003
  Stored XSS via unescaped commenter fields in UserList.
  → track GHSA-7w94-hxwm-gg99; disable UserList or sanitize at render until patched.

- [GHSA-cqhp-ggp7-58qj](https://github.com/advisories/GHSA-cqhp-ggp7-58qj) — pion/dtls v2 (Go) · CVSS 7.4 · no v2 fix · EPSS 0.006
  Auth bypass when client and server share a session store; v2 branch will not be patched.
  → migrate to v3 ≥3.1.14 or v4; v2 is end-of-life for security fixes.
