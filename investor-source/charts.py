"""SVG charts from model.json, shared by the memo and the deck."""
import json
d = json.load(open("model.json"))
rows = d["rows"]
RAISE = 750000
INK, MUTED, LINE, BRAND, SAFE, RED = "#0f1419", "#6b7682", "#e3e7eb", "#e8a317", "#1f8a4c", "#c0392b"

def k(v):
    return f"${v/1000:,.0f}k" if abs(v) < 1e6 else f"${v/1e6:,.2f}M"

def cost_rev_chart(w=640, h=230, fs=10):
    pad_l, pad_b, pad_t = 46, 26, 14
    cw, ch = w - pad_l - 8, h - pad_b - pad_t
    top = 80000
    bw = cw / 24
    s = [f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Inter,sans-serif" font-size="{fs}">']
    for t in range(0, top + 1, 20000):
        y = pad_t + ch - ch * t / top
        s.append(f'<line x1="{pad_l}" x2="{w-8}" y1="{y:.1f}" y2="{y:.1f}" stroke="{LINE}"/>')
        s.append(f'<text x="{pad_l-6}" y="{y+3:.1f}" text-anchor="end" fill="{MUTED}">{k(t)}</text>')
    for i, r in enumerate(rows):
        x = pad_l + i * bw
        hc = ch * r["cost"] / top; hr = ch * r["rev"] / top
        s.append(f'<rect x="{x+bw*0.12:.1f}" y="{pad_t+ch-hc:.1f}" width="{bw*0.38:.1f}" height="{hc:.1f}" fill="#c9d0d6" rx="1.5"/>')
        s.append(f'<rect x="{x+bw*0.5:.1f}" y="{pad_t+ch-hr:.1f}" width="{bw*0.38:.1f}" height="{hr:.1f}" fill="{BRAND}" rx="1.5"/>')
        if r["m"] in (1, 6, 12, 18, 24):
            s.append(f'<text x="{x+bw/2:.1f}" y="{h-8}" text-anchor="middle" fill="{MUTED}">M{r["m"]}</text>')
    s.append(f'<rect x="{pad_l+4}" y="{pad_t}" width="9" height="9" fill="#c9d0d6"/><text x="{pad_l+17}" y="{pad_t+8}" fill="{INK}">Monthly costs</text>')
    s.append(f'<rect x="{pad_l+110}" y="{pad_t}" width="9" height="9" fill="{BRAND}"/><text x="{pad_l+123}" y="{pad_t+8}" fill="{INK}">Monthly revenue (base case)</text>')
    s.append("</svg>")
    return "".join(s)

def cash_chart(w=640, h=200, fs=10):
    pad_l, pad_b, pad_t = 46, 26, 14
    cw, ch = w - pad_l - 85, h - pad_b - pad_t
    top = 800000
    base, cons, zero = [RAISE], [RAISE], [RAISE]
    cb = cc = cz = RAISE
    for i, r in enumerate(rows):
        cb += r["rev"] - r["cost"]
        cc += (rows[i-3]["rev"] * 0.4 if i >= 3 else 0) - r["cost"]
        cz -= r["cost"]
        base.append(cb); cons.append(cc); zero.append(cz)
    def pts(series):
        return " ".join(f"{pad_l + cw*i/24:.1f},{pad_t + ch - ch*max(v,-100000)/top:.1f}" for i, v in enumerate(series))
    s = [f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Inter,sans-serif" font-size="{fs}">']
    for t in range(0, top + 1, 200000):
        y = pad_t + ch - ch * t / top
        s.append(f'<line x1="{pad_l}" x2="{pad_l+cw}" y1="{y:.1f}" y2="{y:.1f}" stroke="{LINE}"/>')
        s.append(f'<text x="{pad_l-6}" y="{y+3:.1f}" text-anchor="end" fill="{MUTED}">{k(t)}</text>')
    for m in (0, 6, 12, 18, 24):
        s.append(f'<text x="{pad_l+cw*m/24:.1f}" y="{h-8}" text-anchor="middle" fill="{MUTED}">M{m}</text>')
    for series, col, name, dash in ((base, BRAND, "Base case", ""), (cons, INK, "Conservative", ""), (zero, RED, "Zero revenue", ' stroke-dasharray="4 3"')):
        s.append(f'<polyline points="{pts(series)}" fill="none" stroke="{col}" stroke-width="2"{dash}/>')
        y = pad_t + ch - ch * max(series[-1], -100000) / top
        s.append(f'<text x="{pad_l+cw+5}" y="{y+3:.1f}" fill="{col}" font-weight="600">{name}</text>')
    s.append("</svg>")
    return "".join(s), base, cons, zero

def funds_bars(fs=10):
    cats = d["cats18"]; tot = sum(cats.values())
    order = ["Team", "Security", "Infrastructure & data", "Go-to-market", "Legal & company", "Tools & misc"]
    out = []
    for c in order:
        v = cats[c]
        out.append(f'<div class="fb"><span class="fl">{c}</span><span class="fbar"><i style="width:{v/tot*100/0.6:.1f}%"></i></span><span class="fv">{k(v)} · {v/tot:.0%}</span></div>')
    return "".join(out), tot

if __name__ == "__main__":
    svg, base, cons, zero = cash_chart()
    print("zero-revenue cash at M18", round(zero[18]), "conservative low", round(min(cons)))
