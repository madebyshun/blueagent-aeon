The temp files will stay (they're harmless). The security digest is complete.

## Summary

**Security Digest — 2026-12-09** executed successfully.

**Sources:** KEV (WebFetch fallback, 5 entries this week), GitHub Advisory API (critical + high, last 48h), EPSS (embedded in GH advisory JSON).

**Tiers:**

**PATCH TODAY (1):**
- `CVE-2026-64854` / versitygw (Go) — CVSS 9.8 + full public PoC. Pre-auth LDAP injection leaks all S3 secret keys. → `versitygw ≥v1.7.0`

**PATCH THIS WEEK (5, ranked by EPSS):**
1. `cross-spawn` npm — CVSS 9.2, EPSS 1.09%, Windows cmd injection
2. `pion/dtls/v3` go — CVSS 9.1, EPSS 0.88%, client cert auth bypass
3. `algernon` go — CVSS 9.4, EPSS 0.75%, case-insensitive FS auth bypass
4. `websocket-driver` npm — CVSS 9.1, EPSS 0.64%, draft75/76 DoS
5. `fider` go — CVSS 9.6, EPSS 0.39%, cross-tenant account takeover

**MONITOR (3):** pion/dtls v2 (no fix), OpenBao v1.x (no fix), gogs (overflow, fix v0.14.4)

**KEV this week:** 5 entries — none in tracked stack (npm/pip/Go). Microsoft Exchange OWA XSS due Dec 10.

Notification queued in `.pending-notify/` for post-run delivery (sandbox blocks direct `./notify` execution). Log written to `memory/logs/2026-12-09.md`.
