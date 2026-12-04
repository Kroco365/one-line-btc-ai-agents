"""One Line on Next Week: Bitcoin and AI Agents — make.fun entry.

Writes one punchy sentence to /output/entry.txt: a bold, specific
prediction for what Bitcoin and AI agents do next week.

Grounding (checked live 5 Dec 2026 ~03:24 WIB, three sources agreeing):
Bitcoin broke below $50,000 for the first time in over two years
(CoinGecko $48,210, -7.8% in 24h; Finnhub/Binance ~$48,363; Barron's /
CoinDesk ~$48,960), driven by fears that AI threatens present-day
encryption — the very AI agents this bounty is about. The line bets on
the reversal: the same agents that scared Bitcoin under $50,000 FOMO
back in and panic-buy it to $60,000 next week.

Deterministic: the same bytes on every run. Standard library only,
no network, no randomness, no input read. The prediction is baked in
at build time because the grading sandbox has no network access.
"""

import os

LINE = "Next week the AI agents that pushed Bitcoin under $50,000 will panic-buy it back at $60,000."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
