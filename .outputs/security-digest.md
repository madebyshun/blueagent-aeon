Done. Here's the summary:

## Summary

**Security Digest — 2026-12-28** executed successfully.

**Data sources:** CISA KEV (WebFetch), GitHub Advisories (gh api), EPSS (WebFetch). All sources OK.

**PATCH TODAY (3 — all KEV Dec 28, confirmed exploitation in the wild):**
- CVE-2026-152654: SonicWall SMA1000 — auth bypass via REST API, OS takeover if SSH exposed (EPSS 0.020)
- CVE-2026-139968: Six Apart Movable Type — unauth'd Perl code injection (EPSS 0.022)
- CVE-2026-155261: Rocket Software Terminal Emulator — WebSocket proxy to any internal host (EPSS 0.006)

**PATCH THIS WEEK (3):**
- vnu-jar `npm` CVSS 9.8 — schema URL → Saxon RCE; upgrade to `≥26.12.22`
- tapflow/relay `npm` CVSS 7.5 — unauth'd DoS via truncated multipart; upgrade to `≥0.27.1`
- node-forge `npm` CVSS 7.4 — two TLS bugs (SAN bypass + cert signature bypass); upgrade to `≥1.5.0`

**MONITOR (2 — no fix available):**
- python-arango-async `pip` CVSS 8.8 — AQL injection, all versions ≤1.2.3
- tapflow `npm` CVSS 7.5 — memory exhaustion, all versions ≤0.32.0

**Files updated:** `memory/logs/2026-12-28.md` (log appended), `.pending-notify/security-digest-20261228.md` (queued for delivery).
