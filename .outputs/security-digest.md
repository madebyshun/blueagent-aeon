*Security Digest — 2026-12-16*
Verdict: 3 actively exploited (KEV), 5 to schedule, 1 to monitor. _Sources: KEV, GH Advisory, EPSS_

*PATCH TODAY*
- [CVE-2025-29927](https://github.com/advisories/GHSA-f82v-jwr5-mffw) — next (npm) · KEV Dec 16 · EPSS 0.99 · CVSS 9.1
  Middleware auth bypass — unauthenticated access to any protected route.
  → upgrade next to ≥14.2.25 or ≥15.2.3 and redeploy.

- [CVE-2025-4123](https://github.com/advisories/GHSA-q53q-gxq9-mgrj) — Grafana (Go) · KEV Dec 16 · EPSS 0.97 · CVSS 7.6
  XSS + open redirect via custom frontend plugin; SSRF escalation possible.
  → upgrade Grafana to vendor-patched release and redeploy.

- [CVE-2022-0342](https://nvd.nist.gov/vuln/detail/CVE-2022-0342) — Zyxel firewalls · KEV Dec 16 · EPSS 0.95 · CVSS 9.8
  CGI auth bypass lets unauthenticated attackers reach admin panel. Exploited per CISA.
  → apply Zyxel firmware patches today.

*PATCH THIS WEEK*
- [CVE-2026-145705](https://nvd.nist.gov/vuln/detail/CVE-2026-145705) — Windows HTTP.sys · KEV Dec 16 · EPSS 0.77 · CVSS ~7.5
  Crafted HTTP requests disclose kernel memory; 99.6th-pct EPSS.
  → install Dec 2026 Patch Tuesday Windows update.

- [CVE-2026-131524](https://nvd.nist.gov/vuln/detail/CVE-2026-131524) — Cisco ASA/FTD · KEV Dec 16 · CVSS ~9.8
  Heap overflow enables unauthenticated RCE on firewall/VPN appliances.
  → schedule upgrade to patched ASA/FTD software version.

- [GHSA-v267-gpq6-pvhv](https://github.com/advisories/GHSA-v267-gpq6-pvhv) — vllm (pip) · CVSS 8.2 · no public PoC
  Oversized image input exhausts inference-server memory — DoS in production LLM serving.
  → upgrade vllm to ≥0.25.0.

- [CVE-2026-142383](https://nvd.nist.gov/vuln/detail/CVE-2026-142383) — Fortinet FortiWeb · KEV Dec 16 · EPSS 0.025 · CVSS ~9.8
  GUI path traversal bypasses auth and grants unauthenticated admin access.
  → schedule FortiWeb firmware update.

- [CVE-2024-37152](https://nvd.nist.gov/vuln/detail/CVE-2024-37152) — Argo CD (Go) · KEV Dec 16 · EPSS 0.023 · CVSS 5.3
  Unauthenticated API access exposes passwordPattern. Actively exploited per CISA.
  → upgrade Argo CD to vendor-patched release; restrict network access to API server.

*MONITOR*
- [GHSA-9q2g-22gh-hmgg](https://github.com/advisories/GHSA-9q2g-22gh-hmgg) — coder-remote (npm) · CVSS 7.8 · EPSS n/a
  Coder VS Code extension: workspace settings trigger command execution.
  → upgrade to ≥1.14.6; audit workspace trust settings.
