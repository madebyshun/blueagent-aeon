*Security Digest — 2026-12-24*
Verdict: 3 actively exploited (KEV, CISA deadlines overdue), 5 to patch this week, 3 to monitor. _Sources: KEV, GH Advisory, EPSS_

*PATCH TODAY*
- [CVE-2026-146859](https://nvd.nist.gov/vuln/detail/CVE-2026-146859) — Mitel MiCollab AWV (≤10.3.0.18) · KEV Dec 18 · EPSS 0.032 · CVSS 7.2
  Auth admin OS cmd injection in AWV component. Confirmed exploited Dec 2026. CISA due Dec 21 (overdue 3d).
  → patch MiCollab to ≥10.3.1 today.

- [CVE-2026-155112](https://nvd.nist.gov/vuln/detail/CVE-2026-155112) — Mitel MiCollab AWV (≤10.3.0.18) · KEV Dec 18 · EPSS 0.031 · CVSS 8.8
  Auth cmd injection via insufficient param sanitization. Confirmed exploited. CISA due Dec 21 (overdue 3d).
  → patch MiCollab to ≥10.3.1 today.

- [CVE-2026-133146](https://nvd.nist.gov/vuln/detail/CVE-2026-133146) — Ping Identity PingAM (7.0–8.1.1) · KEV Dec 17 · EPSS 0.029 · CVSS 9.8
  Unauth: register username colliding with reserved identity → elevated access. CISA due Dec 20 (overdue 4d).
  → upgrade PingAM to ≥8.1.2 or apply Ping Identity patch today.

*PATCH THIS WEEK*
- [CVE-2026-146868](https://nvd.nist.gov/vuln/detail/CVE-2026-146868) — Mitel MiCollab/MiVoice · KEV Dec 18 · EPSS 0.025 · CVSS N/A
  Auth file upload → arbitrary code exec in web server context. CISA due Dec 21 (overdue).
  → schedule MiCollab/MiVoice vendor patch.

- [CVE-2026-155111](https://nvd.nist.gov/vuln/detail/CVE-2026-155111) — Mitel MiCollab AWV · KEV Dec 18 · EPSS 0.017 · CVSS N/A
  Insecure AWV default → unauth pre-staged malicious content. CISA due Dec 21 (overdue).
  → schedule MiCollab patch; harden AWV config per Mitel advisory.

- [GHSA-8xxh-v4vc-qvm4](https://github.com/advisories/GHSA-8xxh-v4vc-qvm4) — openclaw (npm) · CVE-2026-100580 · CVSS 8.8 · EPSS 0.003
  Cron tool bypasses command allowlist via mixed-case payloads.
  → schedule upgrade: openclaw → see advisory for patched version.

- [GHSA-26xg-pprf-xrpv](https://github.com/advisories/GHSA-26xg-pprf-xrpv) — zeep (pip) · CVE-2026-150361 · CVSS 8.7 · EPSS 0.004
  XML Signature Wrapping attack in WS-Security verification.
  → schedule upgrade: zeep → see advisory for patched version.

- [GHSA-x439-jhfh-v9x2](https://github.com/advisories/GHSA-x439-jhfh-v9x2) — chrome-devtools-axi (npm) · CVE-2026-102343 · CVSS 8.3 · EPSS 0.005
  DNS rebinding against unauthenticated local dev bridge → RCE.
  → schedule upgrade: chrome-devtools-axi → see advisory for patched version.

*MONITOR*
- [GHSA-6v4p-4w5x-9fp2](https://github.com/advisories/GHSA-6v4p-4w5x-9fp2) — suricata-update (pip) · CVE-2026-63347 · CVSS 8.1 · EPSS 0.015
  Rule archive path traversal → arbitrary file write; no patch confirmed yet.
  → track fix; avoid running suricata-update as root.

- [GHSA-wm65-64rq-rh8r](https://github.com/advisories/GHSA-wm65-64rq-rh8r) — wsgidav (pip) · CVE-2026-55560 · CVSS 7.4 · EPSS 0.005
  Symlink escape bypasses FilesystemProvider containment; Dec 23 advisory.
  → track wsgidav; restrict filesystem provider root to trusted paths.

- [GHSA-qq8c-fch4-cxq7](https://github.com/advisories/GHSA-qq8c-fch4-cxq7) — crw-server (crates.io) · CVE-2026-102288 · CVSS 7.3 · EPSS 0.006
  Admin and metrics routes unauthenticated; no fix yet.
  → track crw-server; block admin/metrics routes at network level.
