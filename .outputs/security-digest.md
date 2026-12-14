*Security Digest — 2026-12-14*
Verdict: 3 actively exploited (KEV), 5 to schedule this week, 3 to monitor. _Sources: CISA KEV, GH Advisory, EPSS_

*PATCH TODAY*
• [CVE-2026-142748](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) — .NET Framework ASP.NET · KEV Dec 9 · EPSS 0.9999 · CVSS ~9.8
  Unauth code injection via crafted HTTP path → RCE on ASP.NET apps using dynamic compilation.
  → apply Microsoft security update; disable dynamic compilation as interim mitigation.

• [CVE-2026-105519](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) — Microsoft Windows IIS · KEV Dec 10 · EPSS 0.5547 · CVSS ~9.8
  Path equivalence flaw → unauth RCE via IIS (requires ASP.NET Forms auth + access restriction config).
  → apply Windows/IIS patch; restrict internet-facing IIS endpoints.

• [CVE-2026-140097](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) — Vite (npm) · KEV Dec 11 · EPSS 0.04 · CVSS ~8.1
  Improper output encoding → code injection via crafted Vite module identifiers → arbitrary exec.
  → upgrade vite to latest patched version and redeploy.

*PATCH THIS WEEK*
• [GHSA-hmvv-g278-4x95](https://github.com/advisories/GHSA-hmvv-g278-4x95) — @convex-dev/auth (npm) · CVSS 9.3 · EPSS — · PoC withheld 30d
  OTP/verification-code brute force → full account takeover. Affects OTP sign-in and Password provider.
  → upgrade @convex-dev/auth to ≥0.0.98.

• [GHSA-p8mc-r577-q897](https://github.com/advisories/GHSA-p8mc-r577-q897) — convex (npm) · CVSS 8.7 · EPSS — · PoC in advisory
  Admin key leaked from local dev server to malicious page → dev machine code execution.
  → upgrade convex to ≥1.48.0 (also fixes GHSA-qw8j-4xj7-6f28 DNS rebinding).

• [CVE-2026-145693](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) — MS Exchange Server · KEV Dec 7 · EPSS 0.238 · CVSS ~7.6
  Crafted email runs attacker script in OWA session → mail read/sent as victim.
  → apply Exchange cumulative update; restrict OWA to VPN.

• [CVE-2026-136858](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) — JetBrains TeamCity · KEV Dec 10 · EPSS 0.108 · CVSS ~9.8
  Unauth build agent impersonation → build secrets and artifact exposure.
  → upgrade TeamCity; firewall build-agent port from internet.

• [CVE-2026-131530](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) — Cisco Secure Email Gateway · KEV Dec 9 · EPSS 0.100 · CVSS ~9.8
  Crafted SMTP header triggers root-level code exec on mail gateway.
  → apply Cisco patch; add interim SMTP header sanitization rules.

*MONITOR*
• [GHSA-qw8j-4xj7-6f28](https://github.com/advisories/GHSA-qw8j-4xj7-6f28) — convex (npm) · CVSS 7.7 · fix: 1.48.0 · no EPSS
  DNS rebinding leaks dev deployment key; already bundled into convex ≥1.48.0.
  → no separate action if upgrading for GHSA-p8mc-r577-q897 above.

• [CVE-2026-147577](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) — Fortinet FortiAnalyzer/Manager · KEV Dec 10 · EPSS 0.040 · CVSS ~9.8
  Unauth HTTP/HTTPS → arbitrary admin command execution.
  → apply Fortinet update; isolate management interfaces from internet.

• [CVE-2026-145717](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) — F5 BIG-IP APM · KEV Dec 9 · EPSS 0.125 · CVSS ~9.0
  Eval injection via VDI profile → unauth code exec on traffic processor.
  → apply F5 patch; verify if VDI profile is provisioned.
