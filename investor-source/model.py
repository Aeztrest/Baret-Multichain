"""Baret pre-seed financial model: 24 months from close (M1 = Jan 2027).
Prints summaries and writes model.json for the HTML pages."""
import json

MONTHS = 24
START_YEAR, START_MONTH = 2027, 1

def label(m):
    y = START_YEAR + (START_MONTH - 1 + m - 1) // 12
    mo = (START_MONTH - 1 + m - 1) % 12 + 1
    return f"{['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][mo-1]} {y}"

# ---- team (monthly gross, start month, end month) ----
TEAM = [
    ("Founder / CEO & lead engineer", 4000, 1, 24),
    ("Senior protocol & backend engineer", 6000, 2, 24),
    ("SDK & integrations engineer", 5000, 4, 24),
    ("DevRel / business development", 4500, 6, 24),
    ("Security researcher (part-time contractor)", 3000, 3, 14),
]
OVERHEAD = 0.15  # payroll taxes, benefits, payroll provider

def team_cost(m):
    return sum(s for _, s, a, b in TEAM if a <= m <= b) * (1 + OVERHEAD)

ONE_OFF = {  # month: [(category, item, amount)]
    1: [("Legal & company", "Incorporation, IP assignment, contributor agreements", 15000)],
    4: [("Security", "Audit 1: EVM vault + policy module", 45000)],
    5: [("Legal & company", "Terms, privacy policy, token/regulatory opinion", 10000)],
    6: [("Security", "Audit 2: Soroban MerchantSpendPolicy", 35000)],
    7: [("Security", "Bug bounty pool", 20000), ("Go-to-market", "Mainnet launch marketing", 10000)],
    9: [("Security", "Re-audit / new modules", 15000)],
}

def infra(m):
    return 1500 if m <= 3 else 3000 if m <= 12 else 4500

def recurring(m):
    out = {"Infrastructure & data": infra(m), "Tools & misc": 500}
    if m >= 2: out["Legal & company"] = 1000  # accounting
    if m >= 3: out["Go-to-market"] = 3000      # events, travel, integration bounties
    return out

# ---- revenue (base case) ----
PRICE_CHECK = 0.005
COST_CHECK = 0.0008
def checks(m):
    if m < 7: return 0
    v = 100_000
    for k in range(8, m + 1):
        v *= 1.30 if k <= 18 else 1.15
    return v

def subs(m):
    builder = max(0, (m - 6) * 2) if m >= 7 else 0          # $99
    growth = max(0, m - 8) if m >= 9 else 0                  # $499
    scale = max(0, (m - 12) // 2) if m >= 13 else 0          # $1,500
    return builder, growth, scale

def enterprise(m):
    n = sum(1 for s in (13, 16, 20, 23) if m >= s)
    pilot = 15000 if m == 10 else 0
    return n, n * 40000 / 12 + pilot

rows = []
cum_cost = cum_rev = 0
for m in range(1, MONTHS + 1):
    cat = {"Team": team_cost(m)}
    for k, v in recurring(m).items(): cat[k] = cat.get(k, 0) + v
    for c, _, v in ONE_OFF.get(m, []): cat[c] = cat.get(c, 0) + v
    ch = checks(m); b, g, s = subs(m); en, ent = enterprise(m)
    rev_x402 = ch * PRICE_CHECK
    rev_subs = b * 99 + g * 499 + s * 1500
    rev = rev_x402 + rev_subs + ent
    cogs = ch * COST_CHECK
    cat["Infrastructure & data"] += cogs
    cost = sum(cat.values())
    cum_cost += cost; cum_rev += rev
    rows.append(dict(m=m, label=label(m), cat=cat, cost=cost, checks=ch, builder=b, growth=g, scale=s,
                     ent_n=en, rev_x402=rev_x402, rev_subs=rev_subs, rev_ent=ent, rev=rev,
                     net=rev - cost, cum_cost=cum_cost, cum_rev=cum_rev, cum_net=cum_rev - cum_cost))

def total(a, b, key):
    return sum(r[key] for r in rows if a <= r["m"] <= b)

cats = {}
for r in rows[:18]:
    for k, v in r["cat"].items(): cats[k] = cats.get(k, 0) + v

burn18 = total(1, 18, "cost"); rev18 = total(1, 18, "rev")
need18 = -min(r["cum_net"] for r in rows[:18])
print("18-mo gross spend", round(burn18), "rev", round(rev18), "max cumulative deficit", round(need18))
print("24-mo max deficit", round(-min(r["cum_net"] for r in rows)))
for k, v in sorted(cats.items(), key=lambda x: -x[1]): print(f"  {k:28s} {v:10,.0f} {v/burn18:5.1%}")
for m in (6, 9, 12, 15, 18, 21, 24):
    r = rows[m-1]
    print(m, r["label"], f"checks {r['checks']:,.0f} subs {r['builder']}/{r['growth']}/{r['scale']} ent {r['ent_n']} MRR {r['rev']:,.0f} ARR {r['rev']*12:,.0f} burn {r['cost']:,.0f} cum {r['cum_net']:,.0f}")

json.dump(dict(rows=rows, cats18=cats, burn18=burn18, rev18=rev18, need18=need18,
               team=TEAM, overhead=OVERHEAD, one_off={k: v for k, v in ONE_OFF.items()},
               price_check=PRICE_CHECK, cost_check=COST_CHECK),
          open("model.json", "w"), indent=1)
