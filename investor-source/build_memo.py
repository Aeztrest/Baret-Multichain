"""Builds memo.html (the detailed investment memo) from model.json."""
import json
from charts import cost_rev_chart, cash_chart, funds_bars, k, rows, d

cash_svg, base, cons, zero = cash_chart()
funds_html, tot18 = funds_bars()
R = lambda m: rows[m - 1]

def arr(m): return k(R(m)["rev"] * 12)
def cons_arr(m): return k(rows[m - 4]["rev"] * 0.4 * 12)

hire = "".join(f"<tr><td>{n}</td><td>M{a}</td><td>${s:,}</td></tr>" for n, s, a, b in d["team"])

monthly_tbl = "".join(
    f"<tr><td>{r['label']}</td><td>{k(r['cost'])}</td><td>{k(r['rev'])}</td><td>{r['checks']:,.0f}</td><td>{r['builder']}/{r['growth']}/{r['scale']}</td><td>{r['ent_n']}</td><td>{k(750000 + r['cum_net'])}</td></tr>"
    for r in rows if r["m"] in (3, 6, 9, 12, 15, 18, 21, 24))

html = open("memo_template.html", encoding="utf-8").read()
for key, val in {
    "{{COST_REV}}": cost_rev_chart(), "{{CASH}}": cash_svg, "{{FUNDS}}": funds_html,
    "{{TOT18}}": k(tot18), "{{HIRE}}": hire, "{{MONTHLY}}": monthly_tbl,
    "{{ARR12}}": arr(12), "{{ARR18}}": arr(18), "{{ARR24}}": arr(24),
    "{{CARR12}}": cons_arr(12), "{{CARR18}}": cons_arr(18), "{{CARR24}}": cons_arr(24),
    "{{ZERO18}}": k(zero[18]), "{{REV18}}": k(d["rev18"]), "{{BURNAVG}}": k(tot18 / 18),
    "{{LOWBASE}}": k(min(base)),
}.items():
    html = html.replace(key, val)
open("memo.html", "w", encoding="utf-8").write(html)
print("memo.html written; leftover placeholders:", html.count("{{"))
