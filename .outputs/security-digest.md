*Security Digest — 2026-12-20*
Verdict: 1 npm at EPSS 0.59 (Vite RCE), 2 KEV deadlines expired; 4 more KEV to schedule. _Sources: KEV, GH Advisory, EPSS_

*PATCH TODAY*
- [CVE-2026-140097](https://github.com/advisories/GHSA-p4f5-76q4-ffq7) — vite (npm) · EPSS 0.59 · CVSS n/a
  RCE via unescaped virtual module IDs in network-exposed dev servers (--host / server.host).
  → upgrade vite: ≥8.3.7 / ≥8.2.5 / ≥8.1.7 / ≥7.3.8 / ≥6.4.6 per branch; also vite-plus ≥1.5.1.

- [CVE-2026-142119](https://github.com/advisories/GHSA-r38c-jr6x-492v) — ONLYOFFICE Workspace · KEV 2026-12-15 · EPSS 0.32 · CVSS 9.8
  Unauthenticated RCE via forged ViewState on Linux/Mono auth page. KEV deadline expired Dec 18.
  → upgrade ONLYOFFICE Workspace and redeploy.

- [CVE-2023-45648](https://github.com/advisories/GHSA-r6j3-px5g-cq3x) — Apache Tomcat · KEV 2026-12-16 · EPSS 0.28 · CVSS 5.3
  HTTP request smuggling via malformed trailer headers when behind a reverse proxy. Deadline expired Dec 19.
  → upgrade Tomcat to ≥11.0.0-M12 / ≥10.1.14 / ≥9.0.81 / ≥8.5.94 and redeploy.

*PATCH THIS WEEK*
- [CVE-2025-54249](https://github.com/advisories/GHSA-6jw2-rv23-6vmg) — Adobe Experience Manager · KEV 2026-12-16 · EPSS 0.26 · CVSS 6.5
  SSRF via low-priv user. KEV deadline Dec 30.
  → schedule upgrade: AEM ≥6.5 SP23 or apply Adobe-listed hotfix.

- [CVE-2026-86934](https://github.com/advisories/GHSA-wwj7-3493-4j3w) — Claris FileMaker Server · KEV 2026-12-16 · EPSS 0.11 · CVSS 9.1
  Authorization bypass. Deadline expired Dec 19.
  → schedule upgrade: FileMaker Server ≥21.0.3.

- [CVE-2026-131524](https://github.com/advisories/GHSA-8hh4-j897-p7qc) — Cisco ASA/FTD · KEV 2026-12-16 · EPSS 0.10 · CVSS 10.0
  Heap buffer overflow RCE, unauthenticated remote. Deadline expired Dec 19.
  → schedule upgrade: apply Cisco ASA/FTD advisory patch.

- [CVE-2024-38474](https://github.com/advisories/GHSA-x6g9-g4wf-qrf7) — Apache HTTP Server · KEV 2026-12-16 · EPSS 0.04 · CVSS 9.8
  mod_rewrite output escaping bypass; can expose CGI scripts or redirect targets. Deadline expired Dec 19.
  → schedule upgrade: Apache httpd ≥2.4.60.

- [CVE-2026-69154](https://github.com/advisories/GHSA-9q2g-22gh-hmgg) — coder.coder-remote (npm) · CVSS 7.8 · EPSS 0.002
  Workspace settings can trigger arbitrary command execution in VS Code extension.
  → schedule upgrade: coder-remote ≥1.14.6.

*MONITOR*
- [GHSA-3jf7-33vc-hgf4](https://github.com/advisories/GHSA-3jf7-33vc-hgf4) — network-ai (npm) · CVSS 8.6 · no fix yet · EPSS n/a
  APSAdapter fail-open: any non-empty string accepted as valid crypto signature; privilege escalation.
  → track GHSA-3jf7-33vc-hgf4; disable APSAdapter if network-exposed.

- [GHSA-r86g-382c-jjp2](https://github.com/advisories/GHSA-r86g-382c-jjp2) — terriajs-server (npm) · CVSS 7.5 · no fix yet · EPSS n/a
  SSRF via incomplete reserved IP range filtering.
  → track GHSA-r86g-382c-jjp2; block outbound requests at network layer.

