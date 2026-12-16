# Alpaca terms note
Date checked: 2026-12-12 (re-check monthly)
Account type: Paper Only, Basic (free) market data plan

| Question | Answer (own words) | Source |
|---|---|---|
| Which agreement governs my paper data? | Likely the Alpaca Customer Agreement / Terms and Conditions, because the Master Market Data Agreement says brokerage-account data stays under brokerage agreements. NOT YET READ. | files.alpaca.markets Master Market Data Agreement, section 2(b) |
| Personal / portfolio use | Individuals: personal, non-commercial use only. A private learning project fits; selling or offering the pipeline to others does not. | Master Agreement 6(b); T&Cs to confirm |
| Storing data | Storing data for my own pipeline appears intended. I found no retention limit in the master agreement. On termination, stored market data must be deleted within 5 business days. T&Cs not yet checked. | Master Agreement 20(d) |
| Sharing data publicly | No redistribution, including display, files or websites. Do not commit raw prices to GitHub. Do not show raw price tables in public dashboards or screenshots. Aggregated own results (slippage stats, returns) are safer. | Master Agreement 1, 6(b), 9(a), 6(c) |
| AI tools | Do not feed raw market data to AI tools that may retain or train on it. | Master Agreement 9(i) |
| Free plan limits | Basic: free, history since 2016, real-time IEX over websocket. Paper-only: docs say IEX only; one test returned SIP historical bars without error (see test results) | docs.alpaca.markets About Market Data API; Paper Trading page |
| Rate limits | 200 requests/min on Basic per docs table (equities row to confirm). Never bypass limits. Use retries with backoff. | About Market Data API; Master Agreement 9(h) |
| Cost risk | Algo Trader Plus is $99/month. Never upgrade for this project. | About Market Data API |
| Credentials | Keep private. Notify Alpaca within 24h of a leak. | Master Agreement 5(d) |
| Changes | Terms can change with 30 days' notice for adverse changes. | Master Agreement 4 |


Unclear items:
- Exact wording of the Terms and Conditions on storage and personal use
- Equities-specific rate limit on Basic

Test results (date: YYYY-MM-DD, fill in today's date):
- Feed test: historical daily bars for NVDA, 2024-06-03 to 2024-06-14, on my paper-only account.
  - feed=iex: worked, 10 rows.
  - feed=sip: worked, 10 rows, no error.
  - Docs say paper-only accounts get IEX data only, so the docs and my result disagree.
  - Conclusion: SIP historical bars worked for this one test. This is not guaranteed, so re-test periodically.
- Split-adjusted ratio of close(Jun 10) / close(Jun 7) was about 1.009 (IEX) and 1.007 (SIP). The difference
  comes from the feeds covering different trades. IEX is one exchange, SIP is all US exchanges.
- Raw ratio was about 0.101 on both, matching the 10-for-1 split on 2024-06-10.

Alpaca bar fields: c, h, l, n, o, t, v, vw. No symbol field
