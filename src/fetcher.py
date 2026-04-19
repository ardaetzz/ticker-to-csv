import yfinance as yf
from pathlib import Path
from datetime import datetime

OUTPUT_DIR = Path(__file__).parent.parent / "output"

VALID_PERIODS = {"1mo", "2mo", "3mo", "1y", "2y", "5y", "max"}


def fetch_and_export(ticker: str, period: str) -> Path:
    if period not in VALID_PERIODS:
        raise ValueError(f"Invalid period '{period}'. Choose from: {', '.join(sorted(VALID_PERIODS))}")

    OUTPUT_DIR.mkdir(exist_ok=True)

    data = yf.download(ticker, period=period, progress=False, auto_adjust=True)

    if data.empty:
        raise ValueError(f"No data found for '{ticker}'. Check the ticker symbol and try again.")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{ticker.upper()}_{period}_{timestamp}.csv"
    path = OUTPUT_DIR / filename
    data.to_csv(path)

    return path
