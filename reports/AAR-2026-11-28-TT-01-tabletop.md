# After-action report: tabletop TT-01, "a stolen CI token" (exercise)

| | |
|---|---|
| **Date** | 28 Nov 2026, 13:04–14:04 CT (60 minutes) |
| **Type** | Tabletop exercise, **not a real incident**. Every inject was fictional except the facts about this environment, which were supplied as real. |
| **Participants** | Incident lead: P (all response roles). Facilitator and scribe: Igor. |
| **Exercise severity reached** | SEV-1 (declared at minute 20) |
| **Status** | Closed. Improvements below are owned and dated. One **real** finding came out of the exercise and is being fixed (see "Real finding"). |
| **Run log** | [`tabletop/runs/TT-01-2026-11-28-log.md`](../tabletop/runs/TT-01-2026-11-28-log.md) |

## Summary
The scenario escalated in four steps:
1. A tampered third-party GitHub Action.
2. Its malicious commit running in `cloudguard`'s Release job, which held write and signing rights.
3. A release tag and an unknown branch commit pushed by a forgotten, non-expiring, full-`repo` personal access token.
4. A student asking whether their data was safe.

The lead scoped by search rather than memory and set escalation triggers at the start. He moved to
SEV-1 when the facts changed and withdrew an earlier conclusion openly. He recognised that a valid
signature proves provenance, not integrity. He refused the convenient explanation for the token leak
because the evidence contradicted it, and wrote an honest holding reply that promised a time, not an
outcome. The exercise exposed real gaps in **this** portfolio's release design, token hygiene,
detection and preparedness (below).

## Timeline
| Minute | Inject | Decision |
|---|---|---|
| 0 | Advisory: a widely used Action tampered with for 6 h; tokens and secrets exfiltrated | Sweep all repos for use, then for runs in the window; SEV-2 provisional, with triggers for SEV-1 and SEV-4; early update to stakeholders |
| 10 | Two repos use it; `cloudguard` is pinned to a bad commit and its CI ran in the window | Challenged the inject's inconsistent timeline and widened the window; checked token permissions and secrets in scope; held SEV-2 |
| 20 | It was the Release workflow, with `contents: write` and `id-token: write` | Withdrew the minute-10 conclusion; **SEV-1**; ordered containment; v1.0.1 judged untrustworthy despite a valid attestation |
| 35 | A forgotten 14-month full-`repo` PAT pushed the tag and an unknown commit | Reframed as an account compromise; showed the Action could not have leaked the PAT; revoke everything, reset the account, treat the laptop as the suspect; assume all 31 other repos exposed |
| 45 | A student asks whether their data is safe | Honest reply with a committed update time; notification decided on what *could* have been exposed; legal advice before any "unlikely to harm" decision |
| 55 | Wrap-up | Three priority changes; went-well and do-differently lists (below) |

## Analysis (each conclusion with its evidence)
1. **The decisive weakness was a credential, not the Action.** The Action only ever saw a read-only
   `GITHUB_TOKEN`, since every workflow has carried `permissions: contents: read` since 24 Nov. It could
   not have taken the PAT. Without a long-lived, broad PAT the second incident could not happen. (Run
   log, minute 35.)
2. **Third-party code held write and signing rights in every release job.** Each repo's `release.yml`
   grants `contents: write`, `id-token: write` and `attestations: write` at job level, and a third-party
   action (`softprops/action-gh-release`) runs inside that job. (`.github/workflows/release.yml` in all
   28 showcase repos and in incident-response and phoenix.)
3. **A signed attestation would have vouched for a compromised build.** Signatures prove provenance;
   Sigstore transparency-log entries can't be revoked. The remedy is public notice and consumers checking
   the expected commit and tag. (Minute 20.)
4. **Tags are unprotected.** No repository has tag protection or a ruleset, so any token with write
   access can publish a release. (Repository settings, 28 Nov.)
5. **Detection depends on luck.** There is no runner egress logging and no alert on new tokens, tags or
   security-log events; in the scenario the first public sign was a LinkedIn post. (Minutes 10, 45.)
6. **The plan was behind the lead's judgement.** IR-PLAN rated "advisory affecting a dependency in use"
   SEV-3. The lead correctly chose SEV-2, because credential exposure can't be undone. (Minute 0; IR-PLAN
   updated the same day.)
7. **Facilitation error:** the minute-10 inject contained an impossible timeline. The lead caught it.
   Future injects are to be checked for internal consistency before the exercise.

## Real finding (outside the exercise)
To answer the minute-45 question for real, the facilitator scanned the actual private code backup
(`derry-platform-live`, all commits), printing file names and counts only.
- **Clean of:** cloud keys, GitHub tokens, private keys, Stripe and Slack secrets, WordPress database
  credentials.
- **One real shared secret,** authorising the "Derry Training Bridge" Google Apps Script (Calendar,
  Gmail and Sheets as the owner's account), sat in a theme file. The owner confirmed it was **publicly
  downloadable** (HTTP 200).
- **Response:** containment, a misuse check, rotation and clean-up were handed to igor-B on 28 Nov
  (`IGOR-B TASK — rotate Derry Bridge secret (2026-11-28)`).

This is the exercise's most valuable output: the scenario asked a question nobody had asked of the
real system.

## What went well
- "Do we use it" kept separate from "did it run in the window"; escalation and de-escalation triggers set at minute 0.
- Inconsistent information challenged rather than trusted.
- Severity raised the moment the facts changed; the earlier conclusion withdrawn openly and the reason logged.
- "A signature proves provenance, not cleanliness" stated unprompted.
- The convenient cause refused on evidence.
- The student reply: honest, specific, a committed update time, one useful action, no false reassurance.
- Notification reasoning based on what could have been exposed, with legal advice and written reasons.

## What to improve (each with an owner and a date)
| # | Improvement | Owner | Due |
|---|---|---|---|
| 1 | Inventory and revoke unneeded tokens and keys on the real GitHub account; fine-grained tokens only, each with an expiry | P | 5 Dec 2026 |
| 2 | Split every release workflow into a read-only build job and a publish job using first-party actions only | igor-A | **Done 29 Nov 2026** |
| 3 | Tag protection (rulesets) on all public repos | igor-A builds, P applies | **Done 29 Nov 2026** |
| 4 | Runner egress monitoring step in CI, plus alerts on new tokens, tags and security-log events | igor-A | 12 Dec 2026 |
| 5 | Standing task: full-history secret scan of all 32 repos (the code-backup scan done 28 Nov is the first) | igor-A | **First full scan done 28 Nov 2026**; standing |
| 6 | Preparedness pack: holding statement, named contact for student and regulator questions, jurisdiction table (by counsel), insurer and host contacts, "snapshot first" checklist | P + igor-A drafts; counsel for the table | 12 Dec 2026 |
| 7 | IR-PLAN: credential-exposure advisories default to SEV-2; any unexplained use of our own credential goes straight to SEV-1; every date in an outgoing statement is checked against the incident log | igor-A | **Done 28 Nov 2026** |
| 8 | Rotate and contain the real Derry Bridge secret | igor-B with P | **Done 30 Nov 2026** (contained 29 Nov, rotated by 30 Nov) |

### Progress (updated 30 Nov 2026)
- **2, release split:** every release workflow in the 30 public repositories now has a read-only `build` job, which is the only job that runs third-party code (the SBOM action), and a `publish` job that holds the write and signing rights and uses only GitHub's own actions and the `gh` CLI. Proven on a real release: phoenix v1.0.1 was built and attested by the new workflow (29 Nov).
- **3, tag protection:** a `protect-release-tags` ruleset on all 30 public repositories blocks deleting, moving or force-updating any `v*` tag, with no bypass, so a stolen token can no longer re-point a release tag (the technique in the Trivy compromise). Creating new tags still works.
- **5, secret scan:** a full-history scan of all 32 repositories (every branch and commit) found no errors and one real secret, the one already found in this exercise (two copies). The only other hit was a test canary, since renamed so that outside scanners stop flagging it. The scan records file, type and count only, never values.
- **8, the real secret:** downloads of the file are blocked (now 403), the value is removed from both served copies, and the old copy is moved out of the web root. The owner rotated the secret (confirmed 30 Nov), so the exposed value no longer works. A misuse check of the owner's account found no misuse. Closed.

## Evidence
- Run log: [`tabletop/runs/TT-01-2026-11-28-log.md`](../tabletop/runs/TT-01-2026-11-28-log.md) (the lead's answers summarised at each inject, with facilitator observations).
- Exercise script: [`tabletop/TT-01-ci-token-theft.md`](../tabletop/TT-01-ci-token-theft.md).
- Environment facts used: the `permissions:` blocks and `release.yml` in each repository; CloudGuard's CI runs against moto (mocked AWS).
- Real finding: the scan of the private code backup on 28 Nov (counts and file names only; no values recorded), and the owner's HTTP 200 check of the public file.
