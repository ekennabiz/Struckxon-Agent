from tools import read_projects

from agents.finance_agent import run as finance_run
from agents.risk_agent import run as risk_run
from agents.ops_agent import run as ops_run
from agents.report_agent import run as report_run

from datetime import datetime
import os


def main():

    projects = read_projects()

    finance = finance_run(projects)
    risk = risk_run(finance)
    ops = ops_run(projects)

    final_report = report_run(finance, risk, ops)

    print("\n===== STRUCKXON MULTI-AGENT REPORT =====\n")
    print(final_report)

    os.makedirs("reports", exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    file_path = f"reports/multi_agent_{timestamp}.md"

    with open(file_path, "w") as f:
        f.write(final_report)

    print("\nREPORT SAVED:", file_path)


if __name__ == "__main__":
    main()
