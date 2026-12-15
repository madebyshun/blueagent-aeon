import json, sys

data = json.load(sys.stdin)

STABLES = {'USDT','USDC','BUSD','DAI','USDS','USDE','FDUSD','TUSD','USDP','GUSD','PYUSD','FRAX',
           'LUSD','CRVUSD','MIM','SUSD','EURC','FIGR_HELOC','WBTC','WETH','STETH','WSTETH','CBETH',
           'RETH','BBTC','TBTC','SBTC2','SOLVBTC'}
DEDUP_BLOCKED = {'ENA','VVV','BTW','PONS','KAIA'}

# BTC/ETH benchmarks
btc_7d = None
eth_7d = None
btc_24h = None
eth_24h = None
for c in data:
    if c['symbol'] == 'btc':
        btc_7d = c.get('price_change_percentage_7d_in_currency') or 0
        btc_24h = c.get('price_change_percentage_24h_in_currency') or 0
    if c['symbol'] == 'eth':
        eth_7d = c.get('price_change_percentage_7d_in_currency') or 0
        eth_24h = c.get('price_change_percentage_24h_in_currency') or 0

print(f"BTC benchmark: 24h={btc_24h:.2f}% 7d={btc_7d:.2f}%")
print(f"ETH benchmark: 24h={eth_24h:.2f}% 7d={eth_7d:.2f}%")
print()

scored = []
for c in data:
    sym = c.get('symbol','').upper()
    if sym in STABLES:
        continue
    mc = c.get('market_cap') or 0
    if mc < 20_000_000:
        continue
    if sym in DEDUP_BLOCKED:
        continue

    p24 = c.get('price_change_percentage_24h_in_currency') or 0
    p7d = c.get('price_change_percentage_7d_in_currency') or 0
    vol = c.get('total_volume') or 0
    vol_mc = vol / mc if mc > 0 else 0
    rank = c.get('market_cap_rank') or 999
    price = c.get('current_price')

    score = 0
    breakdown = []

    if p24 > 0:
        score += 1
        breakdown.append('24h>0+1')
    if p7d > 0:
        score += 1
        breakdown.append('7d>0+1')
    if p24 > 5 and p7d > 5:
        score += 2
        breakdown.append('both>5%+2')
    if vol_mc >= 0.20:
        score += 3
        breakdown.append('vol/mc≥0.20+3')
    elif vol_mc >= 0.10:
        score += 2
        breakdown.append('vol/mc≥0.10+2')
    if p7d > (btc_7d or 0) and p7d > (eth_7d or 0):
        score += 2
        breakdown.append('RS+2')

    scored.append({
        'sym': sym, 'name': c['name'], 'rank': rank,
        'price': price, 'p24': p24, 'p7d': p7d,
        'mc': mc, 'vol': vol, 'vol_mc': vol_mc,
        'score': score, 'breakdown': ', '.join(breakdown)
    })

scored.sort(key=lambda x: x['score'], reverse=True)
print("TOP CANDIDATES (score >= 3):")
for s in scored[:20]:
    if s['score'] >= 3:
        print(f"  rank={s['rank']:4d} {s['sym']:10s} score={s['score']} p24={s['p24']:+6.1f}% p7d={s['p7d']:+6.1f}% mc=${s['mc']/1e9:.2f}B vol/mc={s['vol_mc']:.3f} [{s['breakdown']}]")
