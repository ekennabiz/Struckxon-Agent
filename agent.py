from tools import read_projects, analyze_project
from datetime import datetime
import os

def main():

    projects = read_projects()

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    report_lines = []
    report_lines.append("STRUCKXON AUTO SYSTEM REPORT\n")

    summary = {
        "total": 0,
        "critical": 0,
        "ok": 0
    }

    for p in projects:

        alerts = analyze_project(p)

        if "LOW_MARGIN" in alerts or "LOSS" in alerts or "HIGH_LABOR" in alerts:
            status = "CRITICAL"
            summary["critical"] += 1
        else:
            status = "OK"
            summary["ok"] += 1

        summary["total"] += 1

        line = f"""
Project: {p['name']}
Profit: {p['profit']}
Margin: {p['margin']}%
Status: {status}
Alerts: {', '.join(alerts)}
"""

        print(line)
        report_lines.append(line)

    summary_text = f"""
SUMMARY
Total Projects: {summary['total']}
Critical: {summary['critical']}
OK: {summary['ok']}
Generated: {timestamp}
"""

    print(summary_text)
    report_lines.append(summary_text)

    os.makedirs("reports", exist_ok=True)

    filename = f"reports/report_{timestamp.replace(':','-')}.md"

    with open(filename, "w") as f:
        f.write("\n".join(report_lines))

    obsidian_path = r"G:\Struckxon-System\Struckxon-Vault\04-Logs\system-log.md"

    with open(obsidian_path, "a") as f:
        f.write("\n\n---\n\n")
        f.write(f"## Run: {timestamp}\n\n")
        f.write(f"- Total Projects: {summary['total']}\n")
        f.write(f"- Critical: {summary['critical']}\n")
        f.write(f"- OK: {summary['ok']}\n")
        f.write(f"- Report File: {filename}\n")

    print("\nSYSTEM SYNC COMPLETE")

if __name__ == "__main__":
    main()