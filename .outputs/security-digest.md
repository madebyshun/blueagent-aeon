*Security Digest — 2026-12-15*
Verdict: 3 actively exploited (KEV), 4 to schedule, 3 to monitor. _Sources: KEV, GH Advisory, EPSS_

*PATCH TODAY*
- [CVE-2026-144435](https://nvd.nist.gov/vuln/detail/CVE-2026-144435) — F5 AI Guardrails + Red Team · KEV 2026-12-09 · EPSS 0.025 · CVSS N/A
  SSRF via non-default admin setting; exploited per CISA. → apply F5 vendor patch; disable HTTP-forwarding non-default option.

- [CVE-2026-0342](https://nvd.nist.gov/vuln/detail/CVE-2026-0342) — Palo Alto PAN-OS · KEV 2026-12-10 · EPSS 0.016 · CVSS N/A
  SAML sig-verification bypass: unauth'd DoS or pivot to internal services. → apply PAN-OS vendor patch today.

- [CVE-2026-52910](https://nvd.nist.gov/vuln/detail/CVE-2026-52910) — Linux Kernel BPF (reuseport) · KEV 2026-12-09 · EPSS 0.007 · CVSS N/A
  LPE via race condition / use-after-free in BPF reuseport detach. → patch kernel to latest stable; prioritise internet-exposed hosts.

*PATCH THIS WEEK*
- [GHSA-v5f6-vr9p-5pr6](https://github.com/advisories/GHSA-v5f6-vr9p-5pr6) — @convex-dev/auth (npm) · CVSS 9.3 · no public PoC
  Account takeover via phone sign-in. → upgrade @convex-dev/auth to ≥0.0.99.

- [GHSA-8294-qrgq-r2pw](https://github.com/advisories/GHSA-8294-qrgq-r2pw) — @convex-dev/auth (npm) · CVSS 9.3 · no public PoC
  Rate-limit bypass enables password brute force. → upgrade @convex-dev/auth to ≥0.0.99 (same fix as above).

- [GHSA-x7w9-v9f4-288p](https://github.com/advisories/GHSA-x7w9-v9f4-288p) — convex (npm) · CVSS 8.7 · no public PoC
  Hardcoded local deployment secret; malicious site can trigger code execution. → upgrade convex to ≥1.41.0.

- [GHSA-2mw9-3rwf-qwcg](https://github.com/advisories/GHSA-2mw9-3rwf-qwcg) — tedious (npm) · CVSS 8.2 · CVE-2026-150442
  Infinite loop via crafted ENVCHANGE packet; can stall SQL Server connections. → upgrade tedious to ≥20.4.1.

*MONITOR*
- [CVE-2026-23871](https://nvd.nist.gov/vuln/detail/CVE-2026-23871) — Meta WhatsApp · KEV 2026-12-09 · EPSS 0.016
  IP disclosure via crafted Click-to-WhatsApp ad reply. → update WhatsApp; restrict ad-reply flows in privacy-sensitive contexts.

- [GHSA-579h-4cfp-fh53](https://github.com/advisories/GHSA-579h-4cfp-fh53) — @convex-dev/auth (npm) · CVSS 7.5 · no CVE
  Caller-controlled IDs allow cross-table document modification. → covered by upgrading @convex-dev/auth to ≥0.0.99.

- [GHSA-27g4-8gfp-mm2j](https://github.com/advisories/GHSA-27g4-8gfp-mm2j) — parse-nested-form-data (npm) · CVSS 7.5 · CVE-2026-150447
  Large array indices cause DoS in form parsing. → upgrade parse-nested-form-data to ≥1.1.0.
