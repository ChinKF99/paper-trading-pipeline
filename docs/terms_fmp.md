# FMP terms note
Date checked: 14 December 2026
Account type: Basic (free), personal licence

| Question | Answer (own words) | Source |
|---|---|---|
| Personal / portfolio use | Personal, non-business, non-commercial use only. A private learning project fits. | FMP pricing and Terms of Service pages |
| Public display | A public site or dashboard showing FMP data may count as commercial use or display. Keep raw FMP data out of public repos and dashboards. Confirm in Terms. | FMP insights article on public apps; ToS to confirm |
| Storing data | Cached and derived datasets stay subject to the Terms, even after a plan change. Terms not yet fully read. | FMP downgrade article; ToS to confirm |
| Free plan limits | 250 calls/day, end of day data, 5 years history. Some endpoints limited to a fixed symbol set. | FMP pricing page |
| What happens at the limit | 429 error, no charge. Code must handle it with a clean stop, not blind retries. | FMP education article |
| Cost risk | Paid plans start around $29/month. Never upgrade for this project. | FMP pricing page |
| Changes | Terms may be modified, and continued use counts as acceptance. Re-check monthly. | FMP Terms of Service |

Unclear items:
- Exact ToS wording on storage and retention
- Which of my tickers are available on the free plan (test on Day 5)
Test results (date: 16 December 2026):
- Auth: apikey header worked. The key never appeared in a URL.
- Coverage: all 11 symbols (10 tickers plus SPY) returned 10 rows for 2024-06-03 to 2024-06-14 on the free plan.
Coverage was tested for one 10-day window only. Longer history and other tickers are untested.
- Endpoint prices appear split-adjusted (see source_comparison.md).