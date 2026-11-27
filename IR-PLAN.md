# Incident response plan

**Purpose.** Detect, contain, eradicate and recover from security incidents affecting the systems
this portfolio covers, and learn from each one. Aligned to NIST SP 800-61 and CSF 2.0 Respond.

## Severity matrix
| Severity | Definition | Example | Response target |
|---|---|---|---|
| SEV-1 | Confirmed compromise of production or personal data | Student data exposed; production credentials stolen | Contain within 1 hour; updates every hour |
| SEV-2 | Confirmed compromise, no personal data, or service down | Defaced site; CI token abused | Contain within 4 hours |
| SEV-3 | Potential exposure, impact unconfirmed | Advisory affecting a dependency in use | Scope within 1 business day |
| SEV-4 | Weakness found, no exposure | Vulnerable dependency not reachable | Fix in the normal cycle |

## Roles
| Role | Responsibility |
|---|---|
| Incident lead | Owns the incident, sets severity, makes the containment call |
| Investigator | Collects and preserves evidence, builds the timeline |
| Communications | Writes internal and external updates from the templates |
| Scribe | Keeps the incident log (time, action, who, evidence) |
For a one-person team, one person holds every role; the log still records which hat each action wore.

## Lifecycle
1. **Detect and triage.** Record the signal, assign severity, open the incident log.
2. **Scope.** What could be affected, found by search or query, not by memory.
3. **Contain.** Stop the spread: revoke tokens, block the source, take the system off-line if needed.
4. **Eradicate.** Remove the cause: patch, pin, rebuild from a known-good state.
5. **Recover.** Restore service from verified backups; confirm integrity (see the recovery drills).
6. **Learn.** After-action report within 5 business days, with owned, dated improvements.

## Evidence handling
- Copy, never edit, original logs; record a SHA-256 of each item collected.
- Append each item to a tamper-evident log (Merkle-tree audit log with signed checkpoints, as in
  `crypto-audit-log`), so later alteration is detectable.
- Record who collected what, when, and where it is stored (chain of custody).

## Communication rules
- Facts only, with the time they were last confirmed; no speculation about cause or attacker.
- SEV-1/SEV-2: first update within the response target, then on the stated cadence until closed.
- Personal-data incidents: assess notification duties (for example GDPR's 72-hour rule) on day one.
