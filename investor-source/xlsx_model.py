"""Editable Excel version of the Baret financial model (formulas, blue inputs)."""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L

wb = Workbook()
A = wb.active; A.title = "Assumptions"
BLUE = Font(color="0000FF"); BOLD = Font(bold=True); H = Font(bold=True, size=13)
FILL = PatternFill("solid", fgColor="F2F4F6"); thin = Border(bottom=Side(style="thin", color="CCCCCC"))
USD = '"$"#,##0;[Red]-"$"#,##0'; USD3 = '"$"0.0000'

A["A1"] = "Baret — pre-seed financial model (USD)"; A["A1"].font = H
A["A2"] = "Blue cells are inputs. Change them and every other sheet recalculates. M1 = first month after the round closes (assumed Jan 2027)."
r = 4
def sec(t):
    global r
    A.cell(r, 1, t).font = BOLD; A.cell(r, 1).fill = FILL; r += 1
def inp(name, val, fmt=None, note=""):
    global r
    A.cell(r, 1, name); c = A.cell(r, 2, val); c.font = BLUE
    if fmt: c.number_format = fmt
    A.cell(r, 3, note).font = Font(italic=True, color="777777"); r += 1
    return f"Assumptions!$B${r-1}"

sec("Raise")
RAISE = inp("Amount raised", 750000, USD)
CAP = inp("Post-money SAFE valuation cap", 8000000, USD)
A.cell(r, 1, "Investor ownership at cap"); A.cell(r, 2, f"={RAISE}/{CAP}").number_format = "0.0%"; r += 2

sec("Team (monthly gross salary, start month, end month)")
A.cell(r, 1, "Role").font = BOLD; A.cell(r, 2, "Monthly").font = BOLD; A.cell(r, 3, "Start M").font = BOLD; A.cell(r, 4, "End M").font = BOLD; r += 1
team = [("Founder / CEO & lead engineer", 4000, 1, 24), ("Senior protocol & backend engineer", 6000, 2, 24),
        ("SDK & integrations engineer", 5000, 4, 24), ("DevRel / business development", 4500, 6, 24),
        ("Security researcher (part-time)", 3000, 3, 14)]
TEAM = []
for n, s, a, b in team:
    A.cell(r, 1, n)
    for j, v in enumerate((s, a, b)):
        c = A.cell(r, 2 + j, v); c.font = BLUE
    A.cell(r, 2).number_format = USD
    TEAM.append(r); r += 1
OVER = inp("Payroll overhead (taxes, benefits, provider)", 0.15, "0%"); r += 1

sec("One-off costs (amount, month)")
A.cell(r, 1, "Item").font = BOLD; A.cell(r, 2, "Amount").font = BOLD; A.cell(r, 3, "Month").font = BOLD; A.cell(r, 4, "Category").font = BOLD; r += 1
oneoff = [("Incorporation, IP assignment, contributor agreements", 15000, 1, "Legal & company"),
          ("Audit 1: EVM vault + policy module", 45000, 4, "Security"),
          ("Terms, privacy, token/regulatory opinion", 10000, 5, "Legal & company"),
          ("Audit 2: Soroban MerchantSpendPolicy", 35000, 6, "Security"),
          ("Bug bounty pool", 20000, 7, "Security"),
          ("Mainnet launch marketing", 10000, 7, "Go-to-market"),
          ("Re-audit / new modules", 15000, 9, "Security")]
ONE = []
for n, v, m, cat in oneoff:
    A.cell(r, 1, n); c = A.cell(r, 2, v); c.font = BLUE; c.number_format = USD
    A.cell(r, 3, m).font = BLUE; A.cell(r, 4, cat); ONE.append(r); r += 1
r += 1

sec("Recurring costs (monthly)")
INF1 = inp("Infrastructure M1–M3 (RPC, servers, indexer, data)", 1500, USD)
INF2 = inp("Infrastructure M4–M12", 3000, USD)
INF3 = inp("Infrastructure M13+", 4500, USD)
ACC = inp("Accounting (from M2)", 1000, USD)
GTM = inp("Events, travel, integration bounties (from M3)", 3000, USD)
TOOLS = inp("Tools & misc", 500, USD); r += 1

sec("Revenue (base case — assumptions, not a forecast)")
PRICE = inp("Price per check (x402)", 0.005, USD3)
COGS = inp("Variable cost per check (trace RPC, data)", 0.0008, USD3)
CH0 = inp("Paid checks in first paid month", 100000, "#,##0")
CHM = inp("First paid month", 7, None)
G1 = inp("Monthly growth of checks to M18", 0.30, "0%")
G2 = inp("Monthly growth of checks after M18", 0.15, "0%")
PB = inp("Builder plan price / month", 99, USD)
NB = inp("New Builder customers per month (from M7)", 2, None)
PG = inp("Growth plan price / month", 499, USD)
NG = inp("New Growth customers per month (from M9)", 1, None)
PS = inp("Scale plan price / month", 1500, USD)
NS = inp("New Scale customers per month (from M13)", 0.5, None)
EV = inp("Enterprise contract value / year", 40000, USD)
PIL = inp("Paid enterprise pilot (one-off, M10)", 15000, USD)
A.cell(r, 1, "Enterprise contracts signed in months"); r += 1
ENT = []
for m in (13, 16, 20, 23):
    A.cell(r, 1, "  contract start month"); A.cell(r, 2, m).font = BLUE; ENT.append(f"Assumptions!$B${r}"); r += 1
A.column_dimensions["A"].width = 52; A.column_dimensions["B"].width = 16; A.column_dimensions["C"].width = 12; A.column_dimensions["D"].width = 18
A.column_dimensions["C"].width = 60

# ---- Monthly ----
M = wb.create_sheet("Monthly")
M["A1"] = "Monthly plan"; M["A1"].font = H
M.cell(3, 1, "Month").font = BOLD
months = [f"{['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][(m-1)%12]} {2027+(m-1)//12}" for m in range(1, 25)]
for m in range(1, 25):
    M.cell(2, m + 1, m).font = Font(color="999999"); M.cell(3, m + 1, months[m-1]).font = BOLD
    M.column_dimensions[L(m + 1)].width = 11
M.column_dimensions["A"].width = 40
row = 4
def line(name, f, fmt=USD, bold=False):
    global row
    M.cell(row, 1, name).font = BOLD if bold else Font()
    for m in range(1, 25):
        c = M.cell(row, m + 1, f(m, L(m + 1))); c.number_format = fmt
        if bold: c.font = BOLD
    row += 1
    return row - 1

def sect(t):
    global row
    M.cell(row, 1, t).font = BOLD; M.cell(row, 1).fill = FILL; row += 1

sect("Costs")
tr = []
for i, rr in enumerate(TEAM):
    tr.append(line(f"  {team[i][0]}", lambda m, c, rr=rr: f"=IF(AND({c}$2>=Assumptions!$C${rr},{c}$2<=Assumptions!$D${rr}),Assumptions!$B${rr}*(1+{OVER}),0)"))
TEAMR = line("Team", lambda m, c: f"=SUM({c}{tr[0]}:{c}{tr[-1]})", bold=True)
CHK = None
def oneoff_sum(cat):
    return lambda m, c: "=" + "+".join(f"IF(AND({c}$2=Assumptions!$C${o},Assumptions!$D${o}=\"{cat}\"),Assumptions!$B${o},0)" for o in ONE)
SEC = line("Security (audits, bounty)", oneoff_sum("Security"))
row_checks_placeholder = row  # filled after revenue rows exist
INFR = row; row += 1
LEG = line("Legal & company", lambda m, c: f"=IF({c}$2>=2,{ACC},0)+" + oneoff_sum("Legal & company")(m, c)[1:])
GTMR = line("Go-to-market", lambda m, c: f"=IF({c}$2>=3,{GTM},0)+" + oneoff_sum("Go-to-market")(m, c)[1:])
TOOLR = line("Tools & misc", lambda m, c: f"={TOOLS}")
COST = line("Total costs", lambda m, c: f"={c}{TEAMR}+{c}{SEC}+{c}{INFR}+{c}{LEG}+{c}{GTMR}+{c}{TOOLR}", bold=True)
row += 1
sect("Revenue drivers")
CHK = line("Paid checks", lambda m, c: f"=IF({c}$2<{CHM},0,IF({c}$2={CHM},{CH0},{L(m)}{row}*(1+IF({c}$2<=18,{G1},{G2}))))" if m > 1 else f"=IF({c}$2={CHM},{CH0},0)", fmt="#,##0")
NBR = line("Builder customers", lambda m, c: f"=IF({c}$2>=7,({c}$2-6)*{NB},0)", fmt="#,##0")
NGR = line("Growth customers", lambda m, c: f"=IF({c}$2>=9,({c}$2-8)*{NG},0)", fmt="#,##0")
NSR = line("Scale customers", lambda m, c: f"=IF({c}$2>=13,ROUNDDOWN(({c}$2-12)*{NS},0),0)", fmt="#,##0")
ENR = line("Enterprise contracts", lambda m, c: "=" + "+".join(f"IF({c}$2>={e},1,0)" for e in ENT), fmt="0")
row += 1
sect("Revenue")
R1 = line("Pay-per-check (x402)", lambda m, c: f"={c}{CHK}*{PRICE}")
R2 = line("Subscriptions", lambda m, c: f"={c}{NBR}*{PB}+{c}{NGR}*{PG}+{c}{NSR}*{PS}")
R3 = line("Enterprise", lambda m, c: f"={c}{ENR}*{EV}/12+IF({c}$2=10,{PIL},0)")
REV = line("Total revenue (MRR)", lambda m, c: f"={c}{R1}+{c}{R2}+{c}{R3}", bold=True)
ARR = line("Run-rate ARR", lambda m, c: f"={c}{REV}*12")
row += 1
NET = line("Net cash flow", lambda m, c: f"={c}{REV}-{c}{COST}", bold=True)
CASH = line("Cash at month end", lambda m, c: f"={RAISE}+{c}{NET}" if m == 1 else f"={L(m)}{row}+{c}{NET}", bold=True)
# infra row (needs CHK)
M.cell(INFR, 1, "Infrastructure & data (incl. per-check cost)")
for m in range(1, 25):
    c = L(m + 1)
    M.cell(INFR, m + 1, f"=IF({c}$2<=3,{INF1},IF({c}$2<=12,{INF2},{INF3}))+{c}{CHK}*{COGS}").number_format = USD
M.freeze_panes = "B4"

# ---- Summary ----
S = wb.create_sheet("Summary", 1)
S["A1"] = "Summary"; S["A1"].font = H
items = [
    ("Amount raised", f"={RAISE}", USD), ("Post-money cap", f"={CAP}", USD), ("Investor ownership", f"={RAISE}/{CAP}", "0.0%"),
    ("Total costs, months 1–18", f"=SUM(Monthly!B{COST}:S{COST})", USD),
    ("Total costs, months 1–24", f"=SUM(Monthly!B{COST}:Y{COST})", USD),
    ("Revenue, months 1–18 (base case)", f"=SUM(Monthly!B{REV}:S{REV})", USD),
    ("Lowest cash balance in 24 months", f"=MIN(Monthly!B{CASH}:Y{CASH})", USD),
    ("Runway with zero revenue (months)", f"={RAISE}/AVERAGE(Monthly!B{COST}:S{COST})", "0.0"),
    ("ARR at month 12", f"=Monthly!M{ARR}", USD), ("ARR at month 18", f"=Monthly!S{ARR}", USD), ("ARR at month 24", f"=Monthly!Y{ARR}", USD),
]
for i, (n, f, fmt) in enumerate(items, start=3):
    S.cell(i, 1, n); c = S.cell(i, 2, f); c.number_format = fmt; c.font = BOLD
S.column_dimensions["A"].width = 40; S.column_dimensions["B"].width = 18
wb.save("Baret-Financial-Model.xlsx")
print("ok")
