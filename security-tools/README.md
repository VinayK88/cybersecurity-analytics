# Security operations toolkit

Five standalone command-line projects turn CSV exports into JSON review queues. Each folder includes a synthetic dataset, tests, a worked example and the complete Python source.

| Project | Question addressed |
| --- | --- |
| [Access Review](access_review/) | Identify conflicting financial permissions and grants left on inactive accounts. |
| [Log Continuity](log_continuity/) | Reconstruct missing heartbeat intervals for each security log source. |
| [Restore Readiness](restore_readiness/) | Compare backup freshness and restore drill evidence with recovery objectives. |
| [Renewal Queue](renewal_queue/) | Group certificate deployments into renewal tickets and estimate affected services. |
| [Incident Clock](incident_clock/) | Measure time to acknowledgment and surface overdue open incidents by severity. |

## Run the portfolio

From this directory with Python 3.11 or newer, run the following commands. No installation, credentials or network access needed.

```sh
python3 portfolio.py
python3 portfolio.py --test
```

[Read the combined sample report](report.md). The first command regenerates it on standard output. The second runs each project's tests in isolation, then checks the sample report for changes.

To use an individual project, follow its folder instructions. The policies are illustrative. Validate thresholds and export completeness with the service owner before using results for operational decisions. These tools never change accounts, services or incident records.
