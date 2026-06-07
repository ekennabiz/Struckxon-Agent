import pandas as pd

def read_projects():
    df = pd.read_csv("projects.csv")

    projects = []

    for _, row in df.iterrows():

        revenue = row["Revenue"]
        labor = row["Labor"]
        materials = row["Materials"]

        profit = revenue - (labor + materials)
        margin = (profit / revenue) * 100 if revenue != 0 else 0

        project = {
            "name": row["Project"],
            "labor": labor,
            "materials": materials,
            "revenue": revenue,
            "profit": profit,
            "margin": round(margin, 2)
        }

        projects.append(project)

    return projects


def analyze_project(p):

    alerts = []

    if p["margin"] < 20:
        alerts.append("LOW_MARGIN")

    if p["labor"] > p["revenue"] * 0.5:
        alerts.append("HIGH_LABOR")

    if p["profit"] < 0:
        alerts.append("LOSS")

    if len(alerts) == 0:
        alerts.append("OK")

    return alerts

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

def ai_analyze(projects_summary):

    prompt = f"""
You are a business risk analyst.

Only analyze risks.

Do NOT calculate numbers.

Focus only on:
- Critical projects
- High labor risk
- Low margin risk

Data:
{projects_summary}
"""

    response = client.chat.completions.create(
        model="llama3.2",
        messages=[
            {"role": "system", "content": "You are a strict analyst."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content