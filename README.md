# incident-response — plan, a real after-action report, and a tabletop pack

<!-- at-a-glance -->
> **An incident-response capability shown working on a real event, not only described.**  
> **Result:** one real incident analysed end to end (the March 2026 Trivy tag compromise, scoped against this portfolio on 24 Nov 2026); an IR plan with severity matrix and roles; and a tabletop **run on 28 Nov 2026** (60 minutes, escalated to SEV-1), with its after-action report. The exercise also surfaced a real exposed secret, which was then contained.  
> **Reproduce:** read `reports/AAR-2026-11-24-trivy-tag-compromise.md`; every fact in it links to its evidence. CI checks every link, required section and the absence of secrets (`tools/check_docs.py`).  
> ![CI](https://github.com/Fhionnghaile/incident-response/actions/workflows/ci.yml/badge.svg) [![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/Fhionnghaile/incident-response/badge)](https://scorecard.dev/viewer/?uri=github.com/Fhionnghaile/incident-response)
>
> **What this is worth:** Shows that when an advisory lands, the response is scoped, evidenced and closed in hours, with the decision and its reasoning written down.

## Contents
| Path | What it is |
|---|---|
| `IR-PLAN.md` | Severity matrix, roles, the response lifecycle, evidence handling, communication rules |
| `reports/AAR-2026-11-24-trivy-tag-compromise.md` | After-action report on a real supply-chain advisory affecting one of these repositories |
| `tabletop/TT-01-ci-token-theft.md` | A 60-minute tabletop exercise with injects and a facilitator guide |
| `tabletop/runs/TT-01-2026-11-28-log.md` | The run log of TT-01 on 28 Nov 2026: decisions at each inject, with facilitator observations |
| `reports/AAR-2026-11-28-TT-01-tabletop.md` | After-action report for that run: analysis with evidence, 8 owned and dated improvements |
| `templates/` | Incident log, stakeholder update, post-incident review |

## NIST CSF 2.0 mapping
RS.MA (incident management), RS.AN (analysis), RS.CO (reporting and communication), RS.MI (mitigation);
ISO/IEC 27001:2022 A.5.24 to A.5.28; SOC 2 CC7.3, CC7.4.

## Scope and honesty
The trivy after-action report covers a real event. The TT-01 report covers an exercise, labelled as
such, and was written only after the exercise had actually been run (28 Nov 2026), from its log.

## License
MIT.
