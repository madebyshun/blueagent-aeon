import json, sys

with open('/home/runner/work/blueagent-aeon/blueagent-aeon/.token-movers-work/markets.json') as f:
    data = json.load(f)
with open('/home/runner/work/blueagent-aeon/blueagent-aeon/.token-movers-work/trending.json') as f:
    trending_data = json.load(f)

stable_ids = {
    'tether','usd-coin','dai','first-digital-usd','usde','tusd','usdd',
    'pyusd','fdusd','paxg','frax','true-usd','usdb','usd0','susde','usds',
    'bridged-usd-coin-base','usd-coin-avalanche-bridged-usdc-e',
    'binance-usd','gemini-dollar','nusd','terrausd','celo-dollar',
}
wrapped_ids = {'wrapped-bitcoin','wrapped-ethereum','staked-ether','lido-staked-ether','coinbase-wrapped-staked-eth'}

def is_stable(c):
    sym = c['symbol'].upper()
    name = c['name'].lower()
    if c['id'] in stable_ids:
        return True
    if sym.startswith(('USD','EUR','GBP','USDT','USDC','DAI')):
        return True
    if 'stablecoin' in name or 'usd' in sym[:4]:
        return True
    return False

def chg(c, field='price_change_percentage_24h_in_currency'):
    v = c.get(field)
    if v is None:
        v = c.get('price_change_percentage_24h')
    return v or 0.0

filtered = [
    c for c in data
    if not is_stable(c)
    and c.get('total_volume', 0) >= 1_000_000
    and c['id'] not in wrapped_ids
]

sorted_winners = sorted(filtered, key=lambda c: chg(c), reverse=True)
sorted_losers = sorted(filtered, key=lambda c: chg(c))

trending_coins = trending_data.get('coins', [])[:7]
trending_ids = set()
trending_syms = set()
for t in trending_coins:
    item = t.get('item', {})
    trending_ids.add(item.get('id',''))
    trending_syms.add(item.get('symbol','').upper())

def get_tags(c, in_winners, in_losers):
    tags = []
    sym = c['symbol'].upper()
    cid = c['id']
    c24 = chg(c)
    c7 = chg(c, 'price_change_percentage_7d_in_currency')
    c1 = chg(c, 'price_change_percentage_1h_in_currency')
    rank = c.get('market_cap_rank', 999) or 999
    vol = c.get('total_volume', 0)
    mcap = c.get('market_cap', 1) or 1
    vol_ratio = vol / mcap if mcap > 0 else 0

    is_trending = cid in trending_ids or sym in trending_syms

    if is_trending and in_winners:
        tags.append('[TRENDING+UP]')
    if is_trending and in_losers:
        tags.append('[TRENDING+DOWN]')
    if not tags:
        if c24 > 15 and c7 > 25:
            tags.append('[BREAKOUT]')
        elif c24 > 20 and c7 < 0:
            tags.append('[FADE]')
        if c24 < -10 and vol_ratio > 0.25:
            tags.append('[CAPITULATION]')
        if rank > 150 and c24 > 30:
            tags.append('[PUMP-RISK]')
        if mcap > 0 and mcap < 50_000_000:
            tags.append('[MICROCAP]')
        if rank <= 20:
            tags.append('[MAJOR]')

    return tags[:2]

def fmt_price(p):
    if p is None:
        return 'N/A'
    if p >= 1000:
        return f'${p:,.0f}'
    if p >= 1:
        return f'${p:.4g}'
    if p >= 0.01:
        return f'${p:.4f}'
    return f'${p:.6f}'

def fmt_vol(v):
    if v >= 1e9:
        return f'${v/1e9:.1f}B'
    if v >= 1e6:
        return f'${v/1e6:.0f}M'
    return f'${v/1e3:.0f}K'

top10_winners = sorted_winners[:10]
top10_losers = sorted_losers[:10]

print('=== MARKET PULSE ===')
top100 = [c for c in data if not is_stable(c) and c.get('market_cap_rank') and c['market_cap_rank'] <= 100]
green = sum(1 for c in top100 if chg(c) > 0)
top50_changes = sorted([chg(c) for c in top100[:50]])
n = len(top50_changes)
if n >= 2:
    median = (top50_changes[n//2-1] + top50_changes[n//2]) / 2
else:
    median = top50_changes[0] if n == 1 else 0
print(f'green_in_top100: {green}')
print(f'median_top50_chg: {median:.2f}%')

print('\n=== TOP 10 WINNERS ===')
for c in top10_winners:
    c24 = chg(c)
    c7 = chg(c, 'price_change_percentage_7d_in_currency')
    c1 = chg(c, 'price_change_percentage_1h_in_currency')
    tags = get_tags(c, True, False)
    vol = c.get('total_volume', 0)
    rank = c.get('market_cap_rank', 999) or 999
    p = c.get('current_price', 0)
    print(f"{c['symbol'].upper()} ({c['name']}) | rank={rank} | price={fmt_price(p)} | 24h={c24:.1f}% | 7d={c7:.1f}% | 1h={c1:.1f}% | vol={fmt_vol(vol)} | tags={' '.join(tags)}")

print('\n=== TOP 10 LOSERS ===')
for c in top10_losers:
    c24 = chg(c)
    c7 = chg(c, 'price_change_percentage_7d_in_currency')
    c1 = chg(c, 'price_change_percentage_1h_in_currency')
    tags = get_tags(c, False, True)
    vol = c.get('total_volume', 0)
    rank = c.get('market_cap_rank', 999) or 999
    p = c.get('current_price', 0)
    print(f"{c['symbol'].upper()} ({c['name']}) | rank={rank} | price={fmt_price(p)} | 24h={c24:.1f}% | 7d={c7:.1f}% | 1h={c1:.1f}% | vol={fmt_vol(vol)} | tags={' '.join(tags)}")

print('\n=== TRENDING ===')
for t in trending_coins:
    item = t.get('item', {})
    name = item.get('name', '')
    sym = item.get('symbol', '').upper()
    mrank = item.get('market_cap_rank', 'N/A')
    data_block = item.get('data', {})
    price = data_block.get('price', 0)
    chg_24h_block = data_block.get('price_change_percentage_24h', {})
    pct24 = chg_24h_block.get('usd', 0) if isinstance(chg_24h_block, dict) else 0
    print(f"{name} ({sym}) | rank={mrank} | price={fmt_price(price)} | 24h={pct24:.1f}%")
