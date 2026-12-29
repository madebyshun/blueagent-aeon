*Security Digest — 2026-12-29*
Verdict: 3 actively exploited/near-exploited, 4 to schedule. _Sources: KEV (+4 Dec 22-29), GH Advisory, EPSS_

*PATCH TODAY*
- [CVE-2026-133968](https://github.com/advisories/GHSA-qc22-rmgc-vg94) — monailabel (pip) · KEV · EPSS 0.78 (99.6th) · CVSS 9.3
  Path traversal via PUT /datastore/image → arbitrary file write → unauthenticated RCE. Chinese AI-agent APT exploit confirmed by CISA. Auth disabled by default.
  → upgrade monailabel to ≥0.8.6 and redeploy.

- [CVE-2026-143945](https://github.com/advisories/GHSA-x786-6gw9-p85p) — node (npm) · CVSS 9.8 · EPSS 0.18 (97th) · public PoC on GitHub
  V8 JSON parser use-after-free in Node.js 26. Malformed JSON input → process corruption → unauthenticated RCE. PoC published Dec 17.
  → upgrade Node.js 26 to ≥26.15.1 today.

- [CVE-2020-15175](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) — GLPI · KEV Dec 29 · EPSS 0.70 (99.4th)
  Unauthenticated .htaccess removal exposes session files and admin credentials. KEV-confirmed exploitation.
  → upgrade GLPI per vendor advisory, isolate admin interface.

*PATCH THIS WEEK*
- [CVE-2026-52728](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) — pluginsGLPI GenericObject · KEV Dec 29 · EPSS 0.007
  Authenticated PHP injection in GLPI plugin; documented chain to unauthenticated RCE.
  → upgrade GenericObject plugin per GLPI vendor guidance.

- [CVE-2026-149358](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) — CAREL boss Supervisors · KEV Dec 29
  Predictable built-in privileged account credentials allow remote admin access to BMS/HVAC systems.
  → rotate credentials and network-isolate CAREL devices per BOD 26-04.

- [CVE-2026-97386](https://github.com/advisories/GHSA-cj6c-8r52-wgg4) — AbstractIntegratedModule (pip) · CVSS 9.2 · EPSS 0.011
  pickle.loads() before signature verification in P2P layer → pre-auth RCE if P2P socket reachable.
  → upgrade AbstractIntegratedModule to ≥0.8.2.

- [CVE-2026-9147](https://github.com/advisories/GHSA-6946-mq52-g438) — uproot (pip) · severity HIGH
  Python code injection via crafted ROOT file TStreamerInfo metadata during open/read.
  → upgrade uproot to ≥5.7.5 if processing ROOT files.
