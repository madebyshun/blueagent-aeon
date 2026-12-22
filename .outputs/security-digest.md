*Security Digest — 2026-12-22*
Verdict: 3 patch today (2 KEV + EPSS 0.78), 5 this week, 3 to monitor. _Sources: KEV, GH Advisory, EPSS_

*PATCH TODAY*
- CVE-2022-0342 — Zyxel Multiple Firewalls · KEV Dec 16 · EPSS 0.998 · CVSS 9.8
  CGI auth bypass; unauth admin access. Massively exploited (99.8th percentile).
  → patch all Zyxel firewall firmware today.

- [CVE-2026-133968](https://github.com/advisories/GHSA-qc22-rmgc-vg94) — monailabel (pip) <0.8.6 · EPSS 0.782 · CVSS n/a
  Path traversal in datastore upload; arbitrary file write without auth. Exploitation near-certain.
  → upgrade monailabel to ≥0.8.6 and redeploy.

- CVE-2026-138442 — ServiceNow AI Platform · KEV Dec 22 · EPSS 0.016 · CVSS n/a
  Unauth code exec via unsafe reflection; sandbox bypass. CISA deadline Dec 25 (3 days).
  → apply ServiceNow patches per BOD 26-04; deadline critical.

*PATCH THIS WEEK*
- [CVE-2026-143945](https://github.com/advisories/GHSA-x786-6gw9-p85p) — node (npm) 26.0–26.15 · CVSS 9.8 · EPSS 0.177
  V8 JSON parser use-after-free → RCE.
  → schedule upgrade: node → ≥26.15.1.

- [CVE-2026-145650](https://github.com/advisories/GHSA-jg5c-8mvg-5wph) — pnpm (npm) 12.0–12.9 · CVSS 10.0 · EPSS 0.014
  Path traversal in global-virtual-store; writes arbitrary files outside the store.
  → schedule upgrade: pnpm → ≥12.10.0.

- [CVE-2026-86600](https://github.com/advisories/GHSA-q57w-g8rw-8595) — Snowflake SDK (npm/pip/go) · CVSS 8.2 · EPSS n/a
  Workload identity attestation fires before host validation; credential theft.
  → schedule upgrade: snowflake-sdk ≥3.3.0 / snowflake-connector-python ≥4.7.3 / gosnowflake ≥2.2.0.

- [CVE-2026-144776](https://github.com/advisories/GHSA-mc5p-3gj7-h877) — es-toolkit (npm) 1.26–1.52 · CVSS 8.1 · EPSS n/a
  Three template-compiler code-injection sites with attacker-controlled options.
  → schedule upgrade: es-toolkit → ≥1.53.1.

- [CVE-2026-141323](https://github.com/advisories/GHSA-q747-mqgr-4gh7) — better-auth (npm) <1.7.16 · CVSS 8.1 · EPSS n/a
  Phone number claimable before verified; account takeover.
  → schedule upgrade: better-auth → ≥1.7.16.

*MONITOR*
- [GHSA-6454-5x88-m6jw](https://github.com/advisories/GHSA-6454-5x88-m6jw) + [GHSA-j89j-5m6r-cr2q](https://github.com/advisories/GHSA-j89j-5m6r-cr2q) — vm2 (npm) ≤3.12.0 · CVSS 10.0 · no patch
  Two independent host-RCE sandbox escapes; vm2 is unmaintained.
  → migrate to isolated-vm; avoid untrusted code in vm2.

- [GHSA-cj6c-8r52-wgg4](https://github.com/advisories/GHSA-cj6c-8r52-wgg4) — AbstractIntegratedModule (pip) <0.8.2 · CVSS n/a · EPSS 0.010
  Pre-auth pickle deserialization in P2P socket before signature check.
  → track GHSA-cj6c-8r52-wgg4; no patch yet.

- [GHSA-56qh-7rgp-wfgr](https://github.com/advisories/GHSA-56qh-7rgp-wfgr) — mcp-shell-server (pip) ≤1.1.1 · CVSS n/a · no patch
  Allowlisted git enables arbitrary exec via unfiltered -c config keys.
  → track GHSA-56qh-7rgp-wfgr; no patch yet.
