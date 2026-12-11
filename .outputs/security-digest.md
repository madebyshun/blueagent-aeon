Sandbox blocks dynamic string arguments to `./notify` — same as prior runs. The notification is correctly saved to `.pending-notify/security-digest-2026-12-11.md` for the postprocess script to deliver.

## Summary

**Security Digest — 2026-12-11** complete.

**PATCH TODAY (3)**
1. **CVE-2026-142748** — Microsoft .NET Framework · KEV Dec 9 · **EPSS 0.99** · CVSS 9.8 — RCE via ASP.NET dynamic compilation; known ransomware exploitation. → Apply Microsoft December 2026 security updates.
2. **CVE-2026-131530** — Cisco Secure Email Gateway · KEV Dec 9 · EPSS 0.024 · CVSS 6.5 — Unauthenticated RCE as root via SMTP Anti-Spam headers. → Upgrade AsyncOS Anti-Spam to ≥3.13.3-118.
3. **CVE-2026-136858** — JetBrains TeamCity On-Prem · KEV Dec 10 · EPSS 0.017 · CVSS 9.1 — IDOR in build-agent registration; CI/CD hijack. Exploitation attempts observed. → Upgrade to 2026.1.7, 2026.2.3, or ≥2026.3.

**PATCH THIS WEEK (4, tracked stack)**
- Kubeflow Go CVSS 9.9, Kargo Go CVSS 9.3, DevGuard Go CVSS 8.8, @opena2a/aim-sdk npm CVSS 8.1

**MONITOR**: empty (all items have patches)

**Files written:**
- `.pending-notify/security-digest-2026-12-11.md` — queued for postprocess delivery
- `memory/logs/2026-12-11.md` — log entry appended

**Sources:**
- [securityonline.info – CVE-2026-142748](https://securityonline.info/cve-watchtower/cve-2026-142748/)
- [securityonline.info – CVE-2026-131530](https://securityonline.info/cisco-secure-email-gateway-cve-2026-131530-exploited/)
- [Daily Security Review – CVE-2026-136858](https://dailysecurityreview.com/resources/jetbrains-teamcity-flaw-cve-2026-136858-cvss-9-1/)
- [York University – CVE-2026-142748](https://www.yorku.ca/uit/infosec/2026/12/09/microsoft-net-framework-remote-code-execution-vulnerability-cve-2026-142748/)
