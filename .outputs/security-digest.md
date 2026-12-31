*Security Digest — 2026-12-31*
Verdict: 1 actively exploited, 2 to schedule, 1 to monitor. _Sources: KEV, GH Advisory, EPSS_

*PATCH TODAY*
- CVE-2026-160777 — HaloPSA · KEV added 2026-12-31 · EPSS 0.014 (75th pctile) · CVSS unscored
  Unauthenticated attacker bypasses auth via /api/Tickets, runs arbitrary SQL as the database login — enables admin creation, password resets, ticket deletion. Confirmed exploitation in the wild per CISA (due date 2027-01-03).
  → Apply HaloPSA vendor patch today.

*PATCH THIS WEEK*
- GHSA-cpqq-22v3-2wfm (CVE-2026-15978) — sglang (pip) · CVSS 9.1 · EPSS 0.007 · no public PoC
  Any HTTP caller can exfiltrate full model weights or silently replace them on default installs (<1.0.0); companion CVE-2026-15977 exposes configured API keys via /server_info. Both fixed in 1.0.0.
  → upgrade sglang to >=1.0.0.

- GHSA-g8j9-wcpg-fwqf (CVE-2026-161965) — rnrun (npm) · CVSS 8.6 · EPSS 0.008 · no public PoC
  Dev server executes untrusted npm lifecycle scripts server-side and binds all interfaces on React Native builds — any LAN host can reach it.
  → upgrade rnrun to >=0.4.0.

*MONITOR*
- GHSA-q7pr-3hx6-cgc4 (CVE-2026-161201) — smallvec (crates.io) · use-after-free · no stable fix (2.0.0-rc.1 only)
  Safe Cow::Owned conversion leaves SmallVec owning freed memory. Stable patch not yet released.
  → track smallvec 2.0.0 stable; audit Cargo workspace for direct smallvec users.
