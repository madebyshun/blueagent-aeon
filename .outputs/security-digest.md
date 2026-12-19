Done. Here's the summary:

## Summary

**Security Digest — 2026-12-19** executed successfully.

**PATCH TODAY (3)**
1. **CVE-2026-133968** (monailabel/pip) — EPSS 0.78, path traversal → arbitrary file write; upgrade immediately
2. **CVE-2026-146888** (Mitel MiCollab) — KEV Dec 18, unauthenticated RCE, lead of 10-CVE cluster; patch or take offline by Dec 21
3. **CVE-2026-152079** (Acronis Backup cPanel) — KEV Dec 18, OS command injection → local priv esc; patch now

**PATCH THIS WEEK (4)**
1. **CVE-2026-143945** (Node.js 26/npm) — CVSS 9.8, V8 use-after-free in JSON.parse; upgrade to ≥26.15.1
2. **CVE-2026-151754** (Barracuda ESG) — KEV Dec 17, unauthenticated RCE root; deadline Dec 20 already passed
3. **CVE-2026-135389** (pion/dtls Go) — DTLS unauthorized data access; upgrade to ≥3.1.14
4. **CVE-2026-154269** (Drupal Core JSON:API) — KEV Dec 17, missing auth; deadline Dec 20 already passed

**MONITOR (2)**: Mitel cluster remainder (9 additional CVEs), CVE-2026-59719 vllm memory exhaustion

**Files created/modified:**
- `.pending-notify/1797703421.md` — notification queued for delivery
- `memory/logs/2026-12-19.md` — security-digest section appended

**Sources:** [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) · [FIRST EPSS](https://api.first.org/data/v1/epss) · [Node.js CVE-2026-143945](https://www.upwind.io/blog/threat-post/cve-2026-143945-use-after-free-in-node-js-json-parse-enables-rce-via-malformed-nested-json) · [pion/dtls advisories](https://advisories.gitlab.com/pkg/golang/github.com/pion/dtls/v4/)
