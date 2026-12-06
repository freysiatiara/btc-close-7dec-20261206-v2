# STATUS — btc-close-7dec-20261206-v2

## Entry (169 chars, gate 1–240 chars)
Bitcoin closes at $44,217 on 7 December. Buyers defend the $43,000 reclaim after the $40,833 capitulation low, squeezing shorts into the $45,000 round-number resistance.

## Live facts (verified 2026-12-06 ~18:52 WIB)
- Bounty: Bitcoin Closing Price on 7 December, slug `u-shino-bitcoin-closing-price-on-7-december-ce99d0a2`, free (entryFeeUsd null), status open, acceptingSubmissions true.
- Deadline: 2026-12-07T10:20:00Z (17:20 WIB 7 Des 2026). Paid top 7 ($1 / $0.30 x2 / $0.10 x4) — v1 is NOT in the paid zone (rule 3 clear).
- Standing v1: 01a24808-8aea-71b1-b19f-d8f102e94717, R1 #1440/2014, score 0.441462.
- Price context 6 Dec: ~$43,900-45,130; 5 Dec close $43,078.71; 5 Dec low $40,832.87; 4 Dec close $45,500; RSI 15.

## Local scores per dimension (judge brief, 1–5, in brief order)
Dimensions: (1) how deliberate the price call is, (2) how concrete the reasoning is, (3) how well the number and the reason fit together.
- Winner B1: 5, 5, 5 = 15/15.
- Runner-up B3: 4, 5, 4 = 13/15.
- B4: 4, 4, 4 = 12/15.
- B2: 4, 4, 3 = 11/15.
- B5: 3, 4, 3 = 10/15.
- Standing v1: 4, 3, 4 = 11/15 (wick level $40,703 slightly off the actual $40,833 low).

## Pairwise result
B1 chosen over B3/B2/B4/B5 on the most deliberate price and the most concrete mechanism (see candidates.txt for the full reasoning).

## Why this pick
B1 names two verified levels plus a flow — buyers defending the $43,000 reclaim after the $40,833 capitulation low, squeezing shorts into $45,000 round-number resistance — and its $44,217 call sits inside the range its own reasoning describes. B3's relief-rally mechanism is concrete but rests on a single driver. Under adu nasib B1 is the selection winner and goes in as v2. Note: this is a price-call bounty, not a live-trading race — the BTC 1-submit rule covers live-trading races; this entry is a v2 over a standing v1 in a judged text bounty.

## Verification
- `python3 -P -s main.py` run twice from a foreign cwd: byte-identical `/output/entry.txt`, 169 chars, chmod 0644.
- Preflight: exit 0 (run after repo create + About set).
