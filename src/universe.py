from pathlib import Path

import yaml

CONFIG_PATH = Path(__file__).resolve().parent.parent / "config" / "universe.yaml"

def load_universe(path: path = CONFIG_PATH) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)
    
    tickers = [t.strip().upper() for t in config["tickers"]]
    benchmark = config["benchmark"].strip().upper()

    if not tickers:
        raise ValueError("Universe config has no tickers")
    if len(tickers) != len(set(tickers)):
        raise ValueError("Duplicate tickers in universe config")

    all_symbols = tickers if benchmark in tickers else tickers + [benchmark]
    return {"benchmark": benchmark, "tickers": tickers, "all_symbols": all_symbols}