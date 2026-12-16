import os

import requests
from dotenv import load_dotenv

load_dotenv()

ALPACA_BARS_URL = "https://data.alpaca.markets/v2/stocks"


def get_alpaca_bars(symbol, start, end, feed, adjustment="raw"):
    headers = {
        "APCA-API-KEY-ID": os.environ["ALPACA_API_KEY"],
        "APCA-API-SECRET-KEY": os.environ["ALPACA_SECRET_KEY"],
    }
    params = {
        "timeframe": "1Day",
        "start": start,
        "end": end,
        "feed": feed,
        "adjustment": adjustment,
        "limit": 1000,
    }
    response = requests.get(
        f"{ALPACA_BARS_URL}/{symbol}/bars",
        headers=headers,
        params=params,
        timeout=30,
    )
    response.raise_for_status()
    payload = response.json()
    return payload.get("bars") or [], payload.get("next_page_token")


def close_by_date(bars):
    return {bar["t"][:10]: bar["c"] for bar in bars}

FMP_URL = "https://financialmodelingprep.com/stable/historical-price-eod/full"


def get_fmp_bars(symbol, start, end):
    headers = {"apikey": os.environ["FMP_API_KEY"]}
    params = {"symbol": symbol, "from": start, "to": end}
    response = requests.get(FMP_URL, headers=headers, params=params, timeout=30)
    response.raise_for_status()
    return response.json()


if __name__ == "__main__":
    start, end = "2024-06-03", "2024-06-14"
    try:
        bars, next_token = get_alpaca_bars("NVDA", start, end, feed="iex")
    except requests.HTTPError as err:
        print(f"Alpaca request failed: HTTP {err.response.status_code}")
        raise SystemExit(1)

    print(f"Alpaca raw bars: {len(bars)} rows, more pages: {next_token is not None}")
    print(f"Fields in a bar: {sorted(bars[0].keys())}")
    print(f"Dates returned: {sorted(close_by_date(bars))}")

    for adjustment in ("raw", "split"):
        adj_bars, _ = get_alpaca_bars("NVDA", start, end, feed="iex", adjustment=adjustment)
        closes = close_by_date(adj_bars)
        ratio = closes["2024-06-10"] / closes["2024-06-07"]
        print(f"{adjustment}: close(Jun 10) / close(Jun 7) = {ratio:.3f}")

    try:
        fmp_rows = get_fmp_bars("NVDA", start, end)
    except requests.HTTPError as err:
        print(f"FMP request failed: HTTP {err.response.status_code}")
        raise SystemExit(1)
    print(f"FMP rows: {len(fmp_rows)}")
    print(f"FMP fields: {sorted(fmp_rows[0].keys())}")

    fmp_closes = {row["date"]: row["close"] for row in fmp_rows}
    print(f"Dates match Alpaca: {set(fmp_closes) == set(close_by_date(bars))}")
    fmp_ratio = fmp_closes["2024-06-10"] / fmp_closes["2024-06-07"]
    print(f"FMP: close(Jun 10) / close(Jun 7) = {fmp_ratio:.3f}")

    from src.universe import load_universe

    print("Coverage check (rows per source):")
    for symbol in load_universe()["all_symbols"]:
        try:
            alpaca_count = len(get_alpaca_bars(symbol, start, end, feed="iex")[0])
        except requests.HTTPError as err:
            alpaca_count = f"HTTP {err.response.status_code}"
        try:
            rows = get_fmp_bars(symbol, start, end)
            fmp_count = len(rows) if isinstance(rows, list) else "unexpected response"
        except requests.HTTPError as err:
            fmp_count = f"HTTP {err.response.status_code}"
        print(f"  {symbol}: alpaca={alpaca_count}, fmp={fmp_count}")

    