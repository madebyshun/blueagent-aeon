*Security Digest — 2026-12-23*
Verdict: 1 near-certain exploit (npm/vite), 2 more in KEV this week, 5 to schedule. _Sources: KEV, GH Advisory, EPSS_

*PATCH TODAY*
- [CVE-2026-140097](https://github.com/advisories/GHSA-p4f5-76q4-ffq7) — vite (npm) · CVSS 9.1 · EPSS 0.595 (99th pctile) · no KEV
  Dev server RCE via crafted requests when --host/server.host exposes it to network. Near-certain exploitation.
  → upgrade vite to ≥8.3.7, ≥8.2.5, ≥8.1.7, ≥7.3.8, or ≥6.4.6 today; never expose dev server publicly.

- [CVE-2023-45648](https://nvd.nist.gov/vuln/detail/CVE-2023-45648) — Apache Tomcat · KEV added 2026-12-16 · EPSS 0.278 · CVSS 7.5
  Request smuggling via malformed HTTP trailer headers, exploitable behind reverse proxies. CISA confirmed active exploitation.
  → upgrade Tomcat to ≥10.1.13, ≥9.0.80, or ≥8.5.93 and redeploy.

- [CVE-2026-125615](https://nvd.nist.gov/vuln/detail/CVE-2026-125615) — Six Apart Movable Type · KEV added 2026-12-23 · EPSS 0.264 · CVSS pending
  Unauth OS command injection via mt-wizard.cgi. Added to KEV today, due Dec 26.
  → apply vendor patch; restrict CGI endpoint immediately.

*PATCH THIS WEEK*
- [CVE-2026-86934](https://nvd.nist.gov/vuln/detail/CVE-2026-86934) — Claris FileMaker Server · KEV Dec 16 · EPSS 0.105 · CVSS 9.1
  Privilege header bypass on disabled XML Web Publishing. CISA deadline was Dec 19 (missed).
  → schedule upgrade to FileMaker Server 26.0.3.

- [CVE-2026-131524](https://nvd.nist.gov/vuln/detail/CVE-2026-131524) — Cisco ASA/FTD · KEV Dec 16 · EPSS 0.098 · CVSS 10.0
  Heap overflow → unauth remote code exec on firewall. CISA deadline was Dec 19 (missed).
  → schedule upgrade: apply Cisco PSIRT patch; isolate ASA management plane if delayed.

- [CVE-2026-156441](https://nvd.nist.gov/vuln/detail/CVE-2026-156441) — Quantum CatDV Server · KEV Dec 23 · EPSS 0.008 · CVSS N/A
  Unauth creation of admin accounts. Due Dec 26.
  → schedule upgrade: apply vendor mitigations; restrict web interface.

- [CVE-2026-144980](https://nvd.nist.gov/vuln/detail/CVE-2026-144980) — Six Apart Movable Type · KEV Dec 23 · EPSS 0.008 · CVSS N/A
  Unauth info disclosure via Data API. Due Dec 26.
  → schedule upgrade: patch alongside CVE-2026-125615.

- [CVE-2026-156442](https://nvd.nist.gov/vuln/detail/CVE-2026-156442) — Quantum CatDV Server · KEV Dec 23 · EPSS 0.005 · CVSS N/A
  Auth SQL injection. Due Dec 26.
  → schedule upgrade: apply vendor patch alongside CVE-2026-156441.
