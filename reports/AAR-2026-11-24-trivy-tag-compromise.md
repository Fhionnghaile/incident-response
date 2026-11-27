# After-action report: Trivy GitHub Action tag compromise (CVE-2026-33634)

| | |
|---|---|
| **Date of analysis** | 24 Nov 2026 |
| **Severity (IR-PLAN)** | SEV-3: potential exposure, no confirmed impact |
| **Status** | Closed: no exposure; remediated |
| **Systems in scope** | 28 public portfolio repositories and their GitHub Actions CI |

## Summary
A critical Dependabot alert on the `securebaseline` repository traced to its CI workflow, which
referenced `aquasecurity/trivy-action@0.24.0`. On 19 March 2026 an attacker force-pushed most of
that action's version tags to commits carrying a credential stealer
([GHSA-69fq-xp46-6x23](https://github.com/aquasecurity/trivy/security/advisories/GHSA-69fq-xp46-6x23),
CVE-2026-33634). Analysis found **no exposure**: the repository was created on 16 Nov 2026, eight
months after the compromised tags were removed or repointed to safe commits, so no workflow run
could have executed the malicious code. The reference was moved to the known-safe 0.35.0 release
the same day. No credential rotation was required.

## Timeline (all times local, America/Chicago)
| When | Event |
|---|---|
| 19 Mar 2026 | Attacker force-pushes 76 of 77 `trivy-action` tags and all `setup-trivy` tags (vendor advisory) |
| 20–23 Mar 2026 | Vendor deletes or repoints compromised tags; 0.35.0 identified as safe |
| 16 Nov 2026 | `securebaseline` repository created, CI referencing `trivy-action@0.24.0` |
| 24 Nov 2026, ~13:03 | Push to the repository reports 1 critical Dependabot alert |
| 24 Nov 2026, ~13:15 | Alert traced to the workflow's `trivy-action` reference; vendor advisory read |
| 24 Nov 2026, ~13:15 | Exposure decision: repository created after tag restoration, so no run used malicious code |
| 24 Nov 2026, ~13:20 | Reference changed to `trivy-action@0.35.0`, annotated with the CVE; local scans use Trivy 0.69.3 (known safe) |
| 24 Nov 2026, ~13:56 | Fix pushed |
| 26 Nov 2026, ~20:20 | Scope confirmed mechanically: every workflow file in all 28 repositories searched for `trivy` and `kics`; one match; no workflow references any repository secret |

## Analysis
**Was any workflow exposed?** Exposure required a workflow run that resolved a compromised tag. The
compromise window closed in March 2026; the repository's first commit is dated 16 Nov 2026. Every
run of its CI therefore resolved a restored, safe tag. **Conclusion: no exposure.**

**Were any other repositories affected?** A search of every workflow file in all 28 repositories for
`trivy` and `kics` (a sibling action compromised in the same campaign) found one reference, in
`securebaseline`. **Conclusion: one repository in scope.**

**Were secrets at risk?** No workflow in the 28 repositories references a repository secret (search of
every workflow file for `secrets.`), and GitHub's built-in token was reduced to read-only in all of them
later the same day as part of the Scorecard work.

## What went well
- The alert surfaced at push time and was traced to its cause within minutes.
- The exposure decision rests on two dates, both verifiable, and the scope on a search anyone can repeat.

## What to improve
1. **Pin actions by full commit SHA, not by tag.** A tag can be moved; a SHA cannot. This is the
   control that would have made the original attack ineffective. (Action: pin third-party actions
   in all 28 repositories; OpenSSF Scorecard's Pinned-Dependencies check will track it.)
2. **Keep tokens read-only by default** (done 24 Nov 2026 in all repositories).
3. **Treat scanners as supply chain too.** Security tooling runs with access to the code it scans;
   it deserves the same pinning and review as any dependency.

**Action status (27 Nov 2026):** item 1 done. On 26 Nov every third-party action in all 28
repositories was pinned to the commit its tag pointed to, resolved live from GitHub rather than typed
(the scorecard action was later moved to v2.4.4 and re-pinned the same way). Item 3 is covered by the
same pinning, trivy included.

## Evidence
- Advisory: GHSA-69fq-xp46-6x23 / CVE-2026-33634 (linked above).
- Repository history: first commit of `securebaseline`, 16 Nov 2026.
- Fix: the `securebaseline` commit "Pass all CI gates…" of 24 Nov 2026 (`.github/workflows/ci.yml`).

## Lesson about this report itself
The portfolio-wide search was run two days after the fix, not before it. The order should have been
scope first, fix second; the result happened not to change, but the timeline records it honestly.
