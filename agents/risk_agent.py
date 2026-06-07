def run(finance_data):

    results = []

    for p in finance_data:

        alerts = []

        if p["margin"] < 20:
            alerts.append("LOW_MARGIN")

        if p["profit"] < 0:
            alerts.append("LOSS")

        if not alerts:
            alerts.append("OK")

        results.append({
            "name": p["name"],
            "alerts": alerts
        })

    return results
