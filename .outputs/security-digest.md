Done. Here's the summary:

## Summary

**Security Digest — 2026-12-18**

**Sources:** CISA KEV (28 entries since Dec 11, WebFetch), GitHub Advisory API (gh api), EPSS/FIRST (WebFetch). All sources: OK.

**Dedup:** Excluded 11 IDs from Dec 16–17 logs (Drupal, Barracuda, MONAILabel, Vite, Tomcat, Adobe AEM, Liferay, Apache HTTP Server, 3 GHSAs).

---

**PATCH TODAY (3)** — all KEV additions this week, all in tracked stack (npm/Go):
1. **CVE-2025-29927** (Next.js/npm) — EPSS 0.99, CVSS 9.1, KEV due Dec 19. Auth bypass via `X-Middleware-Subrequest` header. → `next` ≥14.2.25 / 13.5.9 / 15.2.3 / 12.3.5
2. **CVE-2025-4123** (Grafana/Go) — EPSS 0.99, CVSS 7.6, KEV due Dec 30. XSS + SSRF via plugin. → Grafana ≥11.x (May 2025 fix)
3. **CVE-2024-37152** (Argo CD/Go) — EPSS 0.20, CVSS 5.3, KEV due Dec 19. Unauthenticated settings exposure enables brute-force. → `argo-cd` ≥2.9.17 / 2.10.12 / 2.11.3

**PATCH THIS WEEK (3)** — KEV infrastructure items (non-tracked stack, all pass through per skill rules):
- VMware vCenter auth bypass (EPSS 0.86), Windows HTTP.sys OOB read (EPSS 0.79), FortiWeb path traversal (EPSS 0.58)

**MONITOR (3)** — no patch available:
- plumber (GitHub Actions + Go) RCE from untrusted repos (CVSS 8.8)
- pretalx (pip) stored XSS (CVSS 8.7)
- vllm (pip) OOM DoS (CVE-2026-59719)

**Files:**
- Notification queued: `.pending-notify/security-digest-2026-12-18.md`
- Log appended: `memory/logs/2026-12-18.md`
