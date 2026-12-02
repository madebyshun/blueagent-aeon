*Security Digest — 2026-12-02*
Verdict: 3 actively exploited (top 3 of 11 new KEV entries this week), 4 to schedule, 2 to monitor. _Sources: KEV, GH Advisory, EPSS_

*PATCH TODAY*
- [CVE-2026-129243](https://nvd.nist.gov/vuln/detail/CVE-2026-129243) — GeoServer (OSGeo) · KEV 2026-11-27 · EPSS 0.71 · CVSS ~9.8
  Incorrect auth bypass via prefixed service param; unauthenticated RCE when chained.
  → apply GeoServer vendor patch; restrict public WFS/WMS access immediately.

- [CVE-2026-120705](https://nvd.nist.gov/vuln/detail/CVE-2026-120705) — GeoServer (OSGeo) · KEV 2026-11-27 · EPSS 0.21 · CVSS ~9.8
  XML injection via crafted WFS GetFeatureById; file read + SSRF chainable to RCE.
  → same patch as CVE-2026-129243; disable unauthenticated WFS as interim.

- [CVE-2026-133323](https://nvd.nist.gov/vuln/detail/CVE-2026-133323) — Mitel MiCollab AWV · KEV 2026-11-25 · EPSS 0.12 · CVSS ~9.8
  Unauthenticated OS command injection in AWV component.
  → apply Mitel MiCollab AWV patch per BOD 26-04; take AWV off public internet now.

*PATCH THIS WEEK*
- [GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m) — cross-spawn (npm) · CVE-2026-137199 · CVSS4 9.2 · EPSS 0.010
  Command injection on Windows spawning .bat/.cmd files with user-controlled args.
  → schedule upgrade: cross-spawn → ≥7.1.0 (or ≥6.0.7 for v6).

- [GHSA-v36f-rjg3-3v46](https://github.com/advisories/GHSA-v36f-rjg3-3v46) — websocket-driver (npm) · CVE-2026-140004 · CVSS 9.1 · EPSS 0.006
  Crafted client message triggers message corruption and DoS.
  → schedule upgrade: websocket-driver → ≥0.8.0.

- [GHSA-f8rf-rcrx-h6r9](https://github.com/advisories/GHSA-f8rf-rcrx-h6r9) — jupyter-mcp-server (pip) · CVE-2026-137189 · CVSS4 9.3 · EPSS 0.004
  Host-header spoof bypasses the prior auth bypass fix (second bypass, same component).
  → schedule upgrade: jupyter-mcp-server → ≥2.1.3.

- [GHSA-7c2r-jhm9-43vf](https://github.com/advisories/GHSA-7c2r-jhm9-43vf) — pion/dtls/v3 (Go) · CVE-2026-135388 · CVSS 9.1 · EPSS 0.003
  Signature scheme confusion in DTLS handshake allows peer impersonation; v2 has no patch.
  → schedule upgrade: pion/dtls/v3 → ≥3.1.13; migrate off v2 (EOL, unfixed).

*MONITOR*
- [GHSA-3r7g-mq96-7hhc](https://github.com/advisories/GHSA-3r7g-mq96-7hhc) — tables/PyTables (pip) · CVE-2026-134019 · CVSS 9.8 · EPSS 0.012 · no fix
  Auto-unpickles HDF5 file attributes on load → RCE from untrusted .h5 inputs; no patch yet.
  → track GHSA-3r7g-mq96-7hhc; block untrusted HDF5 input at application boundary.

- [GHSA-mpg7-vg3p-wc3m](https://github.com/advisories/GHSA-mpg7-vg3p-wc3m) +11 — node-tar (npm) · 12 CVEs published Dec 2 · CVSS4 max 7.2 · no EPSS yet
  12 parsing/extraction flaws; worst: PAX header injection → path overwrite → npm postinstall RCE on Windows.
  → upgrade node-tar to ≥8.0.2 (all fixed); v7 users ≥7.5.24 for subset.
