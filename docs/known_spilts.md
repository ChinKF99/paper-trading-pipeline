# Known stock splits (reference for data quality tests)
Date checked: 2026-12-16
Purpose: ground truth for testing the Silver-layer split check. Sources are company filings,
not data vendors, so the test is not circular.

| Ticker | Ratio | Announced | Record date | Distributed (after close) | First trading day at adjusted price | Source |
|---|---|---|---|---|---|---|
| NVDA | 10-for-1 | May 22, 2024 (confirm release date on page) | 2024-06-06 | 2024-06-07 | 2024-06-10 | https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-first-quarter-fiscal-2025 and SEC 8-K https://www.sec.gov/Archives/edgar/data/1045810/000104581024000113/q1fy25pr.htm |
| TSLA | 3-for-1 | 2022-08-05 | 2022-08-17 | 2022-08-24 | 2022-08-25 | https://ir.tesla.com/press-release/tesla-announces-three-one-stock-split and SEC https://www.sec.gov/Archives/edgar/data/1318605/000156459022028207/tsla-ex991_6.htm |
| GOOGL | 20-for-1 | 2022-02-01 (confirm on 8-K) | 2022-07-01 | 2022-07-15 | 2022-07-18 (derived from the July 15 Friday distribution; secondary source) | https://www.sec.gov/Archives/edgar/data/1652044/000165204422000015/goog-20220201.htm |
| AMZN | 20-for-1 | 2022-03-09 | 2022-05-27 | 2022-06-03 (company's "effective" date) | 2022-06-06 (next trading day; news confirms) | Amazon IR FAQ (archived copy): https://webcf.waybackmachine.org/web/20230521191205/https://ir.aboutamazon.com/faqs/default.aspx ; also check live ir.aboutamazon.com FAQ and Form 8937 |

Notes:
- "Effective date" in NVIDIA's release summary is June 7, but the first day prices show the new level is June 10 (June 8-9 was a weekend). Tests use the first trading day column.
- In raw (unadjusted) data, the price should drop to roughly 1/10 (NVDA) and 1/3 (TSLA) of the prior close on the first trading day at the adjusted price. Adjusted series should show no such drop.
- Not yet verified: AAPL's 2020 split is also outside FMP's free 5-year window.
Rule: companies' "effective" or "distribution" dates are not the first day at the adjusted price. Use the next trading day after distribution.