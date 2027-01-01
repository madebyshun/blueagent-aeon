*Security Digest — 2027-01-01*
Verdict: 3 actively exploited, 0 to schedule, 3 to monitor. _Sources: KEV, GH Advisory, EPSS_

*PATCH TODAY*
- [CVE-2026-149566](https://github.com/advisories/GHSA-r8xh-6mq3-gv66) — VMware vCenter · KEV added 2026-12-30 · EPSS 0.045 · CVSS 7.2
  Authenticated admin injects OS commands via sendmail workflow; code runs on vCenter host. Actively exploited per CISA. Due: 2027-01-02.
  → patch vCenter to ≥9.1.2.0100 or ≥8.0 U3n and redeploy.

- [CVE-2026-160619](https://github.com/advisories/GHSA-pwc6-rh3c-5mx7) — PaperCut MF · KEV added 2026-12-30 · EPSS 0.039 · CVSS 9.8
  Deserialization of crafted file in accessible path → unauthenticated RCE with Application Server privileges. Actively exploited per CISA. Due: 2027-01-02.
  → apply PaperCut MF security patch per vendor bulletin and redeploy.

- [CVE-2026-143945](https://github.com/advisories/GHSA-x786-6gw9-p85p) — node (npm) · EPSS 0.18 · CVSS 9.8 · public PoC
  V8 JSON parser use-after-free in Node.js 26.x. Malformed JSON.parse() input corrupts process memory → unauthenticated RCE. Public PoC available (day 5). Fix exists.
  → upgrade node to ≥26.15.1 and redeploy.

*MONITOR*
- [GHSA-fqqw-8w82-9whr](https://github.com/advisories/GHSA-fqqw-8w82-9whr) — html-minifier-terser/html-minifier (npm) · CVSS 8.1 · EPSS 0.012 · no fix yet
  Template injection via escaped delimiters decoded by minifier. All current versions across html-minifier/html-minifier-next/html-minifier-terser affected.
  → track GHSA-fqqw-8w82-9whr; block untrusted HTML from these minifiers; no patch released.

- [GHSA-ff83-cvp9-h5h3](https://github.com/advisories/GHSA-ff83-cvp9-h5h3) — vite-plus (npm) · CVSS 7.8 · EPSS 0.002 · no fix yet
  Repo .npmrc plants a shared pnpm binary loaded by vite-plus shim and downstream projects → supply-chain code execution on dev machines.
  → track GHSA-ff83-cvp9-h5h3; avoid untrusted vite-plus-powered repos; no patch yet.

- [GHSA-g8jf-9mcc-x4f2](https://github.com/advisories/GHSA-g8jf-9mcc-x4f2) — kamal-proxy (Go) · CVSS 7.5 · EPSS 0.005 · no fix yet
  No client connection timeouts in kamal-proxy ≤0.10.1 → DoS via slow/idle connections.
  → track GHSA-g8jf-9mcc-x4f2; add upstream timeouts as interim; watch for kamal-proxy 0.10.2+.
