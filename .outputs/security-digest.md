*Security Digest — 2026-11-28*
Verdict: 3 actively exploited (KEV), 3 to schedule, 1 to monitor. _Sources: CISA KEV, GH Advisory, EPSS_

*PATCH TODAY*
- [CVE-2026-133469](https://github.com/advisories/GHSA-2r3w-c2vx-fv5g) — xo-server (npm) · KEV 2026-11-25 · EPSS 0.333 · CVSS 9.8
  Empty-object login token bypasses all auth; attackers take admin over Xen Orchestra VM fleets. Actively exploited. No patch yet.
  → block internet exposure; apply CISA BOD 26-04 mitigations immediately.

- [CVE-2026-131914](https://cve.threatint.com/CVE/CVE-2026-131914) — Idunno.AntiCsrf (NuGet) · KEV 2026-11-24 · EPSS 0.042 · CVSS 9.3
  Deserialization/object injection in ASP.NET CSRF library → unauth'd RCE.
  → upgrade Idunno.AntiCsrf to ≥0.9.1.0 and redeploy today.

- [CVE-2026-132224](https://www.bitsight.com/blog/cve-2026-132224-optimizely-third-party-supply-chain-attack) — Optimizely Web Experimentation · KEV 2026-11-24 · EPSS 0.011 · CVSS N/A
  Supply chain: hijacked Optimizely JS snippets delivered crypto-clipper malware to 178 orgs, Nov 16–24. KEV due date was yesterday.
  → audit all Optimizely snippet deployments Nov 16–24; check IOCs via Sophos/Bitsight reports.

*PATCH THIS WEEK*
- [CVE-2026-59726](https://github.com/advisories/GHSA-c4hm-4h84-2cf3) — ruflo (npm, MCP bridge) · CVSS 10.0 · EPSS 0.062
  Unauth'd RCE in default Docker Compose deploy of ruflo MCP bridge. Affects AI agent setups.
  → schedule upgrade: ruflo → ≥3.16.3.

- [CVE-2026-133311](https://stack.watch/vuln/CVE-2026-133311/) — Mitel MiCollab AWV · KEV 2026-11-25 · CVSS ~5.9 · EPSS 0.011
  Predictable session identifiers leak sensitive info; exploited in the wild per CISA.
  → schedule upgrade: MiCollab → ≥10.3.0.19.

- [CVE-2026-64855](https://github.com/advisories/GHSA-859w-52fx-hcm6) — soapbar (pip) · CVSS 8.2 · EPSS 0.002
  Unauthenticated cert forgery bypasses SOAP envelope signature validation.
  → schedule upgrade: soapbar → ≥0.13.0.

*MONITOR*
- [CVE-2026-64670](https://github.com/advisories/GHSA-crj3-q72p-ggqm) — @waline/client (npm) · CVSS 9.3 · EPSS 0.004 · no patch
  Stored XSS via unsanitized comment edit previews; can exfiltrate admin tokens. No fix available.
  → track GHSA-crj3-q72p-ggqm; avoid exposing admin UI; watch for patched release.
