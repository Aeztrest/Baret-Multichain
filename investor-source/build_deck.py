"""Replaces the deck's back half (Why now .. The raise) with market, competition,
business model, financials, ask and milestones slides."""
import re
from charts import cost_rev_chart, cash_chart, funds_bars, k, rows, d

html = open("deck.html", encoding="utf-8").read()
start = html.index('<section class="s">\n  <div class="k">Why now</div>')
end = html.index('<section class="s cover">\n  <div class="k" style="color:var(--brand)">Founder</div>')
funds, tot = funds_bars()
cash_svg, base, cons, zero = cash_chart(w=640, h=230, fs=10)
R = lambda m: rows[m - 1]

slides = f'''<section class="s">
  <div class="k">Why now</div>
  <h1>Agents and stablecoins now move money with no human at the confirm screen.</h1>
  <div class="body cols c3">
    <div class="card"><b>Agents got wallets</b><span>Coinbase launched Agentic Wallets in Feb 2026 with session caps and per-transaction limits. x402 reached ~165M transactions and 69,000 active agents by April 2026.</span></div>
    <div class="card"><b>Payment chains went live</b><span>Circle's Arc reached mainnet on 2026-09-16 with USDC as gas and BlackRock, DTCC, Visa and Mastercard among validators. Stablecoin supply: ~$301B.</span></div>
    <div class="card"><b>Caps are not a verdict</b><span>A capped agent can still sign a malicious approval within its cap. Nobody neutral checks what the agent signs, on any chain, under the owner's rules.</span></div>
  </div>
  <div class="src">Coinbase via presenc.ai / Decrypt · Circle press release 2026-09-16 · DefiLlama 2026-10-21</div>
  <div class="num">7</div>
</section>

<section class="s">
  <div class="k">Market · wallet security</div>
  <h1>Wallets pay for pre-sign security — and buy the companies that do it.</h1>
  <div class="body">
  <table>
    <tr><th>Company</th><th>Signal</th><th>What it tells us</th></tr>
    <tr><td><b>Blockaid</b></td><td>$50M Series B (Feb 2025) · $83M total · in MetaMask, Coinbase Wallet, OpenSea, Uniswap, OKX</td><td>The category is venture-scale</td></tr>
    <tr><td><b>Hypernative</b></td><td>$40M Series B (Jun 2025) · 200+ customers · adding wallet transaction protection</td><td>Protocol security moves toward the signature</td></tr>
    <tr><td><b>Blowfish</b></td><td>Acquired by Phantom (Nov 2024)</td><td rowspan="3" style="vertical-align:middle"><b>Exit path:</b> large wallets buy this capability rather than build it</td></tr>
    <tr><td><b>Wallet Guard</b></td><td>Acquired by Consensys for MetaMask</td></tr>
    <tr><td><b>Pocket Universe</b></td><td>Acquired by Kerberus (Aug 2025), ~200k users</td></tr>
  </table>
  <div class="cols c2" style="margin-top:6mm">
    <div class="big"><b>$75M+</b><span>saved for Coinbase Wallet users in five months by pre-sign scanning (The Block, Mar 2024)</span></div>
    <div class="big"><b>−83%</b><span>drainer losses 2025 vs 2024 as wallets adopted scanning — the check works (ScamSniffer)</span></div>
  </div>
  </div>
  <div class="num">8</div>
</section>

<section class="s">
  <div class="k">Market · agent payments & size</div>
  <h1>The agent side is early, fast and unprotected.</h1>
  <div class="body cols c2" style="gap:12mm">
    <div>
      <ul class="l">
        <li><b>$115M</b>raised by agent-payment startups in 2026 to 19 Oct, up from $81M in 2025 (Dealroom)</li>
        <li><b>$30M · $8.3M</b>Natural Series A (Jul 2026) · Nava seed for the trust layer of financial agents (Apr 2026)</li>
        <li><b>$190–385B</b>US agentic commerce GMV by 2030 (Morgan Stanley); McKinsey: up to $1T US, $3–5T global</li>
        <li><b>~$19M</b>Visa's estimate of real x402 volume today: early, and honest about it</li>
      </ul>
    </div>
    <div>
      <table>
        <tr><th>Bottom-up, years 3–4</th><th>Assumption</th><th>Annual</th></tr>
        <tr><td>Wallets & dapps</td><td>2,000 × $3k</td><td>$6M</td></tr>
        <tr><td>Agent checks</td><td>1B × $0.005</td><td>$5M</td></tr>
        <tr><td>Enterprise</td><td>100 × $50k</td><td>$5M</td></tr>
        <tr><td colspan="2"><b>Serviceable, near term</b></td><td><b>~$16M</b></td></tr>
      </table>
      <div class="src" style="margin-top:3mm">Agent revenue scales with the number of agent transactions, not crypto prices. Category reports size "blockchain security" at $13.7–63B by 2030; definitions differ 5x, so we use them only as context.</div>
    </div>
  </div>
  <div class="num">9</div>
</section>

<section class="s">
  <div class="k">Competition</div>
  <h1>Everyone else owns the rules. Baret gives them to the signer.</h1>
  <div class="body">
  <table>
    <tr><th>Category</th><th>Examples</th><th>Who decides</th><th>What Baret adds</th></tr>
    <tr><td><b>Wallet-embedded scanning</b></td><td>Blockaid</td><td>Vendor</td><td>Open to any signer; agents first-class</td></tr>
    <tr><td><b>Wallet with own simulation</b></td><td>Rabby, Phantom</td><td>Wallet</td><td>Across wallets and chains</td></tr>
    <tr><td><b>Protocol monitoring</b></td><td>Hypernative</td><td>Vendor</td><td>Per-signature verdict for users and agents</td></tr>
    <tr><td><b>Agent wallet guardrails</b></td><td>Coinbase Agentic Wallets</td><td>Owner, inside one provider</td><td>Content-aware verdict + non-custodial on-chain policy, any provider</td></tr>
    <tr><td><b>Agent trust layers</b></td><td>Nava</td><td>Vendor</td><td>Chain-native enforcement, open SDK, live on mainnet</td></tr>
  </table>
  </div>
  <div class="num">10</div>
</section>

<section class="s">
  <div class="k">Business model</div>
  <h1>Three ways to pay, one engine.</h1>
  <div class="body cols c3">
    <div class="card"><b>Pay per check</b><span><span style="font-size:22pt;color:var(--ink);font-weight:800;display:block;margin:1mm 0 2mm">$0.005</span>per verdict, paid by the agent over x402. No account, no sales call.</span></div>
    <div class="card"><b>API plans</b><span><span style="font-size:22pt;color:var(--ink);font-weight:800;display:block;margin:1mm 0 2mm">$99 – $1,500+</span>per month for wallets and dapps. Free tier 10k checks; SLA on Scale.</span></div>
    <div class="card"><b>Enterprise & compliance</b><span><span style="font-size:22pt;color:var(--ink);font-weight:800;display:block;margin:1mm 0 2mm">$25–100k</span>per year: custom policy, identity checks, reporting for issuers and PSPs.</span></div>
  </div>
  <div class="sub" style="font-size:12.5pt">Variable cost per check ≈ $0.0008 (trace RPC + data) → <b>~84% gross margin</b>. On-chain limits are free: they drive paid checks.</div>
  <div class="num">11</div>
</section>

<section class="s">
  <div class="k">Financial plan · base case</div>
  <h1>Funded to survive zero revenue; built to reach seed metrics.</h1>
  <div class="body cols c2" style="grid-template-columns:1.25fr 1fr;gap:10mm;align-items:center">
    <div>{cost_rev_chart(w=640, h=260, fs=11)}</div>
    <div class="cols c2" style="gap:6mm">
      <div class="big"><b>{k(R(12)["rev"]*12)}</b><span>ARR month 12</span></div>
      <div class="big"><b>{k(R(18)["rev"]*12)}</b><span>ARR month 18</span></div>
      <div class="big"><b>{k(R(24)["rev"]*12)}</b><span>ARR month 24</span></div>
      <div class="big"><b>M20</b><span>monthly break-even (base)</span></div>
    </div>
  </div>
  <div class="src">Base case from stated assumptions: paid checks from month 7 at 100k/mo growing 30%/mo; 2 Builder + 1 Growth plans added a month; enterprise contracts from month 13. Conservative case (40% of revenue, 3 months later): {k(rows[14]["rev"]*0.4*12)} ARR at month 18. Editable model attached.</div>
  <div class="num">12</div>
</section>

<section class="s">
  <div class="k">The ask</div>
  <h1>$750k pre-seed · post-money SAFE · $8M cap</h1>
  <div class="body cols c2" style="gap:14mm;align-items:start">
    <div>
      <div style="font-size:12pt;color:var(--muted);margin-bottom:3mm">Use of funds, months 1–18 ({k(tot)})</div>
      <style>.fb{{display:grid;grid-template-columns:52mm 1fr 34mm;align-items:center;gap:4mm;margin:3mm 0;font-size:13pt}}.fbar{{background:var(--soft);height:12px;border-radius:6px;overflow:hidden}}.fbar i{{display:block;height:100%;background:var(--brand)}}.fv{{color:var(--ink2);text-align:right;font-size:12pt}}</style>
      {funds}
    </div>
    <ul class="l">
      <li><b>18–20 months runway</b>even with zero revenue</li>
      <li><b>9.4% dilution</b>at an $8M post-money cap (negotiable $6–10M)</li>
      <li><b>Team of four</b>+ part-time security researcher</li>
      <li><b>Two audits + bug bounty</b>before any mainnet money moves</li>
      <li><b>Lean option ~$400k</b>founder + 1 engineer, EVM mainnet only</li>
    </ul>
  </div>
  <div class="num">13</div>
</section>

<section class="s">
  <div class="k">Milestones</div>
  <h1>What you can hold us to.</h1>
  <div class="body cols c4" style="gap:5mm">
    <div class="card" style="border-top:4px solid var(--brand)"><b>M1–3 · Q1 2027</b><span>Company formed, IP assigned · one repo, one brand, shared verdict schema · EVM adapter for Monad, Arc, Base · usage metering</span></div>
    <div class="card" style="border-top:4px solid var(--brand)"><b>M4–6 · Q2 2027</b><span>Two audits done · EVM mainnet (Monad, Arc, Base) · Stellar in the core · x402 pay-per-check live · 3 integrations</span></div>
    <div class="card" style="border-top:4px solid var(--brand)"><b>M7–12 · H2 2027</b><span>10 integrations · ~370k paid checks/mo · first enterprise pilot · ~$5k MRR</span></div>
    <div class="card" style="border-top:4px solid var(--brand)"><b>M13–18 · H1 2028</b><span>~1.8M paid checks/mo · 2 enterprise contracts · ~$27k MRR · seed round</span></div>
  </div>
  <div class="num">14</div>
</section>

'''
html = html[:start] + slides + html[end:]
html = html.replace('<div class="num">12</div>\n</section>\n\n</body>', '<div class="num">15</div>\n</section>\n\n</body>')
open("deck2.html", "w", encoding="utf-8").write(html)
print("sections:", html.count('<section class="s'))
