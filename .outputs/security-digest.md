*Security Digest — 2026-12-30*
Verdict: 2 exploited-in-wild (EPSS), 1 KEV cluster (8 new today), 2 to schedule, 3 to monitor. Sources: KEV, GH Advisory, EPSS

*PATCH TODAY*
- [CVE-2026-111497](https://github.com/advisories/GHSA-764j-84wf-2r33) — Brotli decoder OOB write · npm (bun ≤1.4.3, code-server ≤4.141.0) + crates.io (brotlic-sys <0.2.3) · EPSS 0.9999 (99.99th) · CVSS critical
  Crafted brotli stream → memory corruption → RCE on untrusted decompression.
  → upgrade bun ≥1.4.4, brotlic-sys ≥0.2.3, code-server ≥4.141.1 today.

- [CVE-2026-125615](https://nvd.nist.gov/vuln/detail/CVE-2026-125615) — Six Apart Movable Type · KEV 2026-12-23 · EPSS 0.825 (99.7th)
  Unauthenticated OS cmd injection via mt-wizard.cgi. CISA confirmed exploitation in wild.
  → apply vendor patch; treat exposed instances as potentially compromised.

- PaperCut NG/MF — 4 KEV entries added 2026-12-30:
  CVE-2026-94182 (token theft · EPSS 0.008), CVE-2026-160616 (priv escalation), CVE-2026-160618 (path traversal), CVE-2026-160619 (deserialization RCE · EPSS 0.015)
  → apply all PaperCut patches per BOD 26-04; restrict management interface.

Additional KEV Dec 30: Trellix HX Console ×3 (CVE-2026-13403 unauth SSRF→RCE EPSS 0.007, CVE-2026-107105 file upload EPSS 0.008, CVE-2026-107101 host bypass) + VMware vCenter CVE-2026-149566 (authenticated cmd injection EPSS 0.013). Apply vendor mitigations.
Quantum CatDV (KEV Dec 23): CVE-2026-156441 unauth admin creation EPSS 0.030, CVE-2026-156442 SQL injection EPSS 0.022. Patch if running CatDV.

*PATCH THIS WEEK*
- [CVE-2026-162103](https://github.com/advisories/GHSA-fqqw-8w82-9whr) — html-minifier (npm) · CVSS 8.1 · EPSS 0.012 (69th) · no public PoC
  Template injection via malformed HTML. → upgrade html-minifier ≥5.6.4.

- [CVE-2026-161190](https://github.com/advisories/GHSA-p3g4-mcgr-866r) — python-arango (pip) · CVSS 8.8 · EPSS 0.009 (62nd)
  AQL injection in query handling. → upgrade python-arango ≥8.3.4.

*MONITOR*
- node-forge (npm) — 10 advisories · CVSS 7.4-7.5 · [fix ≥1.4.6](https://github.com/advisories/GHSA-wh4r-fjr5-fj52)
  TLS cert verification bypass, name constraints bypass, DoS. → upgrade node-forge ≥1.4.6.

- vite-plus (npm) — 4 advisories · CVSS 7.0-7.8 · fix ≥1.11.1
  Code exec via untrusted repos, shell completion, npm registry settings. → upgrade vite-plus ≥1.11.1.

- npm/tar — 2 advisories · CVSS 7.1-7.5 · [fix ≥8.1.5](https://github.com/advisories/GHSA-qxp6-2fh7-hvwj)
  DoS via malformed gzip stream; buffer leak in ReadEntry. → upgrade tar ≥8.1.5.
