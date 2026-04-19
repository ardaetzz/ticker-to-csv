# ticker-to-csv

Fetch historical stock data from Yahoo Finance and export it as a CSV file.

## Usage

**macOS**
```bash
chmod +x start.sh
./start.sh
```

**Windows**
```
start.cmd
```

On first run the script creates a `.venv` and installs dependencies automatically.

## Modes

When launched you pick a mode:

| Mode    | Description                          |
|---------|--------------------------------------|
| GUI     | Minimal Tkinter window               |
| Console | Interactive prompts in the terminal  |

You can also pass the mode directly:

```bash
./start.sh --gui
./start.sh --console
```

## Inputs

| Field  | Example values                          |
|--------|-----------------------------------------|
| Ticker | `AAPL`, `GARAN.IS`, `TSLA`, `BTC-USD`  |
| Period | `1mo` `2mo` `3mo` `1y` `2y` `5y` `max` |

## Output

CSV files are saved to the `output/` folder with the naming pattern:

```
output/AAPL_1y_20240101_120000.csv
```

## Requirements

- Python 3.9+
- Internet connection
