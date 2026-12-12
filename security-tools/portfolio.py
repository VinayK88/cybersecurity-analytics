"""Run the five offline demos and render a Markdown review queue."""

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROJECTS = {
    "access_review": "Access Review",
    "log_continuity": "Log Continuity",
    "restore_readiness": "Restore Readiness",
    "renewal_queue": "Renewal Queue",
    "incident_clock": "Incident Clock",
}


def report():
    lines = ["# Security operations review", "",
             "Synthetic snapshot · 1 December 2026 · 12:00 UTC", "",
             "| Project | Review items |", "| --- | ---: |"]
    details = []
    for folder, title in PROJECTS.items():
        raw = subprocess.check_output([sys.executable, folder + ".py"],
                                      cwd=ROOT / folder, text=True)
        result = json.loads(raw)
        items = result.pop("findings")
        lines.append(f"| [{title}]({folder}/) | {len(items)} |")
        details.extend(["", f"## {title}", "", " ".join(map(describe, items)), ""])
    return "\n".join(lines + details)


def describe(item):
    if "user" in item:
        return f"**{item['user']}** ({item['team']}) — " + ", ".join(item["reasons"]) + "."
    if "source" in item:
        state = "still open" if item["ongoing"] else "recovered"
        return (f"**{item['source']}** missed {item['missed_slots']} scheduled "
                f"heartbeat(s) after {item['after']} ({state}).")
    if "service" in item:
        return f"**{item['service']}** — " + ", ".join(item["reasons"]) + "."
    if "certificate" in item:
        state = "expired" if item["expired"] else "due for renewal"
        return (f"**{item['certificate']}** is {state} for "
                + ", ".join(item["services"]) + f" ({item['owner']}).")
    action = "awaiting acknowledgment" if item["pending"] else "acknowledged"
    return f"**{item['incident']}** {action}, {item['overdue_min']:g} minutes over target."


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--test", action="store_true")
    if parser.parse_args().test:
        for folder in PROJECTS:
            subprocess.run([sys.executable, "-m", "unittest", "discover"],
                           cwd=ROOT / folder, check=True)
        if report() != (ROOT / "report.md").read_text(encoding="utf-8"):
            sys.exit("Sample report changed")
    else:
        print(report(), end="")
