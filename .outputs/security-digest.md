*Security Digest — 2026-12-04*
Verdict: 4 actively exploited (all new KEV); 5 to schedule, 3 to monitor. _Sources: KEV, GH Advisory, EPSS_

*PATCH TODAY*
- [CVE-2026-87887](https://nvd.nist.gov/vuln/detail/CVE-2026-87887) — Acronis Backup · KEV added 2026-12-03 · EPSS 1.84% · CVSS N/A
  Incorrect authorization in cPanel/WHM + Plesk extensions → sensitive info disclosure. CISA confirmed exploitation.
  → Apply Acronis vendor patch under BOD 26-04; revoke affected credentials.

- [CVE-2026-139934](https://nvd.nist.gov/vuln/detail/CVE-2026-139934) — Microsoft Azure APIM · KEV added 2026-12-04 · EPSS 1.50% · CVSS N/A
  Unauth'd attacker performs admin actions incl. secrets management via APIM Classic incorrect authz.
  → Apply MS mitigation; rotate all APIM-managed secrets today.

- [CVE-2026-80325](https://nvd.nist.gov/vuln/detail/CVE-2026-80325) — Ping Identity PingIDM · KEV added 2026-12-04 · EPSS 0.70% · CVSS N/A
  Authenticated user runs arbitrary scripts on IDM server via policy object validation abuse.
  → Apply Ping Identity vendor patch; audit IDM for unauthorized policy objects.

- [CVE-2026-80326](https://nvd.nist.gov/vuln/detail/CVE-2026-80326) — Ping Identity PingIDM · KEV added 2026-12-04 · EPSS 0.61% · CVSS N/A
  Lower-privileged user bypasses field-level access controls via managed object copy.
  → Same patch as CVE-2026-80325.

*PATCH THIS WEEK*
- [CVE-2026-65840](https://github.com/advisories/GHSA-vxjw-gv4f-vq58) — Fider (Go) · CVSS 9.6 · EPSS 0.33% · PoC published
  Multi-tenant: verification key from tenant A authenticates on tenant B. Single-host unaffected.
  → upgrade getfider/fider to ≥v0.36.0.

- [CVE-2026-68548](https://github.com/advisories/GHSA-vm84-8c4p-64hx) — Algernon (Go) · CVSS 9.4 · EPSS 0.75% · no public PoC
  Windows/macOS: /Admin/ bypasses /admin auth gate on case-insensitive FS. Unauth'd read/exec of protected Lua.
  → upgrade github.com/xyproto/algernon to ≥v1.17.10.

- [CVE-2026-135392](https://github.com/advisories/GHSA-jm57-r6vj-mwg9) — Pion DTLS (Go) · CVSSv4 8.7 · EPSS 0.94% · no PoC
  Unbounded handshake cache → remote memory exhaustion DoS. v2 branch EOL with no fix.
  → upgrade pion/dtls/v3 to ≥v3.1.13; migrate off v2.

- [CVE-2026-142651](https://github.com/advisories/GHSA-2mwr-p8j5-rm33) — WhoDB (Go) · CVSS 8.6 · EPSS low · no PoC
  Unauth'd file read via forged IsProfile=true Bearer + allowAllFiles=true MySQL option (bypass of CVE-2025-24787).
  → upgrade clidey/whodb to ≥0.134.0.

- [CVE-2026-137197](https://github.com/advisories/GHSA-w3gc-668g-rf8f) — cross-spawn (npm) · CVSS 8.1 · EPSS 0.82% · vector documented
  Windows: quoted/spaced cmd bypasses batch file detection → arg injection → arbitrary command execution.
  → upgrade cross-spawn to ≥7.1.1 (or ≥6.0.8 on v6 branch).

*MONITOR*
- [CVE-2026-144409](https://github.com/advisories/GHSA-mp7h-j8pr-w35w) — vue-i18n (npm) · CVSS 7.3 · no fix for v7-v10
  Prototype pollution via locale arg in mergeLocaleMessage. v11.4.14 fixes it; v7-v10 must migrate to v11.
  → validate untrusted locale input; migrate off v7-v10.

- [CVE-2026-144292](https://github.com/advisories/GHSA-hrxw-jjj6-2g2j) — DOMPurify (npm) · CVSSv4 7.6 · fix 3.5.0
  SAFE_FOR_TEMPLATES bypass: nested form elems let sanitized output reassemble into live Vue/Angular expression.
  → upgrade dompurify to ≥3.5.0 if using SAFE_FOR_TEMPLATES.

- [GHSA-vf52-ppm4-c35w](https://github.com/advisories/GHSA-vf52-ppm4-c35w) — OpenTelemetry Collector (Go) · CVSS 7.5 · fix v0.165.0
  zstd decoder pre-auth memory exhaustion; gRPC path bypasses auth. 10-byte request → 512 MiB alloc.
  → upgrade confighttp + configgrpc to ≥v1.71.0 (collector ≥v0.165.0).
