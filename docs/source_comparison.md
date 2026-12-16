# Source comparison: Alpaca vs FMP
Date tested: (fill in today's date)
Test window: 2024-06-03 to 2024-06-14, NVDA split on 2024-06-10

## Fields
| Meaning | Alpaca (bars endpoint) | FMP (stable/historical-price-eod/full) |
|---|---|---|
| Date | t (UTC timestamp) | date (YYYY-MM-DD) |
| Open, high, low, close | o, h, l, c | open, high, low, close |
| Volume | v | volume |
| VWAP | vw | vwap |
| Trade count | n | not provided |
| Symbol | not in each bar (from the request) | symbol |
| Daily change | not provided | change, changePercent |

## Results
- Row counts: both sources returned 10 rows, with identical dates.
- Raw vs adjusted (close Jun 10 / close Jun 7):
  - Alpaca adjustment=raw: about 0.101 (split visible)
  - Alpaca adjustment=split, feed=iex: about 1.009
  - Alpaca adjustment=split, feed=sip: about 1.007
  - FMP: about 1.007
- Conclusion: FMP's close from this endpoint appears already split-adjusted. It cannot validate Alpaca raw prices.
  Compare FMP with Alpaca adjustment=split only.
- FMP's ratio matched the SIP figure rather than the IEX one. This suggests FMP is closer to market-wide closes
  than IEX is, but three decimals is not proof. Test by comparing the closes directly.
- Not verified: whether FMP also adjusts for dividends, and whether a raw option exists (check FMP docs).

## Design consequences
- Silver needs one canonical column set. Each source gets its own translation step.
- Alpaca rows need the symbol added by our code.
- Bronze unique key must include source, feed and adjustment, because the same symbol and date differ by those.
- Store raw as the source of truth; store the adjustment type alongside every row.