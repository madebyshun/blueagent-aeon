*Security Digest — 2026-12-27*
Verdict: 0 in KEV, 3 with public PoC ready to patch today. 2 to schedule. _Sources: KEV, GH Advisory, EPSS_

*PATCH TODAY*
- [GHSA-jg5c-8mvg-5wph](https://github.com/advisories/GHSA-jg5c-8mvg-5wph) — pnpm (npm) · CVSS 10.0 · EPSS 0.014
  Path traversal via global-virtual-store version segment lets a malicious dep write files outside pnpm store at install time (enable-global-virtual-store=true). Public PoC confirmed. Affects 12.0.0–12.4.1.
  → upgrade pnpm to ≥12.10.0 and redeploy.

- [GHSA-6454-5x88-m6jw](https://github.com/advisories/GHSA-6454-5x88-m6jw) — vm2 (npm) · CVSS 10.0 · EPSS 0.005
  Promise Symbol.species hijack on host-realm Promise leaks raw host object via V8 Thrower substitution → full host RCE from sandbox. Public PoC confirmed. Affects ≤3.12.0.
  → upgrade vm2 to ≥3.12.1 and redeploy.

- [GHSA-j89j-5m6r-cr2q](https://github.com/advisories/GHSA-j89j-5m6r-cr2q) — vm2 (npm) · CVSS 10.0 · EPSS 0.006
  Nullish receiver on non-strict sloppy-mode host function returns host global → sandbox reads process, executes host commands. Public PoC confirmed. Affects ≤3.12.0.
  → upgrade vm2 to ≥3.12.1 and redeploy.

*PATCH THIS WEEK*
- [GHSA-8xxh-v4vc-qvm4](https://github.com/advisories/GHSA-8xxh-v4vc-qvm4) — openclaw (npm) · CVSS 8.8 · EPSS 0.003
  Mixed-case cron-tool payload bypasses shell-execution guard → persistent cron job executes attacker commands with host user privileges.
  → upgrade openclaw to ≥2026.7.1.

- [GHSA-26xg-pprf-xrpv](https://github.com/advisories/GHSA-26xg-pprf-xrpv) — zeep (pip) · CVSS 8.7 · EPSS 0.005
  XML Signature Wrapping in WS-Security: attacker swaps unsigned SOAP Body using any message signed by trusted party; signature check passes.
  → upgrade zeep to ≥5.0.0.
