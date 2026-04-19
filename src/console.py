from .fetcher import fetch_and_export, VALID_PERIODS

PERIODS_ORDERED = ["1mo", "2mo", "3mo", "1y", "2y", "5y", "max"]


def run_console():
    print("\nTicker to CSV")
    print("─" * 30)

    ticker = input("Ticker (e.g. AAPL, GARAN.IS): ").strip().upper()
    if not ticker:
        print("Error: ticker cannot be empty.")
        return

    print(f"Period options: {', '.join(PERIODS_ORDERED)}")
    period = input("Period [1y]: ").strip() or "1y"

    if period not in VALID_PERIODS:
        print(f"Error: '{period}' is not a valid period. Choose from: {', '.join(PERIODS_ORDERED)}")
        return

    print(f"\nFetching {ticker} ({period})...")

    try:
        path = fetch_and_export(ticker, period)
        print(f"Exported to: {path}\n")
    except Exception as exc:
        print(f"Error: {exc}\n")
