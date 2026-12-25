*Security Digest — 2026-12-25*
Verdict: 3 actively exploited (KEV), 2 to schedule, 0 to monitor. _Sources: KEV, GH Advisory, EPSS_

*PATCH TODAY*
- [CVE-2026-146888](https://nvd.nist.gov/vuln/detail/CVE-2026-146888) — Mitel MiCollab AWV · KEV Dec 18 · CISA deadline Dec 21 OVERDUE 4d · EPSS 0.038 · CVSS 9.0
  Unauth OS cmd injection via conference ID in AWV component. Any caller with a valid conference ID can run commands as the web server. Active exploitation confirmed.
  → upgrade MiCollab to ≥10.3 HF1 (10.3.0.105) and redeploy.

- [CVE-2026-152079](https://nvd.nist.gov/vuln/detail/CVE-2026-152079) — Acronis Backup (cPanel/WHM plugin) · KEV Dec 18 · CISA deadline Jan 1 · EPSS 0.035 · CVSS ~8.0
  OS cmd injection in cPanel plugin → local privilege escalation to root. Active exploitation confirmed by CISA.
  → apply Acronis Backup vendor patch; isolate backup servers.

- [CVE-2026-138442](https://nvd.nist.gov/vuln/detail/CVE-2026-138442) — ServiceNow AI Platform · KEV Dec 22 · CISA deadline Dec 25 TODAY (overdue) · EPSS 0.031 · CVSS 9.3
  Unauthenticated sandbox escape via unsafe reflection; run arbitrary code on instance. Limited exploitation confirmed by ServiceNow.
  → apply KB3241765 (Dec 2026 ServiceNow patch) immediately.

*PATCH THIS WEEK*
- [CVE-2026-145459](https://nvd.nist.gov/vuln/detail/CVE-2026-145459) — Apple iOS and iPadOS · KEV Dec 22 · CISA deadline Dec 25 TODAY (overdue) · EPSS 0.018 · CVSS ~8.0
  Malicious SQLite database processed during backup → SQL injection → arbitrary code execution. Active exploitation in the wild.
  → update iOS/iPadOS via Settings → General → Software Update.

- [GHSA-cj6c-8r52-wgg4](https://github.com/advisories/GHSA-cj6c-8r52-wgg4) — AbstractIntegratedModule (pip) · CVSS 9.2 · EPSS pending · no public PoC
  P2P socket deserializes pickle data before verifying signature; unauth attacker with socket access gets RCE.
  → upgrade abstract-integrated-module to ≥0.8.2.
