def run(projects):

    results = []

    for p in projects:

        status = "NORMAL"

        if p["labor"] > p["revenue"] * 0.5:
            status = "HIGH_LABOR"

        results.append({
            "name": p["name"],
            "status": status
        })

    return results
