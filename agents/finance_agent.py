def run(projects):

    results = []

    for p in projects:

        profit = p["revenue"] - (p["labor"] + p["materials"])
        margin = (profit / p["revenue"]) * 100 if p["revenue"] else 0

        results.append({
            "name": p["name"],
            "profit": profit,
            "margin": round(margin, 2)
        })

    return results
