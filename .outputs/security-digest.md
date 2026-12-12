## Summary

**Security Digest — 2026-12-12** complete.

**PATCH TODAY (3 — all KEV, sorted by EPSS):**
1. **CVE-2026-145693** — Exchange Server OWA XSS zero-day · EPSS 0.238 · CVSS 9.3 · exploited in wild, no permanent patch → apply Microsoft emergency mitigation immediately
2. **CVE-2026-105519** — Windows IIS RCE · EPSS 0.095 · unauthenticated code execution via path equivalence flaw → apply out-of-band update
3. **CVE-2026-147577** — Fortinet FortiAnalyzer/FortiManager auth bypass · EPSS 0.040 · CVSS 9.6 → upgrade to ≥8.0.3 or ≥7.6.9

**PATCH THIS WEEK (5):**
1. **CVE-2026-140097** — Vite (npm, KEV Dec 11) · CVSS 9.1 · dev server RCE via crafted module IDs → upgrade to 6.4.6 / 7.3.8 / 8.1.7 / 8.2.5 / 8.3.7
2. **GHSA-738m-7888-jfv8** — ZITADEL (Go) account pre-hijack via forged IdP callback · CVSS 9.1 · EPSS 0.014
3. **GHSA-m9x7-h9px-p447** — @circleci/mcp-server-circleci (npm) command injection RCE · CVSS 9.5 · EPSS 0.013 → ≥0.16.1
4. **GHSA-45f2-5q3r-xgg6** — ZITADEL (Go) passkey enrollment account takeover · CVSS 9.3 · EPSS 0.012
5. **GHSA-7h2h-f5h3-mjg5** — @enclave-vm/core (npm) sandbox escape · CVSS 10.0 → ≥2.19.0

**MONITOR:** 0 items (all critical/high in tracked ecosystems have available patches)

Notification queued in `.pending-notify/security-digest-2026-12-12.md` for post-run delivery. Log appended to `memory/logs/2026-12-12.md`.
