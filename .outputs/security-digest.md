Cleanup was blocked by sandbox permissions — the temp files are harmless. The skill is complete.

## Summary

**Sources:** KEV=ok (curl, 31 entries since Dec 10), GH Advisory=ok (gh api), EPSS=ok (curl)

**PATCH TODAY (3)**
1. **CVE-2026-154269** — Drupal Core JSON:API missing auth · KEV Dec 17 · CISA due Dec 20 → apply vendor patch immediately
2. **CVE-2026-151754** — Barracuda ESG unauthenticated RCE → root · KEV Dec 17 · CISA due Dec 20 → apply firmware patch
3. **CVE-2026-133968** (GHSA-qc22-rmgc-vg94) — monailabel (pip) path traversal → arbitrary file write/RCE · EPSS 0.78 · CVSS 9.3 → upgrade to ≥0.8.6

**PATCH THIS WEEK (5)**
4. **CVE-2026-140097** (GHSA-p4f5-76q4-ffq7) — Vite (npm) network dev server RCE · EPSS 0.60 · CVSS 9.1 · public PoC → upgrade to patched version per branch
5. **CVE-2023-45648** — Apache Tomcat HTTP request smuggling · KEV Dec 16 · EPSS 0.25
6. **CVE-2025-54249** — Adobe AEM SSRF · KEV Dec 16 · EPSS 0.25
7. **CVE-2025-4388** — Liferay XSS · KEV Dec 16 · EPSS 0.17
8. **CVE-2024-38474** — Apache httpd mod_rewrite · KEV Dec 16 · EPSS 0.04

**MONITOR (3)** — ZITADEL passkey/IDP account takeover (Go, no patch), Kubeflow Model Registry cross-tenant CVSS 9.9 (Go, no patch)

**Files created/modified:**
- `.pending-notify/security-digest-2026-12-17.md` — notification queued (sandbox fallback)
- `.sec-digest-send.sh` — updated to point to Dec 17 file
- `memory/logs/2026-12-17.md` — log entry appended
