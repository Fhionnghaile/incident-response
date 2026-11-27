# Tabletop TT-01: a stolen CI token (60 minutes)

**Objective.** Practise scoping, containment and communication for a supply-chain attack on CI.
**Participants.** Incident lead, investigator, communications, scribe (one person may hold several).
**Ground rules.** Decide with the information given; say what you would check and how.

## Scenario
A public advisory reports that a widely used GitHub Action was tampered with for 6 hours yesterday
and exfiltrated `GITHUB_TOKEN` and any secrets in the job's environment.

## Injects
| Minute | Inject | Questions for the team |
|---|---|---|
| 0 | The advisory is published | How do you find out in minutes whether any repository uses the action? |
| 10 | Two repositories used it; one ran during the window | What could the token do? What do the logs show? |
| 20 | That job held a deploy secret for the website | Contain: what is revoked, in what order, by whom? |
| 35 | An unknown commit appears on a branch | Eradicate: how is the repository returned to a known-good state? |
| 45 | A student emails asking whether their data is safe | Communicate: what do you say, and what can you not yet say? |
| 55 | Wrap-up | What would have prevented this? (Pinning by SHA, read-only tokens, short-lived credentials) |

## Facilitator notes
- Expected answers: a search across all workflow files; job logs for the window; revoke the deploy
  secret first, then rotate; restore the branch from a protected reference; a holding statement
  with facts and the time of the next update.
- After the exercise, write `reports/AAR-TT-01-<date>.md` from `templates/post-incident-review.md`.
