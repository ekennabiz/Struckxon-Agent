def run(finance, risk, ops):

    report = []

    for f in finance:

        name = f["name"]

        r = next(x for x in risk if x["name"] == name)
        o = next(x for x in ops if x["name"] == name)

        report.append(f"""
Project: {name}
Profit: {f['profit']}
Margin: {f['margin']}%
Risk: {', '.join(r['alerts'])}
Ops Status: {o['status']}
-------------------------
""")

    return "\n".join(report)
