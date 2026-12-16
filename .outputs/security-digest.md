*Security Digest — 2026-12-16*
Verdict: 2 actively exploited (KEV), 1 to schedule. _Sources: CISA KEV · GH Advisory · EPSS_

*PATCH TODAY*

• CVE-2026-123903 — VMware vCenter Server · KEV Dec 15 · EPSS 0.21 (97th %) · CVSS 9.8
Auth bypass in vmdir; unauthenticated network attacker can create admin accounts and read SSO secrets. No workaround available.
→ patch vCenter to ≥9.1.2 / ≥9.0.2.0300 / ≥8.0U3m (VMSA-2026-0011) today.

• CVE-2026-142119 — ONLYOFFICE Workspace (Linux/Mono) · KEV Dec 15 · EPSS 0.06 (94th %) · CVSS unscored
ViewState integrity check absent on Linux/Mono deployments; unauthenticated attacker gains RCE as the ONLYOFFICE service account.
→ apply ONLYOFFICE vendor patch; take off-network if patch unavailable (CISA BOD 26-04).

*PATCH THIS WEEK*

• GHSA-3jf7-33vc-hgf4 — network-ai (npm) · CVSS 8.6 · no CVE · no public PoC
APSAdapter fail-open signature verification — any caller can bypass auth and escalate privileges.
→ upgrade network-ai to ≥5.13.4.
