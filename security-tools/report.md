# Security operations review

Synthetic snapshot · 1 December 2026 · 12:00 UTC

| Project | Review items |
| --- | ---: |
| [Access Review](access_review/) | 3 |
| [Log Continuity](log_continuity/) | 3 |
| [Restore Readiness](restore_readiness/) | 2 |
| [Renewal Queue](renewal_queue/) | 2 |
| [Incident Clock](incident_clock/) | 2 |

## Access Review

**u1** (finance) — can request and approve. **u2** (sales) — inactive account retains access, unused grant for at least 90 days. **u4** (ops) — unused grant for at least 90 days.


## Log Continuity

**cloud** missed 1 scheduled heartbeat(s) after 2026-12-01T11:45:00+00:00 (still open). **identity** missed 2 scheduled heartbeat(s) after 2026-12-01T11:00:00+00:00 (recovered). **identity** missed 3 scheduled heartbeat(s) after 2026-12-01T11:30:00+00:00 (still open).


## Restore Readiness

**billing** — restore exceeded RTO. **ledger** — snapshot older than RPO, failed drill, drill overdue.


## Renewal Queue

**cert-b** is expired for portal (web). **cert-a** is due for renewal for checkout, refunds (payments).


## Incident Clock

**I2** awaiting acknowledgment, 45 minutes over target. **I3** acknowledged, 30 minutes over target.
