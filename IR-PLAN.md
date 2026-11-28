# Incident response plan

**Purpose.** Detect, contain, eradicate and recover from security incidents affecting the systems
this portfolio covers, and learn from each one. Aligned to NIST SP 800-61 and CSF 2.0 Respond.

## Severity matrix
| Severity | Definition | Example | Response target |
|---|---|---|---|
| SEV-1 | Confirmed compromise of production or personal data | Student data exposed; production credentials stolen | Contain within 1 hour; updates every hour |
| SEV-2 | Confirmed compromise, no personal data, or service down; **or** an advisory involving credential or secret exposure in something we use | Defaced site; CI token abused; a tampered Action that exfiltrates tokens | Contain within 4 hours |
| SEV-3 | Potential exposure, impact unconfirmed, no credentials involved | Advisory affecting a dependency in use | Scope within 1 business day |
| SEV-4 | Weakness found, no exposure | Vulnerable dependency not reachable | Fix in the normal cycle |

**Standing rules (added after TT-01, 28 Nov 2026):**
- Any use of one of our own credentials that we can't explain is **SEV-1** at once (account compromise until proven otherwise).
- A leaked credential is exposed from the moment it leaked, so the scope window is a minimum, never a maximum.
- A valid signature or attestation proves where an artifact came from, not that it is clean.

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
  Duties follow where the affected people live as well as where the business is based.
- Every date and claim in an outgoing statement is checked against the incident log before it is sent.

## Before the day (preparedness)
- A holding statement for students and clients, and a named owner for student and regulator contact.
- A jurisdiction table (which notification laws apply, triggers and deadlines), prepared once with counsel.
- Contacts: host, payment provider, insurer, GitHub security.
- "Snapshot first" checklist: export the security log, refs, releases, settings and run logs before changing anything (retention is short).
